import datetime as dt
import threading
import time
from concurrent.futures import ThreadPoolExecutor

import pandas as pd
import pytest
from yfinance.exceptions import YFRateLimitError

from yahoo_history import HistoryUnavailable, YahooHistoryFetcher, valid_bars

DAY = dt.date(2026, 9, 18)


def history():
    return pd.DataFrame({"Open": 100., "High": 105., "Low": 98., "Close": 102.,
                         "Adj Close": 102., "Volume": 1000., "Dividends": 0., "Stock Splits": 0.},
                        index=pd.date_range("2026-09-14", "2026-09-18", tz="Europe/Oslo"))


def fetcher(reply, **kwargs):
    calls, sleeps = [], []
    class Client:
        def history(self, **params):
            calls.append(params)
            assert params['auto_adjust'] is False and params['repair'] is False
            assert params['keepna'] is True and params['raise_errors'] is True
            return reply(params)
    return YahooHistoryFetcher(DAY, ticker_factory=lambda _: Client(), sleep=sleeps.append,
                               **kwargs), calls, sleeps


def test_long_response_missing_two_closes_recovers_from_exact_sessions():
    good = history()
    good.loc[good.index[:-1], "Adj Close"] = 51.
    good.loc[good.index[-1], "Dividends"] = 51.
    broken = good.copy()
    broken.loc[broken.index[-2:], ['Close', 'Adj Close']] = float('nan')
    def reply(params):
        if params['start'] < '2026-09-14':
            return broken
        stamp = pd.Timestamp(params['start'], tz='Europe/Oslo')
        return good.loc[[stamp]]
    reader, calls, sleeps = fetcher(reply)
    actual = reader.fetch('EQNR.OL')
    assert len(calls) == 3 and len(sleeps) == 3
    assert [c['start'] for c in calls[1:]] == ['2026-09-17', '2026-09-18']
    assert [c['end'] for c in calls[1:]] == ['2026-09-18', '2026-09-19']
    assert actual.Close.tolist() == [51.] * 4 + [102.]
    assert actual.Open.tolist() == [50.] * 4 + [100.]
    assert actual.RawClose.tolist() == [102.] * 5
    assert actual.Volume.tolist() == [1000.] * 5
    assert reader.diagnostics[0]['recovered_sessions'] == ['2026-09-17', '2026-09-18']


def test_missing_entire_day_is_retried_and_missing_history_still_blocks():
    good = history()
    broken = good.drop(good.index[1])
    reader, calls, _ = fetcher(lambda _: broken)
    with pytest.raises(HistoryUnavailable, match='2026-09-15'):
        reader.fetch('A.OL')
    assert calls[-1]['start'] == '2026-09-15'


def test_complete_history_is_paced_and_excludes_provisional_bar():
    good = history()
    good.loc[pd.Timestamp('2026-09-21', tz='Europe/Oslo')] = [900, 999, 899, 950, 950, 9999, 0, 0]
    reader, calls, sleeps = fetcher(lambda _: good, pause=.75)
    actual = reader.fetch('A.OL')
    assert len(calls) == 1 and sleeps == [.75]
    assert actual.index.max().date() == DAY
    assert actual.Close.iloc[-1] == 102


def test_duplicate_dates_cannot_be_hidden_by_session_retry():
    good = history()
    reader, calls, _ = fetcher(lambda _: pd.concat([good, good.tail(1)]))
    with pytest.raises(HistoryUnavailable, match='duplicate_price_dates'):
        reader.fetch('A.OL')
    assert len(calls) == 1


def test_persistent_rate_limit_uses_one_global_budget_then_stops_all_tickers():
    def limited(_):
        raise YFRateLimitError()
    reader, calls, sleeps = fetcher(limited, jitter=lambda: 0)
    for symbol in ['A.OL', 'B.OL']:
        with pytest.raises(HistoryUnavailable, match='yahoo_rate_limited'):
            reader.fetch(symbol)
    assert len(calls) == 3
    assert reader.rate_limited and reader.rate_limit_exhausted
    assert reader.rate_limit_events == 3
    assert reader.cooldown_seconds == [300, 600]
    assert sum(sleeps) == 905  # initial 1s pace, two 2s paces, 15-minute cooldown budget


def test_temporary_rate_limit_recovers_the_same_request_and_later_stocks():
    attempts = 0
    def reply(_):
        nonlocal attempts
        attempts += 1
        if attempts == 1:
            raise YFRateLimitError()
        return history()
    reader, calls, sleeps = fetcher(reply, jitter=lambda: 7)
    assert len(reader.fetch('A.OL')) == len(reader.fetch('B.OL')) == 5
    assert len(calls) == 3 and calls[0] == calls[1]
    assert reader.cooldown_seconds == [307]
    assert sleeps == [1, 307, 2, 2]
    assert reader.rate_limited and not reader.rate_limit_exhausted


def test_recovery_does_not_reset_the_run_wide_cooldown_budget():
    attempts = 0
    def reply(_):
        nonlocal attempts
        attempts += 1
        if attempts in (2, 4):
            return history()
        raise YFRateLimitError()
    reader, calls, _ = fetcher(reply, jitter=lambda: 0)
    reader.fetch('A.OL')
    reader.fetch('B.OL')
    with pytest.raises(HistoryUnavailable, match='yahoo_rate_limited'):
        reader.fetch('C.OL')
    assert len(calls) == 5 and reader.cooldown_seconds == [300, 600]
    with pytest.raises(HistoryUnavailable, match='yahoo_rate_limited'):
        reader.fetch('D.OL')
    assert len(calls) == 5


def test_concurrent_workers_wait_for_one_cooldown_probe_without_request_burst():
    entered, resume = threading.Event(), threading.Event()
    guard = threading.Lock()
    calls = active = peak = 0
    def reply(_):
        nonlocal calls, active, peak
        with guard:
            calls += 1
            active += 1
            peak = max(peak, active)
            number = calls
        try:
            time.sleep(.01)
            if number == 1:
                raise YFRateLimitError()
            return history()
        finally:
            with guard:
                active -= 1
    reader, _, _ = fetcher(reply, jitter=lambda: 0)
    def sleep(delay):
        if delay == 300:
            entered.set()
            assert resume.wait(3)
    reader.sleep = sleep
    with ThreadPoolExecutor(max_workers=4) as pool:
        jobs = [pool.submit(reader.fetch, symbol) for symbol in ['A', 'B', 'C', 'D']]
        try:
            assert entered.wait(3)
            assert calls == 1
        finally:
            resume.set()
        assert all(len(job.result(timeout=3)) == 5 for job in jobs)
    assert calls == 5 and peak == 1 and reader.rate_limit_events == 1


def test_metadata_obeys_shared_rate_limit_and_preserves_unknown_currency():
    calls = []
    class Client:
        @property
        def fast_info(self):
            calls.append('currency')
            raise YFRateLimitError()
        def history(self, **kwargs):
            calls.append('history')
            return history()
    reader = YahooHistoryFetcher(DAY, ticker_factory=lambda _: Client(), sleep=lambda _: None,
                                 jitter=lambda: 0)
    assert reader.fetch_currency('A.OL') is None
    assert reader.metadata_requests == 3 and reader.rate_limit_exhausted
    with pytest.raises(HistoryUnavailable, match='yahoo_rate_limited'):
        reader.fetch('B.OL')
    assert reader.fetch_currency('C.OL') is None
    assert calls == ['currency'] * 3


@pytest.mark.parametrize('bad_data,reason', [('price', 'incomplete_historical_ohlc'),
                                          ('dividend', 'inconsistent_dividend_adjustment')])
def test_recovered_rate_limit_does_not_relax_individual_checks(bad_data, reason):
    broken = history() if bad_data == 'price' else dividend_history(.1)
    if bad_data == 'price':
        broken.Close = float('nan')
    attempts = 0
    def reply(_):
        nonlocal attempts
        attempts += 1
        if attempts == 1:
            raise YFRateLimitError()
        return broken
    reader, _, _ = fetcher(reply, jitter=lambda: 0)
    with pytest.raises(HistoryUnavailable, match=reason):
        reader.fetch('A.OL')
    assert not reader.rate_limit_exhausted
    assert reader.diagnostics[0]['status'] == 'unavailable'


def test_recovered_limit_does_not_skip_other_exact_session_retries():
    good = history()
    broken = good.copy()
    broken.loc[broken.index[-2:], 'Close'] = float('nan')
    attempts = 0
    def reply(params):
        nonlocal attempts
        attempts += 1
        if attempts == 1:
            raise YFRateLimitError()
        if params['start'] == '2026-09-17':
            raise TimeoutError('one unavailable session')
        if params['start'] == '2026-09-18':
            return good
        return broken
    reader, calls, _ = fetcher(reply, tries=1, jitter=lambda: 0)
    with pytest.raises(HistoryUnavailable, match='incomplete_historical_ohlc:2026-09-17'):
        reader.fetch('A.OL')
    assert [c['start'] for c in calls[-2:]] == ['2026-09-17', '2026-09-18']


def test_network_failures_have_bounded_backoff_and_can_recover():
    attempts = 0
    def reply(_):
        nonlocal attempts
        attempts += 1
        if attempts < 3:
            raise TimeoutError('test timeout')
        return history()
    reader, calls, sleeps = fetcher(reply, pause=.6)
    assert len(reader.fetch('A.OL')) == 5
    assert len(calls) == 3
    assert sleeps == [.6, 2, .6, 4, .6]


@pytest.mark.parametrize('column,value', [('Close', 110), ('Open', 90), ('High', 97),
                                         ('Low', 106), ('Adj Close', float('nan')),
                                         ('Close', float('inf')), ('Volume', -1)])
def test_impossible_or_incomplete_candles_never_produce_adjusted_prices(column, value):
    broken = history()
    broken.loc[broken.index[-1], column] = value
    reader, _, _ = fetcher(lambda _: broken)
    with pytest.raises(HistoryUnavailable, match='2026-09-18'):
        reader.fetch('A.OL')


def test_zero_volume_with_source_prices_is_valid():
    good = history()
    good.Volume = 0
    assert valid_bars(good).all()


def test_widespread_corruption_stops_at_session_retry_budget():
    broken = history()
    broken.Close = float('nan')
    reader, calls, _ = fetcher(lambda _: broken, max_session_retries=2)
    with pytest.raises(HistoryUnavailable, match='retry budget exceeded'):
        reader.fetch('A.OL')
    assert len(calls) == 1


def test_no_history_before_first_listing_is_invented():
    good = history().tail(2)
    reader, calls, _ = fetcher(lambda _: good)
    assert len(reader.fetch('IPO.OL')) == 2
    assert len(calls) == 1


def dividend_history(adjustment_multiple=1):
    good = history()
    good.loc[good.index[-2], 'Dividends'] = 2.
    good.loc[good.index[:-2], 'Adj Close'] *= 1 - adjustment_multiple * 2 / 102
    return good


def test_consistent_dividend_allows_float_noise():
    good = dividend_history()
    good['Adj Close'] *= 1 + 1e-7
    reader, _, _ = fetcher(lambda _: good)
    result = reader.fetch('A.OL')
    assert result.Close.iloc[-1] == pytest.approx(102.)
    assert result.Close.iloc[0] == pytest.approx(100.)


@pytest.mark.parametrize("scale", [0.997, 1.003])
def test_common_adjustment_outside_report_window_is_withheld(scale):
    # All adjacent dividend ratios still agree after this change of basis.
    shifted = dividend_history()
    shifted['Adj Close'] *= scale
    original = shifted.copy(deep=True)
    reader, calls, _ = fetcher(lambda _: shifted)
    with pytest.raises(HistoryUnavailable, match='unverified_terminal_adjustment:2026-09-18'):
        reader.fetch('A.OL')
    pd.testing.assert_frame_equal(shifted, original)
    assert len(calls) == 1 and reader.diagnostics[0]['status'] == 'unavailable'


@pytest.mark.parametrize('multiple', [0, .1, 2])
def test_wrong_dividend_adjustment_is_excluded_without_rewriting_prices(multiple):
    good = dividend_history(multiple)
    original = good.copy(deep=True)
    reader, calls, _ = fetcher(lambda _: good)
    with pytest.raises(HistoryUnavailable, match='inconsistent_dividend_adjustment:2026-09-17'):
        reader.fetch('A.OL')
    pd.testing.assert_frame_equal(good, original)
    assert len(calls) == 1 and reader.diagnostics[0]['status'] == 'unavailable'


@pytest.mark.parametrize('column,value', [('Dividends', float('nan')), ('Stock Splits', float('nan')),
                                         ('Dividends', -1), ('Dividends', float('inf'))])
def test_unknown_action_data_is_not_assumed_to_mean_no_dividend(column, value):
    good = history()
    good.loc[good.index[-2], column] = value
    reader, _, _ = fetcher(lambda _: good)
    with pytest.raises(HistoryUnavailable, match='invalid_corporate_action_data:2026-09-17'):
        reader.fetch('A.OL')


def test_dividend_check_runs_after_exact_session_recovery():
    good = dividend_history(.1)
    broken = good.copy()
    broken.loc[broken.index[-2], 'Close'] = float('nan')
    reader, calls, _ = fetcher(lambda params: broken if params['start'] < '2026-09-14' else good)
    with pytest.raises(HistoryUnavailable, match='inconsistent_dividend_adjustment:2026-09-17'):
        reader.fetch('A.OL')
    assert len(calls) == 2
    assert reader.diagnostics[0]['recovered_sessions'] == ['2026-09-17']


def test_simultaneous_dividend_and_split_is_not_guessed():
    good = dividend_history()
    good.loc[good.index[-2], 'Stock Splits'] = 2
    reader, _, _ = fetcher(lambda _: good)
    with pytest.raises(HistoryUnavailable, match='unverified_dividend_split_adjustment'):
        reader.fetch('A.OL')


def test_missing_action_columns_is_not_accepted_as_zero_actions():
    good = history().drop(columns=['Dividends'])
    reader, _, _ = fetcher(lambda _: good)
    with pytest.raises(HistoryUnavailable, match='invalid_corporate_action_data'):
        reader.fetch('A.OL')


def test_dividend_outside_observed_sessions_is_not_silently_dropped():
    good = history()
    good.loc[pd.Timestamp('2026-09-13', tz='Europe/Oslo')] = [100, 105, 98, 102, 51, 0, 2, 0]
    reader, _, _ = fetcher(lambda _: good)
    with pytest.raises(HistoryUnavailable, match='unverified_off_session_dividend:2026-09-13'):
        reader.fetch('A.OL')


def test_parallel_fetch_preserves_universe_order_and_individual_failures(monkeypatch):
    import screener
    barrier = threading.Barrier(4)
    def fetch(symbol):
        # This would time out if only one request could be in flight.
        barrier.wait(timeout=3)
        if symbol == 'BROKEN.OL':
            raise HistoryUnavailable('missing source history')
        return symbol
    monkeypatch.setattr(screener, 'fetch_ohlc_single', fetch)
    tickers = ['A.OL', 'BROKEN.OL', 'B.OL', 'C.OL']
    actual = []
    for ticker, job in screener.fetch_jobs(tickers):
        try:
            actual.append((ticker, job.result()))
        except HistoryUnavailable:
            actual.append((ticker, 'withheld'))
    assert actual == [('A.OL', 'A.OL'), ('BROKEN.OL', 'withheld'),
                      ('B.OL', 'B.OL'), ('C.OL', 'C.OL')]
