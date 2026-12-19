# Oslo Børs – Teknisk dagsrapport

Research-only rebound setups. SELL denotes an existing-holder reduction/exit review, never a short instruction. Fixed stop distances and position percentages are legacy heuristics, not executable stops, recommended allocations or loss budgets. Separate KE activity/capacity evidence follows each list. Execution suitability remains unverified; no new liquidity cutoff is introduced.

<!-- snapshot_id=b938b64fe04c4cddb02f5beeded1c8f1 -->

**Forventet avsluttet handelssesjon:** 18.12.2026

**Datastatus:** DEGRADED · 255/289 aktuelle rader

**Generert:** 2026-12-19T09:42:05Z · snapshot b938b64fe04c4cddb02f5beeded1c8f1


**Samlet prosentkrav er midlertidig suspendert. Bare aksjer med aktuelle, gyldige data kan gi signaler.**

**Utelatte aksjer:** 34. Full liste med årsaker står nedenfor.

**Telling:** BUY 4 | SELL 3 | BUY-watch 16 | SELL-watch 23


## Rebound setups — review (legacy BUY codes)

| Context count (heuristic) | Ticker | Close | RSI14 | ΔRSI | MACD | SMA% | ADX | Sec. |
|---:|:------|-----:|-----:|-----:|:----:|:----:|:---:|:----|
| 2 | GENO.OL | 13.44 | 32.71 | +4.72 | 0.17 ✅ | -20.39 ❌ | 41 🟢 | RSI6 44 ⚪ · MFI 41 ⚪ |
| 1 | 5PG.OL | 0.49 | 28.09 | +1.63 | 0.02 ◻️ | -33.01 ❌ | 40 🟢 | RSI6 40 ⚪ · MFI 21 🔴 |
| 1 | INSTA.OL | 4.26 | 27.12 | +4.06 | -0.05 ◻️ | -11.87 ❌ | 31 🟢 | RSI6 23 ⚪ · MFI 5 🔴 |
| 0 | LOKO.OL | 0.36 | 28.03 | +5.19 | -0.00 ◻️ | -30.97 ❌ | 16 ⚠️ | RSI6 28 ⚪ · MFI 26 🔴 |

**GENO.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 3,120,039; NOK 100k / 500k orders = 3.21% / 16.03% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**5PG.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 131,195; NOK 100k / 500k orders = 76.22% / 381.11% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**INSTA.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 498,540; NOK 100k / 500k orders = 20.06% / 100.29% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**LOKO.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 1,697,963; NOK 100k / 500k orders = 5.89% / 29.45% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.


**Example rule qualification (not a validated priority)**

GENO.OL kvalifiserte via gatekeeper (RSI≤35 & opp-dag). MACD støtter (✅). ADX≥25 (🟢).


## Reduction/exit review setups — not short (legacy SELL codes)

| Context count (heuristic) | Ticker | Close | RSI14 | ΔRSI | MACD | SMA% | ADX | Sec. |
|---:|:------|-----:|-----:|-----:|:----:|:----:|:---:|:----|
| 1 | NSKOG.OL | 41.90 | 69.66 | -0.50 | 0.49 ❌ | 9.11 ❌ | 32 🟢 | RSI6 79 ⚪ · MFI 72 🔴 |
| 1 | DFENS.OL | 16.95 | 76.44 | -2.32 | 0.36 ❌ | 27.65 ❌ | 31 🟢 | RSI6 80 ⚪ · MFI 87 🔴 |
| 1 | HUNT.OL | 27.95 | 69.08 | -6.82 | 0.49 ❌ | 42.74 ❌ | 30 🟢 | RSI6 70 ⚪ · MFI 73 🔴 |

**NSKOG.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 5,536,351; NOK 100k / 500k orders = 1.81% / 9.03% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**DFENS.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 12,089,634; NOK 100k / 500k orders = 0.83% / 4.14% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**HUNT.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 108,012,288; NOK 100k / 500k orders = 0.09% / 0.46% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.


**Example rule qualification (not a validated priority)**

NSKOG.OL kvalifiserte via gatekeeper (RSI≥65 & ned-dag). ADX≥25 (🟢).


## BUY-watch — rebound review (alphabetical, not proximity-ranked)

| Missing setup conditions (not ranked) | Ticker | Close | RSI14 | ΔRSI | MACD | SMA% | ADX | Sec. |
|:-------|:------|-----:|-----:|-----:|:----:|:----:|:---:|:----|
| RSI <=35 met; Needs up-close (current down); SMA50/MACD are confirmations only, not missing hard gates | AFISH.OL | 18.50 | 29.71 | -8.45 | -0.16 ❌ | -17.03 ❌ | 27 🟢 | RSI6 12 ⚪ · MFI 7 ⚪ |
| RSI <=35 met; Needs up-close (current down); SMA50/MACD are confirmations only, not missing hard gates | BCS.OL | 5.36 | 34.90 | -5.89 | -0.06 ❌ | -14.08 ❌ | 21 ⚪ | RSI6 32 ⚪ · MFI 34 ⚪ |
| RSI <=35 met; Needs up-close (current down); SMA50/MACD are confirmations only, not missing hard gates | CAVEN.OL | 3.30 | 30.74 | -2.40 | -0.04 ◻️ | -26.77 ❌ | 21 ⚪ | RSI6 23 ⚪ · MFI 21 ⚪ |
| RSI <=35 met; Needs up-close (current down); SMA50/MACD are confirmations only, not missing hard gates | CYVIZ.OL | 12.00 | 32.77 | -1.10 | 0.32 ✅ | -32.96 ❌ | 42 🟢 | RSI6 46 ⚪ · MFI 8 ⚪ |
| RSI <=35 met; Needs up-close (current down); SMA50/MACD are confirmations only, not missing hard gates | DELIA.OL | 14.88 | 26.62 | -1.49 | -0.19 ❌ | -14.50 ❌ | 38 🟢 | RSI6 20 ⚪ · MFI 18 ⚪ |
| RSI <=35 met; Needs up-close (current flat); SMA50/MACD are confirmations only, not missing hard gates | GIGA.OL | 2.30 | 20.79 | +0.00 | -0.01 ◻️ | -44.37 ❌ | 50 🟢 | RSI6 14 ⚪ · MFI 32 ⚪ |
| RSI <=35 met; Needs up-close (current flat); SMA50/MACD are confirmations only, not missing hard gates | HBC.OL | 0.88 | 30.72 | +0.00 | -0.00 ◻️ | -21.21 ❌ | 26 🟢 | RSI6 26 ⚪ · MFI 11 ⚪ |
| RSI <=35 met; Needs up-close (current flat); SMA50/MACD are confirmations only, not missing hard gates | HDLY.OL | 10.40 | 33.90 | +0.00 | 0.30 ✅ | -29.63 ❌ | 42 🟢 | RSI6 39 ⚪ · MFI 88 ⚪ |
| RSI <=35 met; Needs up-close (current down); SMA50/MACD are confirmations only, not missing hard gates | HPUR.OL | 2.18 | 32.94 | -0.27 | -0.00 ◻️ | -42.31 ❌ | 25 ⚪ | RSI6 33 ⚪ · MFI 26 ⚪ |
| RSI <=35 met; Needs up-close (current flat); SMA50/MACD are confirmations only, not missing hard gates | HSPG.OL | 113.00 | 30.41 | +0.00 | -0.87 ❌ | -8.14 ❌ | 23 ⚪ | RSI6 23 ⚪ · MFI 43 ⚪ |
| RSI <=35 met; Needs up-close (current down); SMA50/MACD are confirmations only, not missing hard gates | IOX.OL | 1.51 | 34.81 | -1.49 | 0.00 ◻️ | -26.64 ❌ | 28 🟢 | RSI6 30 ⚪ · MFI 39 ⚪ |
| RSI <=35 met; Needs up-close (current flat); SMA50/MACD are confirmations only, not missing hard gates | KING.OL | 0.65 | 34.06 | +0.00 | -0.02 ◻️ | -12.47 ❌ | 15 ⚠️ | RSI6 18 ⚪ · MFI 4 ⚪ |
| RSI <=35 met; Needs up-close (current down); SMA50/MACD are confirmations only, not missing hard gates | KLDVK.OL | 1.06 | 22.59 | -0.56 | -0.00 ◻️ | -59.47 ❌ | 36 🟢 | RSI6 9 ⚪ · MFI 3 ⚪ |
| RSI <=35 met; Needs up-close (current flat); SMA50/MACD are confirmations only, not missing hard gates | NISB.OL | 100.00 | 32.94 | +0.00 | -0.40 ❌ | -3.93 ❌ | 14 ⚠️ | RSI6 18 ⚪ · MFI 60 ⚪ |
| RSI <=35 met; Needs up-close (current down); SMA50/MACD are confirmations only, not missing hard gates | OTOVO.OL | 6.34 | 29.89 | -1.69 | -0.06 ❌ | -20.65 ❌ | 24 ⚪ | RSI6 24 ⚪ · MFI 8 ⚪ |
| RSI <=35 met; Needs up-close (current down); SMA50/MACD are confirmations only, not missing hard gates | STRO.OL | 9.26 | 32.52 | -0.77 | -0.29 ❌ | -11.77 ❌ | 34 🟢 | RSI6 20 ⚪ · MFI 44 ⚪ |

**AFISH.OL**: KE suitability: Ineligible under daily-trading requirement: vendor reports 13/60 zero-volume sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 3,296; NOK 100k / 500k orders = 3033.61% / 15168.06% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**BCS.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 221,704; NOK 100k / 500k orders = 45.11% / 225.53% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**CAVEN.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 80,575; NOK 100k / 500k orders = 124.11% / 620.54% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**CYVIZ.OL**: KE suitability: Ineligible under daily-trading requirement: vendor reports 9/60 zero-volume sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 117,962; NOK 100k / 500k orders = 84.77% / 423.87% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**DELIA.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 1,035,790; NOK 100k / 500k orders = 9.65% / 48.27% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**GIGA.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 142,952; NOK 100k / 500k orders = 69.95% / 349.77% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**HBC.OL**: KE suitability: Ineligible under daily-trading requirement: vendor reports 1/60 zero-volume sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 85,582; NOK 100k / 500k orders = 116.85% / 584.24% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**HDLY.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 51,935; NOK 100k / 500k orders = 192.55% / 962.74% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**HPUR.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 367,346; NOK 100k / 500k orders = 27.22% / 136.11% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**HSPG.OL**: KE suitability: Ineligible under daily-trading requirement: vendor reports 38/60 zero-volume sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). Order-size comparison unavailable. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**IOX.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 93,412; NOK 100k / 500k orders = 107.05% / 535.27% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**KING.OL**: KE suitability: Ineligible under daily-trading requirement: vendor reports 3/60 zero-volume sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 18,358; NOK 100k / 500k orders = 544.72% / 2723.58% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**KLDVK.OL**: KE suitability: Ineligible under daily-trading requirement: vendor reports 4/60 zero-volume sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 16,013; NOK 100k / 500k orders = 624.51% / 3122.54% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**NISB.OL**: KE suitability: Ineligible under daily-trading requirement: vendor reports 29/60 zero-volume sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 52; NOK 100k / 500k orders = 190476.19% / 952380.95% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**OTOVO.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 207,182; NOK 100k / 500k orders = 48.27% / 241.33% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**STRO.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 500,636; NOK 100k / 500k orders = 19.97% / 99.87% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.


## SELL-watch — reduction/exit review, not short (alphabetical)

| Missing setup conditions (not ranked) | Ticker | Close | RSI14 | ΔRSI | MACD | SMA% | ADX | Sec. |
|:-------|:------|-----:|-----:|-----:|:----:|:----:|:---:|:----|
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | AFG.OL | 222.50 | 81.79 | +2.86 | 0.55 ❌ | 11.72 ❌ | 39 🟢 | RSI6 88 ⚪ · MFI 81 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | APR.OL | 42.30 | 65.91 | +3.43 | 0.37 ❌ | 18.06 ❌ | 29 🟢 | RSI6 76 ⚪ · MFI 76 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | ARR.OL | 5.86 | 67.42 | +1.75 | 0.08 ❌ | 13.03 ❌ | 31 🟢 | RSI6 81 ⚪ · MFI 83 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | ATEA.OL | 186.80 | 77.00 | +2.90 | 1.57 ❌ | 11.93 ❌ | 31 🟢 | RSI6 87 ⚪ · MFI 92 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | AUTO.OL | 17.39 | 65.09 | +0.15 | 0.14 ❌ | 11.84 ❌ | 21 ⚪ | RSI6 74 ⚪ · MFI 59 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | CLOUD.OL | 13.54 | 71.27 | +9.74 | 0.05 ❌ | 6.88 ❌ | 19 ⚠️ | RSI6 89 ⚪ · MFI 88 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | EAM.OL | 0.68 | 67.59 | +15.81 | 0.01 ◻️ | 7.31 ❌ | 8 ⚠️ | RSI6 86 ⚪ · MFI 54 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | ENDUR.OL | 163.00 | 84.13 | +2.31 | 0.79 ❌ | 20.33 ❌ | 50 🟢 | RSI6 96 ⚪ · MFI 95 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | GOD.OL | 17.40 | 74.61 | +4.83 | 0.15 ❌ | 15.93 ❌ | 26 🟢 | RSI6 87 ⚪ · MFI 73 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | HAVI.OL | 0.90 | 65.40 | +2.07 | 0.03 ◻️ | 10.10 ❌ | 32 🟢 | RSI6 84 ⚪ · MFI 93 ⚪ |
| RSI >=65 met; Needs down-close (current flat); SMA50/MACD are confirmations only, not missing hard gates | IDEX.OL | 14.00 | 68.50 | +0.00 | 0.08 ❌ | 46.27 ❌ | 33 🟢 | RSI6 73 ⚪ · MFI 37 ⚪ |
| RSI >=65 met; Needs down-close (current flat); SMA50/MACD are confirmations only, not missing hard gates | JACK.OL | 6.29 | 67.27 | +0.00 | -0.01 ◻️ | 4.08 ❌ | 27 🟢 | RSI6 75 ⚪ · MFI 70 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | NKR.OL | 22.50 | 66.89 | +4.32 | -0.16 ✅ | 18.21 ❌ | 49 🟢 | RSI6 59 ⚪ · MFI 65 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | PLGC.OL | 17.20 | 73.41 | +31.60 | -0.01 ◻️ | 10.48 ❌ | 38 🟢 | RSI6 82 ⚪ · MFI 98 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | SMOP.OL | 66.20 | 70.51 | +0.89 | 0.61 ❌ | 21.21 ❌ | 24 ⚪ | RSI6 84 ⚪ · MFI 80 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | SNTIA.OL | 103.60 | 70.94 | +4.26 | -0.10 ✅ | 14.25 ❌ | 42 🟢 | RSI6 77 ⚪ · MFI 79 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | STST.OL | 45.00 | 67.93 | +4.94 | 0.20 ❌ | 8.14 ❌ | 32 🟢 | RSI6 80 ⚪ · MFI 69 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | SUBC.OL | 384.40 | 65.40 | +0.67 | -0.24 ✅ | 13.18 ❌ | 34 🟢 | RSI6 66 ⚪ · MFI 82 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | VEI.OL | 242.00 | 67.86 | +3.13 | -0.60 ✅ | 7.97 ❌ | 36 🟢 | RSI6 69 ⚪ · MFI 82 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | VVL.OL | 460.00 | 76.25 | +8.93 | 1.86 ❌ | 6.47 ❌ | 13 ⚠️ | RSI6 94 ⚪ · MFI 99 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | WWIB.OL | 942.00 | 69.22 | +8.92 | 1.39 ❌ | 9.95 ❌ | 25 ⚪ | RSI6 79 ⚪ · MFI 84 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | XPLRA.OL | 29.10 | 71.96 | +4.25 | 0.40 ❌ | 21.70 ❌ | 30 🟢 | RSI6 85 ⚪ · MFI 83 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | ZAP.OL | 74.40 | 77.32 | +3.51 | 1.10 ❌ | 23.81 ❌ | 32 🟢 | RSI6 89 ⚪ · MFI 92 ⚪ |

**AFG.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 12,517,314; NOK 100k / 500k orders = 0.80% / 3.99% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**APR.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 2,325,359; NOK 100k / 500k orders = 4.30% / 21.50% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**ARR.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 1,503,584; NOK 100k / 500k orders = 6.65% / 33.25% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**ATEA.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 13,401,311; NOK 100k / 500k orders = 0.75% / 3.73% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**AUTO.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 67,784,731; NOK 100k / 500k orders = 0.15% / 0.74% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**CLOUD.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 3,019,088; NOK 100k / 500k orders = 3.31% / 16.56% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**EAM.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 439,040; NOK 100k / 500k orders = 22.78% / 113.88% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**ENDUR.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 12,595,192; NOK 100k / 500k orders = 0.79% / 3.97% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**GOD.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 1,966,058; NOK 100k / 500k orders = 5.09% / 25.43% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**HAVI.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 132,099; NOK 100k / 500k orders = 75.70% / 378.50% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**IDEX.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 5,227,890; NOK 100k / 500k orders = 1.91% / 9.56% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**JACK.OL**: KE suitability: Ineligible under daily-trading requirement: vendor reports 6/60 zero-volume sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 2,620,038; NOK 100k / 500k orders = 3.82% / 19.08% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**NKR.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 4,175,704; NOK 100k / 500k orders = 2.39% / 11.97% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**PLGC.OL**: KE suitability: Ineligible under daily-trading requirement: vendor reports 34/60 zero-volume sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 3,420; NOK 100k / 500k orders = 2923.98% / 14619.88% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**SMOP.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 18,530,560; NOK 100k / 500k orders = 0.54% / 2.70% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**SNTIA.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 15,784,160; NOK 100k / 500k orders = 0.63% / 3.17% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**STST.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 234,355; NOK 100k / 500k orders = 42.67% / 213.35% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**SUBC.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 106,425,887; NOK 100k / 500k orders = 0.09% / 0.47% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**VEI.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 19,441,064; NOK 100k / 500k orders = 0.51% / 2.57% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**VVL.OL**: KE suitability: Ineligible under daily-trading requirement: vendor reports 3/60 zero-volume sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 22,807; NOK 100k / 500k orders = 438.46% / 2192.31% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**WWIB.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 5,262,843; NOK 100k / 500k orders = 1.90% / 9.50% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**XPLRA.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 2,370,058; NOK 100k / 500k orders = 4.22% / 21.10% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**ZAP.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-28 to 2026-12-18, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 30,763,633; NOK 100k / 500k orders = 0.33% / 1.63% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.


## Aksjer uten nødvendige data

Disse aksjene er ikke med i signallistene. Manglende data betyr ikke at en aksje er avnotert.

| Aksje | Datastatus | Observasjonsdato | Årsak |
|---|---|---|---|
| AHTS.OL | invalid | — | error: HistoryUnavailable: inconsistent_dividend_adjustment:2026-04-29 |
| AJAXR.OL | invalid | 2026-12-18 | insufficient_indicator_warmup |
| AKVA.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-12-16,2026-12-17,2026-12-18 |
| BINT.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-08-10 |
| BWLPG.OL | invalid | — | error: HistoryUnavailable: inconsistent_dividend_adjustment:2026-06-11 |
| BWO.OL | invalid | — | error: HistoryUnavailable: inconsistent_dividend_adjustment:2026-05-21,2026-08-27,2026-11-30 |
| CADLR.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc: 32 sessions; retry budget exceeded |
| CDLR.OL | invalid | 2026-12-18 | insufficient_indicator_warmup |
| CMBTO.OL | invalid | — | error: HistoryUnavailable: inconsistent_dividend_adjustment:2026-04-14,2026-06-02,2026-10-15,2026-12-08 |
| COSH.OL | invalid | — | error: HistoryUnavailable: inconsistent_dividend_adjustment:2026-11-25 |
| CTUS.OL | invalid | 2026-12-18 | insufficient_indicator_warmup |
| DDRIL.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-08-07 |
| FRO.OL | invalid | — | error: HistoryUnavailable: inconsistent_dividend_adjustment:2026-06-11,2026-09-17,2026-12-08 |
| GKP.OL | invalid | — | error: HistoryUnavailable: inconsistent_dividend_adjustment:2026-04-09,2026-09-10 |
| GOLDR.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-12-11 |
| HAFNI.OL | invalid | — | error: HistoryUnavailable: inconsistent_dividend_adjustment:2026-06-03,2026-09-07 |
| HEDER.OL | invalid | 2026-12-18 | insufficient_indicator_warmup |
| HSHP.OL | invalid | — | error: HistoryUnavailable: inconsistent_dividend_adjustment:2026-04-17,2026-05-18,2026-06-19,2026-07-17,2026-08-20,2026-09-17,2026-10-16,2026-11-20,2026-12-18 |
| IWS.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-04-30 |
| JAREN.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-09-10 |
| JIN.OL | invalid | — | error: HistoryUnavailable: inconsistent_dividend_adjustment:2026-05-28 |
| KCC.OL | invalid | — | error: HistoryUnavailable: inconsistent_dividend_adjustment:2026-11-02 |
| MPCES.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-09-10 |
| MVW.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-05-28 |
| NGS.OL | invalid | 2026-12-18 | insufficient_indicator_warmup |
| OCEAN.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-05-28 |
| OET.OL | invalid | — | error: HistoryUnavailable: inconsistent_dividend_adjustment:2026-05-27,2026-08-13,2026-11-20 |
| OMC.OL | invalid | 2026-12-18 | insufficient_indicator_warmup |
| POL.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-05-28 |
| PROXI.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-08-03 |
| PUBLI.OL | invalid | — | error: HistoryUnavailable: inconsistent_dividend_adjustment:2026-06-29,2026-09-29 |
| SNI.OL | invalid | — | error: HistoryUnavailable: inconsistent_dividend_adjustment:2026-04-21,2026-11-24 |
| SWON.OL | invalid | — | error: HistoryUnavailable: inconsistent_dividend_adjustment:2026-05-27 |
| WAWI.OL | invalid | — | error: HistoryUnavailable: inconsistent_dividend_adjustment:2026-08-26 |


---

**Kontroller:** Datakontroll: avsluttet handelssesjon, raddekning og snapshot-integritet verifisert. Datastatus degraded; begrensninger: ingen strukturelle avvik.

_Event- og fundamentaldekning: ikke tilgjengelig i denne tekniske screeningen. BUY/SELL er tekniske oppsett, ikke verifiserte handelsanbefalinger._
