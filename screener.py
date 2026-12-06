# screener.py – konfig-styrt versjon (RSI14/RSI6, dagsretning, SMA50, MACD-hist, ADX, MFI)
# Output: latest.csv + report_*.csv + buy/sell/watch_*.csv + konsollsummary

import os, time
import csv, hashlib, json, uuid
from pathlib import Path
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import yfinance as yf
import yaml

from ta.momentum import RSIIndicator
from ta.trend import SMAIndicator, MACD, ADXIndicator
from ta.volume import MFIIndicator
from setup_semantics import VERSION, LABELS
from liquidity import assess_liquidity, COLUMNS as LIQUIDITY_COLUMNS
from market_health import SCHEMA, evaluate_snapshot, last_ose_trading_day, finite
from yahoo_history import YahooHistoryFetcher
from euronext_daily import EuronextDailySource

VALID_TICKERS_FILE = os.getenv("SCREENER_TICKERS_FILE", os.getenv("VALID_TICKERS_FILE", "tickers.txt"))
YF_PAUSE = float(os.getenv("YF_PAUSE", "1.00"))
_history_fetcher = None

# ---------- Konfig ----------
def load_config(path: str = "config.yaml") -> dict:
    defaults = {
        "rsi14_buy_max": 35, "rsi14_sell_min": 65,
        "require_day_up_for_buy": True, "require_day_down_for_sell": True,
        "use_sma50_support": True, "use_macd_hist_support": True,
        "adx_low_max": 20, "adx_moderate_max": 30,
        "stop_loss_low": 1.75, "stop_loss_moderate": 3.0, "stop_loss_high": 5.0,
        "position_high_conviction": 5.0, "position_moderate": 3.0, "position_low": 1.5,
        "min_history_days": 60, "rsi6_length": 6, "sma50_length": 50,
        "macd_fast": 12, "macd_slow": 26, "macd_signal": 9,
        "adx_length": 14, "mfi_length": 14, "coverage_policy": "minimum",
    }
    try:
        with open(path, "r") as f:
            data = yaml.safe_load(f) or {}
        for k in defaults:
            if k in data:
                defaults[k] = data[k]
    except FileNotFoundError:
        pass
    if defaults["coverage_policy"] not in ("minimum", "per_stock"):
        raise ValueError("coverage_policy must be minimum or per_stock")
    return defaults

# ---------- Hjelp ----------
def _read_tickers_from_file(path: str) -> list[str]:
    with open(path) as f:
        return [t.strip() for t in f if t.strip()]


def load_tickers(path: str = VALID_TICKERS_FILE) -> list[str]:
    """Screen the full exchange universe; provider failures stay visible."""

    if not path:
        raise FileNotFoundError("No validated tickers file configured")

    tickers = _read_tickers_from_file(path)
    if not tickers:
        raise ValueError(f"Validated tickers file '{path}' is empty")

    return tickers

def flatten(df: pd.DataFrame) -> pd.DataFrame:
    if isinstance(df.columns, pd.MultiIndex):
        lvl0 = list(df.columns.get_level_values(0))
        lvl1 = list(df.columns.get_level_values(1))
        if "Close" in lvl0 and len(set(lvl1)) == 1:
            df.columns = lvl0
        elif "Close" in lvl1 and len(set(lvl0)) == 1:
            df.columns = lvl1
    return df

def fetch_ohlc_single(ticker: str, tries: int = 3) -> pd.DataFrame | None:
    fetcher = _history_fetcher or YahooHistoryFetcher(
        last_ose_trading_day(datetime.now(timezone.utc)), pause=YF_PAUSE, tries=tries)
    return fetcher.fetch(ticker)


def fetch_jobs(tickers):
    """Queue work in universe order; the fetcher serializes Yahoo requests."""
    pool = ThreadPoolExecutor(max_workers=4)
    try:
        jobs = [pool.submit(fetch_ohlc_single, ticker) for ticker in tickers]
        yield from zip(tickers, jobs)
    finally:
        pool.shutdown(wait=True, cancel_futures=True)

def fetch_quote_currency(ticker):
    """Currency metadata is required before comparing NOK orders to turnover."""
    fetcher = _history_fetcher or YahooHistoryFetcher(
        last_ose_trading_day(datetime.now(timezone.utc)), pause=YF_PAUSE)
    return fetcher.fetch_currency(ticker)


def adx_band_with_cfg(adx_val: float, cfg: dict):
    if pd.isna(adx_val): return ("UNKNOWN", np.nan, "UNKNOWN")
    if adx_val < cfg["adx_low_max"]:
        return ("LOW", cfg["stop_loss_low"], "LOW")
    if adx_val <= cfg["adx_moderate_max"]:
        return ("MODERATE", cfg["stop_loss_moderate"], "MODERATE")
    return ("HIGH", cfg["stop_loss_high"], "HIGH")

def position_from_primary_and_adx(primary_count: int, adx_val: float, cfg: dict):
    # Legacy research heuristic only; no calibrated conviction or portfolio loss budget.
    if primary_count >= 3 and adx_val >= 25:
        return cfg["position_high_conviction"]
    elif primary_count >= 2:
        return cfg["position_moderate"]
    elif primary_count >= 1:
        return cfg["position_low"]
    else:
        return 0.0

def classify(long_gate: bool, short_gate: bool, day_up: bool, day_down: bool,
             price: float, sma50: float, macd_hist: float, cfg: dict):
    use_sma = cfg["use_sma50_support"]
    use_macd = cfg["use_macd_hist_support"]

    if long_gate:
        trend_support = (
            (use_sma and (not pd.isna(sma50) and price > sma50)) or
            (use_macd and (not pd.isna(macd_hist) and macd_hist > 0))
        )
        need_day = cfg["require_day_up_for_buy"]
        primary_count = int(True) + int(day_up if need_day else True) + int(trend_support)
        label = "BUY" if (day_up or not need_day) else "BUY-watch"
        return label, primary_count

    if short_gate:
        trend_support = (
            (use_sma and (not pd.isna(sma50) and price < sma50)) or
            (use_macd and (not pd.isna(macd_hist) and macd_hist < 0))
        )
        need_day = cfg["require_day_down_for_sell"]
        primary_count = int(True) + int(day_down if need_day else True) + int(trend_support)
        label = "SELL" if (day_down or not need_day) else "SELL-watch"
        return label, primary_count

    return "NEUTRAL", 0

OUTPUT_COLUMNS = ["ticker", "date", "source_latest_date", "last_valid_ohlc_date", "data_status", "note", "close", "rsi14",
                  "rsi_dir", "macd_hist", "sma50", "pct_above_sma50", "adx14", "mfi14", "rsi6",
                  "signal", "primary_count", "stop_loss_pct", "position_pct", "risk", "snapshot_id",
                  "previous_close", "day_direction", "signal_label", "stop_sizing_policy"] + LIQUIDITY_COLUMNS


def completed_history(df, expected_session):
    """Discard partial current-session bars before any indicator is calculated."""
    df = df.sort_index()
    if df.index.has_duplicates:
        raise ValueError("duplicate_price_dates")
    return df.loc[[stamp.date() <= expected_session for stamp in df.index]].copy()


def publish_snapshot(rows, universe_count, fetch_started_at, fetch_completed_at,
                     generated_at=None, snapshot_id=None, source=None, *,
                     coverage_policy="minimum", methodology_config=None):
    if coverage_policy not in ("minimum", "per_stock"):
        raise ValueError("coverage_policy must be minimum or per_stock")
    generated_at = generated_at or datetime.now(timezone.utc)
    snapshot_id = snapshot_id or uuid.uuid4().hex
    out = pd.DataFrame(rows).reindex(columns=OUTPUT_COLUMNS)
    out["snapshot_id"] = snapshot_id
    out["signal"] = out["signal"].fillna("WITHHELD")
    out["data_status"] = out["data_status"].fillna("missing")
    out["note"] = out["note"].fillna("")
    expected = last_ose_trading_day(generated_at).isoformat()
    def iso(value):
        return value.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    metadata = dict(schema=SCHEMA, snapshot_id=snapshot_id, data_fetch_started=iso(fetch_started_at),
                    data_fetch_completed=iso(fetch_completed_at), generated_at=iso(generated_at),
                    expected_session=expected, universe_count=str(universe_count),
                    coverage_policy=coverage_policy,
                    # One eligible row is sufficient in per-stock mode. Express
                    # this in the existing ratio contract for older readers.
                    min_coverage_ratio=(str(1 / universe_count) if coverage_policy == "per_stock" and universe_count > 0
                                        else os.getenv("MIN_CURRENT_COVERAGE", "0.9")))
    health = evaluate_snapshot(out.to_dict("records"), metadata, generated_at)
    allowed = set(health["eligible_tickers"])
    for excluded in health["excluded"]:
        out.loc[out["ticker"] == excluded["ticker"], ["data_status", "note"]] = [excluded["data_status"], excluded["reason"]]
    out.loc[~out["ticker"].isin(allowed), ["signal", "primary_count", "position_pct"]] = ["WITHHELD", 0, 0.0]
    rules=methodology_config or load_config()
    metadata.update(methodology_version=VERSION, signal_semantics="research_setups_not_orders", stop_sizing_policy="research_heuristics_not_loss_budget")
    for key in ("rsi14_buy_max","rsi14_sell_min","require_day_up_for_buy","require_day_down_for_sell"):
        metadata[key]=str(rules[key]).lower()
    out["signal_label"]=out["signal"].map(LABELS)
    out["stop_sizing_policy"]="research_only_not_allocation_or_executable_stop"
    metadata.update(status=health["status"], market_data_as_of=health["market_data_as_of"] or "unavailable")
    order = {"BUY": 0, "SELL": 1, "BUY-watch": 2, "SELL-watch": 3, "NEUTRAL": 4, "WITHHELD": 5}
    out = out.assign(_rank=out["signal"].map(order)).sort_values(["_rank", "rsi14"], na_position="last").drop(columns="_rank")
    def write(frame, path):
        header = "# oslo-screener report=" + path + " " + " ".join(f"{k}={v}" for k, v in metadata.items())
        content = header + "\n# columns=" + ",".join(frame.columns) + "\n" + frame.to_csv(index=False, lineterminator="\n")
        Path(path).write_text(content, encoding="utf-8")
        return hashlib.sha256(content.encode()).hexdigest()
    stamp = generated_at.strftime("%Y-%m-%dT%H%M%SZ")
    artifacts = {"latest.csv": out, f"report_{stamp}.csv": out,
                 "buy.csv": out[out.signal == "BUY"], "sell.csv": out[out.signal == "SELL"],
                 "watch_buy.csv": out[out.signal == "BUY-watch"], "watch_sell.csv": out[out.signal == "SELL-watch"],
                 "signals_only.csv": out[out.signal.isin(["BUY", "SELL"])]}
    hashes = {name: write(frame, name) for name, frame in artifacts.items()}
    # Eligibility and exclusions must describe the final serialized row order,
    # including empty dates as read by the independent bundle validator.
    published = csv.DictReader(line for line in Path("latest.csv").read_text().splitlines()
                               if not line.startswith("#"))
    health = evaluate_snapshot(list(published), metadata, generated_at)
    health["artifacts"] = hashes
    health["signal_counts"] = {label: int((out.signal == label).sum()) for label in order}
    health["source"] = source or "Yahoo Finance adjusted daily OHLC via yfinance"
    Path("health.json").write_text(json.dumps(health, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(f"Snapshot {snapshot_id}: {health['status']}; completed session {expected}; {health['coverage']}")
    return health


# ---------- Hovedløp ----------
def run():
    global _history_fetcher
    cfg = load_config()
    tickers = load_tickers()
    rows = []
    fetch_started_at = datetime.now(timezone.utc)
    expected_session = last_ose_trading_day(fetch_started_at)
    backup = EuronextDailySource() if os.getenv('USE_EURONEXT_BACKUP') == '1' else None
    _history_fetcher = YahooHistoryFetcher(expected_session, pause=YF_PAUSE, daily_fallback=backup,
                                          mfi_length=cfg['mfi_length'])

    def write_fetch_diagnostics():
        Path("fetch_diagnostics.json").write_text(json.dumps({
            "expected_session": expected_session.isoformat(),
            "universe_count": len(tickers),
            "requests": _history_fetcher.requests,
            "rate_limited": _history_fetcher.rate_limited,
            "rate_limit_exhausted": _history_fetcher.rate_limit_exhausted,
            "rate_limit_events": _history_fetcher.rate_limit_events,
            "cooldown_seconds": _history_fetcher.cooldown_seconds,
            "metadata_requests": _history_fetcher.metadata_requests,
            "tickers": _history_fetcher.diagnostics,
        }, indent=2) + "\n", encoding="utf-8")

    for index, (t, download) in enumerate(fetch_jobs(tickers), 1):
        context = {"ticker": t}
        try:
            df = download.result()
            if df is None or df.empty:
                rows.append({"ticker": t, "data_status": "missing", "note": "download_failed"})
                continue
            source_latest_date = df.index.max().date().isoformat()
            df = completed_history(df, expected_session)
            if df.empty:
                rows.append({"ticker": t, "data_status": "missing", "source_latest_date": source_latest_date,
                             "note": "no_completed_session_bars"})
                continue
            observed = df.index[-1].date()
            context.update(date=observed.isoformat(), source_latest_date=source_latest_date)
            context.update(assess_liquidity(df, expected_session))
            if not all(col in df for col in ("Close", "High", "Low")):
                raise ValueError("missing_ohlc_columns")
            valid_prices = pd.Series(True, index=df.index)
            for col in ("Close", "High", "Low"):
                valid_prices &= df[col].map(finite) & (df[col] > 0)
            if valid_prices.any():
                context["last_valid_ohlc_date"] = df.index[valid_prices][-1].date().isoformat()
            if observed != expected_session:
                rows.append({**context,
                             "data_status": "stale", "note": "missing_expected_completed_session"})
                continue
            required_history = max(cfg["min_history_days"], cfg["sma50_length"],
                                   cfg["macd_slow"] + cfg["macd_signal"], 2 * cfg["adx_length"])
            if len(df) < required_history:
                rows.append({**context, "data_status": "invalid", "note": "insufficient_indicator_warmup"})
                continue
            if not valid_prices.iloc[-1]:
                bad_columns = [col for col in ("Close", "High", "Low")
                               if not finite(df[col].iloc[-1]) or df[col].iloc[-1] <= 0]
                raise ValueError("missing_or_invalid_required_session_ohlc:" + ",".join(bad_columns))
            if not valid_prices.all():
                raise ValueError("incomplete_historical_ohlc:" + df.index[~valid_prices][0].date().isoformat())

            close = df["Close"]; high = df["High"]; low = df["Low"]; vol = df.get("Volume")
            c0, c1 = close.iloc[-1], close.iloc[-2]
            day_up, day_down = c0 > c1, c0 < c1

            rsi14_series = RSIIndicator(close=close, window=14).rsi()  # 14 beholdes som standard
            rsi6_series  = RSIIndicator(close=close, window=cfg["rsi6_length"]).rsi()
            sma50_series = SMAIndicator(close=close, window=cfg["sma50_length"]).sma_indicator()

            macd_obj = MACD(close=close,
                            window_fast=cfg["macd_fast"],
                            window_slow=cfg["macd_slow"],
                            window_sign=cfg["macd_signal"])
            macd_hist_series = macd_obj.macd_diff()

            adx_obj = ADXIndicator(high=high, low=low, close=close, window=cfg["adx_length"])
            adx_series = adx_obj.adx()

            mfi_series = None
            if df.attrs.get('mfi_history'):
                mfi_data = pd.DataFrame(df.attrs['mfi_history'])
                mfi_series = MFIIndicator(high=mfi_data.High, low=mfi_data.Low, close=mfi_data.Close,
                                         volume=mfi_data.Volume, window=cfg['mfi_length']).money_flow_index()
            elif not df.attrs.get('mixed_price_sources') and vol is not None and not vol.isna().all():
                mfi_series = MFIIndicator(high=high, low=low, close=close, volume=vol, window=cfg["mfi_length"]).money_flow_index()

            rsi14_now = float(rsi14_series.iloc[-1])
            rsi14_prev = float(rsi14_series.iloc[-2]) if not pd.isna(rsi14_series.iloc[-2]) else rsi14_now
            rsi_dir = rsi14_now - rsi14_prev
            rsi6_now = float(rsi6_series.iloc[-1]) if not pd.isna(rsi6_series.iloc[-1]) else np.nan
            sma50_now = float(sma50_series.iloc[-1]) if not pd.isna(sma50_series.iloc[-1]) else np.nan
            macd_hist_now = float(macd_hist_series.iloc[-1]) if not pd.isna(macd_hist_series.iloc[-1]) else np.nan
            adx_now = float(adx_series.iloc[-1]) if not pd.isna(adx_series.iloc[-1]) else np.nan
            mfi_now = float(mfi_series.iloc[-1]) if (mfi_series is not None and not pd.isna(mfi_series.iloc[-1])) else np.nan

            long_gate  = rsi14_now <= cfg["rsi14_buy_max"]
            short_gate = rsi14_now >= cfg["rsi14_sell_min"]

            label, primary_count = classify(
                long_gate, short_gate, day_up, day_down,
                price=float(c0), sma50=sma50_now, macd_hist=macd_hist_now, cfg=cfg
            )

            # Currency metadata is needed only for displayed research candidates,
            # not every neutral name. Failure leaves capacity unknown.
            if label != 'NEUTRAL':
                context.update(assess_liquidity(df, expected_session, fetch_quote_currency(t)))

            risk_text, stop_loss_pct, risk_label = adx_band_with_cfg(adx_now, cfg)
            pos_pct = position_from_primary_and_adx(primary_count, adx_now if not np.isnan(adx_now) else 0.0, cfg)

            rows.append({
                **context,
                "ticker": t,
                "date": df.index[-1].date().isoformat(),
                "source_latest_date": source_latest_date,
                "data_status": "current",
                "note": "; ".join(n for n in (df.attrs.get('source_note', ''),
                                                'mfi_unavailable' if not finite(mfi_now) else '') if n),
                "close": round(float(c0), 4),
                "previous_close": round(float(c1), 4),
                "day_direction": "up" if day_up else "down" if day_down else "flat",
                "rsi14": round(rsi14_now, 2),
                "rsi_dir": round(rsi_dir, 2),
                "macd_hist": round(macd_hist_now, 4) if not np.isnan(macd_hist_now) else np.nan,
                "sma50": round(sma50_now, 4) if not np.isnan(sma50_now) else np.nan,
                "pct_above_sma50": round((float(c0) / sma50_now - 1) * 100, 2) if not np.isnan(sma50_now) and sma50_now != 0 else np.nan,
                "adx14": round(adx_now, 2) if not np.isnan(adx_now) else np.nan,
                "mfi14": round(mfi_now, 2) if not np.isnan(mfi_now) else np.nan,
                "rsi6": round(rsi6_now, 2) if not np.isnan(rsi6_now) else np.nan,
                "signal": label,
                "primary_count": primary_count,
                "stop_loss_pct": stop_loss_pct,
                "position_pct": pos_pct,
                "risk": risk_label
            })

        except Exception as e:
            rows.append({**context, "data_status": "invalid", "note": f"error: {type(e).__name__}: {e}"})
        finally:
            if index % 10 == 0 or index == len(tickers):
                # Keep partial evidence even when the runner times out later.
                write_fetch_diagnostics()
                complete = sum(r.get("status") == "complete" for r in _history_fetcher.diagnostics)
                print(f"Fetched {index}/{len(tickers)} tickers; {complete} complete price histories; "
                      f"{_history_fetcher.requests} requests", flush=True)

    write_fetch_diagnostics()
    mixed = any(r.get('euronext_recovered_sessions') for r in _history_fetcher.diagnostics)
    source = ('Yahoo Finance adjusted history with reconciled Euronext daily observations; '
              'MFI uses one consistent provider per ticker') if mixed else None
    return publish_snapshot(rows, len(tickers), fetch_started_at, datetime.now(timezone.utc),
                            source=source, coverage_policy=cfg["coverage_policy"], methodology_config=cfg)

if __name__ == "__main__":
    run()
