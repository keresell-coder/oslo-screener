# Oslo Børs – Teknisk dagsrapport

Research-only rebound setups. SELL denotes an existing-holder reduction/exit review, never a short instruction. Fixed stop distances and position percentages are legacy heuristics, not executable stops, recommended allocations or loss budgets. Separate KE activity/capacity evidence follows each list. Execution suitability remains unverified; no new liquidity cutoff is introduced.

<!-- snapshot_id=ea9cd7fb0b4b4bdeb9b2765fc80b8ef2 -->

**Forventet avsluttet handelssesjon:** 30.11.2026

**Datastatus:** DEGRADED · 192/199 aktuelle rader

**Generert:** 2026-11-30T19:01:26Z · snapshot ea9cd7fb0b4b4bdeb9b2765fc80b8ef2


**Samlet prosentkrav er midlertidig suspendert. Bare aksjer med aktuelle, gyldige data kan gi signaler.**

**Utelatte aksjer:** 7. Full liste med årsaker står nedenfor.

**Telling:** BUY 5 | SELL 2 | BUY-watch 15 | SELL-watch 21


## Rebound setups — review (legacy BUY codes)

| Context count (heuristic) | Ticker | Close | RSI14 | ΔRSI | MACD | SMA% | ADX | Sec. |
|---:|:------|-----:|-----:|-----:|:----:|:----:|:---:|:----|
| 1 | TRMED.OL | 3.00 | 22.28 | +1.16 | -0.10 ❌ | -28.16 ❌ | 41 🟢 | RSI6 15 ⚠️ · MFI 31 🔴 |
| 1 | BNOR.OL | 508.00 | 31.18 | +0.68 | -2.96 ❌ | -11.08 ❌ | 38 🟢 | RSI6 31 ⚪ · MFI 37 🔴 |
| 1 | MPCC.OL | 22.30 | 26.53 | +0.60 | -0.21 ❌ | -16.96 ❌ | 35 🟢 | RSI6 20 ⚪ · MFI 45 ⚪ |
| 1 | ABG.OL | 6.69 | 28.59 | +1.83 | -0.04 ◻️ | -6.42 ❌ | 30 🟢 | RSI6 23 ⚪ · MFI 7 🔴 |
| 0 | ENVIP.OL | 26.45 | 27.35 | +4.78 | -1.46 ❌ | -27.91 ❌ | 24 ⚪ | RSI6 18 ⚠️ · MFI 9 🔴 |

**TRMED.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 7,182,125; NOK 100k / 500k orders = 1.39% / 6.96% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**BNOR.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 38,261,440; NOK 100k / 500k orders = 0.26% / 1.31% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**MPCC.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 32,775,816; NOK 100k / 500k orders = 0.31% / 1.53% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**ABG.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 1,914,293; NOK 100k / 500k orders = 5.22% / 26.12% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**ENVIP.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 19,167,986; NOK 100k / 500k orders = 0.52% / 2.61% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.


**Example rule qualification (not a validated priority)**

TRMED.OL kvalifiserte via gatekeeper (RSI≤35 & opp-dag). ADX≥25 (🟢).


## Reduction/exit review setups — not short (legacy SELL codes)

| Context count (heuristic) | Ticker | Close | RSI14 | ΔRSI | MACD | SMA% | ADX | Sec. |
|---:|:------|-----:|-----:|-----:|:----:|:----:|:---:|:----|
| 1 | IDEX.OL | 10.90 | 67.99 | -3.21 | 0.15 ❌ | 41.78 ❌ | 39 🟢 | RSI6 66 ⚪ · MFI 78 🔴 |
| 0 | ELO.OL | 37.90 | 65.62 | -1.14 | 0.10 ❌ | 7.70 ❌ | 23 ⚪ | RSI6 72 ⚪ · MFI 74 🔴 |

**IDEX.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 2,326,192; NOK 100k / 500k orders = 4.30% / 21.49% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**ELO.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 6,830,066; NOK 100k / 500k orders = 1.46% / 7.32% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.


**Example rule qualification (not a validated priority)**

IDEX.OL kvalifiserte via gatekeeper (RSI≥65 & ned-dag). ADX≥25 (🟢).


## BUY-watch — rebound review (alphabetical, not proximity-ranked)

| Missing setup conditions (not ranked) | Ticker | Close | RSI14 | ΔRSI | MACD | SMA% | ADX | Sec. |
|:-------|:------|-----:|-----:|-----:|:----:|:----:|:---:|:----|
| RSI <=35 met; Needs up-close (current down); SMA50/MACD are confirmations only, not missing hard gates | AGLX.OL | 12.00 | 27.87 | -2.46 | -0.06 ❌ | -15.00 ❌ | 26 🟢 | RSI6 12 ⚪ · MFI 46 ⚪ |
| RSI <=35 met; Needs up-close (current down); SMA50/MACD are confirmations only, not missing hard gates | AQUA.OL | 8.12 | 33.25 | -17.11 | -0.04 ◻️ | -4.73 ❌ | 21 ⚪ | RSI6 21 ⚪ · MFI 34 ⚪ |
| RSI <=35 met; Needs up-close (current down); SMA50/MACD are confirmations only, not missing hard gates | COSH.OL | 111.00 | 24.24 | -0.87 | -1.96 ❌ | -14.23 ❌ | 28 🟢 | RSI6 20 ⚪ · MFI 21 ⚪ |
| RSI <=35 met; Needs up-close (current down); SMA50/MACD are confirmations only, not missing hard gates | CRNA.OL | 8.41 | 31.43 | -3.25 | -0.03 ◻️ | -18.45 ❌ | 24 ⚪ | RSI6 22 ⚪ · MFI 22 ⚪ |
| RSI <=35 met; Needs up-close (current down); SMA50/MACD are confirmations only, not missing hard gates | ELABS.OL | 1.54 | 18.47 | -1.14 | -0.12 ❌ | -46.95 ❌ | 26 🟢 | RSI6 8 ⚪ · MFI 9 ⚪ |
| RSI <=35 met; Needs up-close (current down); SMA50/MACD are confirmations only, not missing hard gates | ENSU.OL | 0.37 | 21.56 | -4.78 | -0.01 ◻️ | -31.49 ❌ | 39 🟢 | RSI6 15 ⚪ · MFI 16 ⚪ |
| RSI <=35 met; Needs up-close (current down); SMA50/MACD are confirmations only, not missing hard gates | GENO.OL | 13.64 | 26.85 | -0.07 | -0.28 ❌ | -27.22 ❌ | 34 🟢 | RSI6 15 ⚪ · MFI 9 ⚪ |
| RSI <=35 met; Needs up-close (current down); SMA50/MACD are confirmations only, not missing hard gates | HAVI.OL | 0.62 | 24.82 | -7.04 | -0.00 ◻️ | -31.52 ❌ | 42 🟢 | RSI6 15 ⚪ · MFI 52 ⚪ |
| RSI <=35 met; Needs up-close (current down); SMA50/MACD are confirmations only, not missing hard gates | HPUR.OL | 3.00 | 29.23 | -1.85 | -0.05 ❌ | -30.59 ❌ | 21 ⚪ | RSI6 15 ⚪ · MFI 31 ⚪ |
| RSI <=35 met; Needs up-close (current down); SMA50/MACD are confirmations only, not missing hard gates | NOM.OL | 0.30 | 33.11 | -0.92 | -0.01 ◻️ | -56.80 ❌ | 10 ⚠️ | RSI6 19 ⚪ · MFI 24 ⚪ |
| RSI <=35 met; Needs up-close (current down); SMA50/MACD are confirmations only, not missing hard gates | OTOVO.OL | 7.38 | 29.90 | -3.32 | -0.05 ◻️ | -15.69 ❌ | 13 ⚠️ | RSI6 13 ⚪ · MFI 32 ⚪ |
| RSI <=35 met; Needs up-close (current down); SMA50/MACD are confirmations only, not missing hard gates | TOM.OL | 82.30 | 33.37 | -0.40 | -1.45 ❌ | -10.98 ❌ | 35 🟢 | RSI6 34 ⚪ · MFI 24 ⚪ |
| RSI <=35 met; Needs up-close (current down); SMA50/MACD are confirmations only, not missing hard gates | VAR.OL | 44.00 | 28.05 | -0.03 | -0.39 ❌ | -13.15 ❌ | 41 🟢 | RSI6 22 ⚪ · MFI 46 ⚪ |
| RSI <=35 met; Needs up-close (current down); SMA50/MACD are confirmations only, not missing hard gates | VOIM.OL | 0.07 | 25.99 | -1.64 | 0.00 ◻️ | -66.22 ❌ | 24 ⚪ | RSI6 14 ⚪ · MFI 25 ⚪ |
| RSI <=35 met; Needs up-close (current down); SMA50/MACD are confirmations only, not missing hard gates | VOW.OL | 2.07 | 28.00 | -1.52 | -0.04 ◻️ | -25.19 ❌ | 30 🟢 | RSI6 25 ⚪ · MFI 22 ⚪ |

**AGLX.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 326,920; NOK 100k / 500k orders = 30.59% / 152.94% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**AQUA.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 269,869; NOK 100k / 500k orders = 37.05% / 185.27% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**COSH.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 19,704,529; NOK 100k / 500k orders = 0.51% / 2.54% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**CRNA.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 28,387,397; NOK 100k / 500k orders = 0.35% / 1.76% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**ELABS.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 637,330; NOK 100k / 500k orders = 15.69% / 78.45% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**ENSU.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 537,584; NOK 100k / 500k orders = 18.60% / 93.01% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**GENO.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 4,468,972; NOK 100k / 500k orders = 2.24% / 11.19% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**HAVI.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 111,226; NOK 100k / 500k orders = 89.91% / 449.53% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**HPUR.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 388,020; NOK 100k / 500k orders = 25.77% / 128.86% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**NOM.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 1,627,870; NOK 100k / 500k orders = 6.14% / 30.71% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**OTOVO.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 214,012; NOK 100k / 500k orders = 46.73% / 233.63% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**TOM.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 66,596,739; NOK 100k / 500k orders = 0.15% / 0.75% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**VAR.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 329,865,678; NOK 100k / 500k orders = 0.03% / 0.15% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**VOIM.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 59,742; NOK 100k / 500k orders = 167.39% / 836.93% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**VOW.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 2,593,875; NOK 100k / 500k orders = 3.86% / 19.28% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.


## SELL-watch — reduction/exit review, not short (alphabetical)

| Missing setup conditions (not ranked) | Ticker | Close | RSI14 | ΔRSI | MACD | SMA% | ADX | Sec. |
|:-------|:------|-----:|-----:|-----:|:----:|:----:|:---:|:----|
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | 2020.OL | 46.22 | 90.06 | +4.41 | 2.97 ❌ | 318.83 ❌ | 55 🟢 | RSI6 94 ⚪ · MFI 96 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | ACR.OL | 4.56 | 65.61 | +16.31 | 0.04 ◻️ | 6.47 ❌ | 26 🟢 | RSI6 83 ⚪ · MFI 59 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | AFG.OL | 203.50 | 67.93 | +4.23 | 0.05 ❌ | 5.90 ❌ | 22 ⚪ | RSI6 76 ⚪ · MFI 72 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | AKVA.OL | 160.00 | 65.13 | +3.17 | -0.28 ✅ | 2.76 ❌ | 47 🟢 | RSI6 61 ⚪ · MFI 19 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | DOFG.OL | 139.80 | 73.19 | +2.02 | 1.79 ❌ | 10.63 ❌ | 15 ⚠️ | RSI6 90 ⚪ · MFI 38 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | HUNT.OL | 23.55 | 71.47 | +8.15 | 0.62 ❌ | 32.18 ❌ | 18 ⚠️ | RSI6 82 ⚪ · MFI 79 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | KID.OL | 153.00 | 76.51 | +1.26 | 0.07 ❌ | 13.88 ❌ | 49 🟢 | RSI6 85 ⚪ · MFI 63 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | KOG.OL | 363.70 | 66.79 | +3.12 | 0.77 ❌ | 11.98 ❌ | 18 ⚠️ | RSI6 80 ⚪ · MFI 64 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | MEDI.OL | 354.00 | 84.22 | +2.35 | 2.06 ❌ | 21.12 ❌ | 39 🟢 | RSI6 94 ⚪ · MFI 74 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | MORLD.OL | 29.10 | 74.60 | +2.42 | 0.17 ❌ | 19.05 ❌ | 30 🟢 | RSI6 84 ⚪ · MFI 71 ⚪ |
| RSI >=65 met; Needs down-close (current flat); SMA50/MACD are confirmations only, not missing hard gates | NKR.OL | 21.50 | 77.84 | +0.00 | 0.06 ❌ | 27.50 ❌ | 54 🟢 | RSI6 82 ⚪ · MFI 73 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | PLSV.OL | 53.40 | 67.86 | +7.53 | 0.29 ❌ | 9.77 ❌ | 16 ⚠️ | RSI6 82 ⚪ · MFI 63 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | PROT.OL | 492.20 | 71.24 | +3.94 | 0.06 ❌ | 10.44 ❌ | 33 🟢 | RSI6 81 ⚪ · MFI 57 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | PUBLI.OL | 18.49 | 68.32 | +6.39 | 0.06 ❌ | 10.91 ❌ | 20 ⚠️ | RSI6 79 ⚪ · MFI 58 ⚪ |
| RSI >=65 met; Needs down-close (current flat); SMA50/MACD are confirmations only, not missing hard gates | SAGA.OL | 1.66 | 69.19 | +0.00 | 0.02 ◻️ | 7.58 ❌ | 56 🟢 | RSI6 81 ⚪ · MFI 70 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | STECH.OL | 96.80 | 75.94 | +3.40 | 0.50 ❌ | 12.32 ❌ | 20 ⚪ | RSI6 87 ⚪ · MFI 93 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | STRO.OL | 11.00 | 66.39 | +2.00 | 0.02 ◻️ | 8.10 ❌ | 30 🟢 | RSI6 72 ⚪ · MFI 79 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | SUBC.OL | 355.00 | 66.73 | +3.94 | 4.50 ❌ | 9.47 ❌ | 20 ⚠️ | RSI6 82 ⚪ · MFI 71 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | TEKNA.OL | 7.38 | 67.23 | +4.96 | 0.08 ❌ | 18.52 ❌ | 42 🟢 | RSI6 78 ⚪ · MFI 76 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | VEI.OL | 234.00 | 66.25 | +1.09 | -0.11 ✅ | 8.05 ❌ | 33 🟢 | RSI6 66 ⚪ · MFI 86 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | VISTN.OL | 19.50 | 65.14 | +13.68 | 0.04 ◻️ | 7.90 ❌ | 14 ⚠️ | RSI6 73 ⚪ · MFI 72 ⚪ |

**2020.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 27,018,137; NOK 100k / 500k orders = 0.37% / 1.85% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**ACR.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 1,205,366; NOK 100k / 500k orders = 8.30% / 41.48% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**AFG.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 8,758,966; NOK 100k / 500k orders = 1.14% / 5.71% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**AKVA.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 499,367; NOK 100k / 500k orders = 20.03% / 100.13% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**DOFG.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 57,882,664; NOK 100k / 500k orders = 0.17% / 0.86% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**HUNT.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 69,066,992; NOK 100k / 500k orders = 0.14% / 0.72% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**KID.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 11,317,678; NOK 100k / 500k orders = 0.88% / 4.42% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**KOG.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 375,248,586; NOK 100k / 500k orders = 0.03% / 0.13% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**MEDI.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 5,161,528; NOK 100k / 500k orders = 1.94% / 9.69% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**MORLD.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 9,256,967; NOK 100k / 500k orders = 1.08% / 5.40% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**NKR.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 4,088,121; NOK 100k / 500k orders = 2.45% / 12.23% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**PLSV.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 10,251,570; NOK 100k / 500k orders = 0.98% / 4.88% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**PROT.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 30,222,373; NOK 100k / 500k orders = 0.33% / 1.65% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**PUBLI.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 6,624,829; NOK 100k / 500k orders = 1.51% / 7.55% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**SAGA.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 106,266; NOK 100k / 500k orders = 94.10% / 470.52% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**STECH.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 911,241; NOK 100k / 500k orders = 10.97% / 54.87% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**STRO.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 386,352; NOK 100k / 500k orders = 25.88% / 129.42% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**SUBC.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 101,752,801; NOK 100k / 500k orders = 0.10% / 0.49% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**TEKNA.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 420,078; NOK 100k / 500k orders = 23.81% / 119.03% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**VEI.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 23,415,123; NOK 100k / 500k orders = 0.43% / 2.14% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**VISTN.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-09-08 to 2026-11-30, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 64,681; NOK 100k / 500k orders = 154.60% / 773.02% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.


## Aksjer uten nødvendige data

Disse aksjene er ikke med i signallistene. Manglende data betyr ikke at en aksje er avnotert.

| Aksje | Datastatus | Observasjonsdato | Årsak |
|---|---|---|---|
| BIEN.OL | stale | 2026-11-27 | missing_expected_completed_session |
| CADLR.OL | stale | 2026-11-05 | missing_expected_completed_session |
| GYL.OL | stale | 2026-11-27 | missing_expected_completed_session |
| HSPG.OL | stale | 2026-11-27 | missing_expected_completed_session |
| MELG.OL | stale | 2026-11-27 | missing_expected_completed_session |
| OUTLT.OL | invalid | 2026-11-30 | insufficient_indicator_warmup |
| TRSB.OL | stale | 2026-11-27 | missing_expected_completed_session |


---

**Kontroller:** Datakontroll: avsluttet handelssesjon, raddekning og snapshot-integritet verifisert. Datastatus degraded; begrensninger: ingen strukturelle avvik.

_Event- og fundamentaldekning: ikke tilgjengelig i denne tekniske screeningen. BUY/SELL er tekniske oppsett, ikke verifiserte handelsanbefalinger._
