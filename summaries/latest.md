# Oslo Børs – Teknisk dagsrapport

Research-only rebound setups. SELL denotes an existing-holder reduction/exit review, never a short instruction. Fixed stop distances and position percentages are legacy heuristics, not executable stops, recommended allocations or loss budgets. Separate KE activity/capacity evidence follows each list. Execution suitability remains unverified; no new liquidity cutoff is introduced.

<!-- snapshot_id=40e63cf5186d494f904660bd5619ed59 -->

**Forventet avsluttet handelssesjon:** 28.12.2026

**Datastatus:** DEGRADED · 235/286 aktuelle rader

**Generert:** 2026-12-29T05:04:37Z · snapshot 40e63cf5186d494f904660bd5619ed59


**Samlet prosentkrav er midlertidig suspendert. Bare aksjer med aktuelle, gyldige data kan gi signaler.**

**Utelatte aksjer:** 51. Full liste med årsaker står nedenfor.

**Telling:** BUY 3 | SELL 10 | BUY-watch 13 | SELL-watch 42


## Rebound setups — review (legacy BUY codes)

| Context count (heuristic) | Ticker | Close | RSI14 | ΔRSI | MACD | SMA% | ADX | Sec. |
|---:|:------|-----:|-----:|-----:|:----:|:----:|:---:|:----|
| 1 | BARRA.OL | 0.40 | 33.43 | +17.41 | -0.01 ◻️ | -11.38 ❌ | 66 🟢 | RSI6 33 ⚪ · MFI 16 🔴 |
| 1 | GIGA.OL | 2.25 | 20.60 | +0.59 | 0.03 ◻️ | -42.34 ❌ | 54 🟢 | RSI6 15 ⚠️ · MFI 5 🔴 |
| 0 | NISB.OL | 97.96 | 27.42 | +0.21 | -0.71 ❌ | -5.43 ❌ | 19 ⚠️ | RSI6 12 ⚠️ · MFI 51 🟢 |

**BARRA.OL**: KE suitability: Ineligible under daily-trading requirement: vendor reports 25/60 zero-volume sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 2,112; NOK 100k / 500k orders = 4735.52% / 23677.62% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**GIGA.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 163,058; NOK 100k / 500k orders = 61.33% / 306.64% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**NISB.OL**: KE suitability: Ineligible under daily-trading requirement: vendor reports 28/60 zero-volume sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 416; NOK 100k / 500k orders = 24033.84% / 120169.20% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.


**Example rule qualification (not a validated priority)**

BARRA.OL kvalifiserte via gatekeeper (RSI≤35 & opp-dag). ADX≥25 (🟢).


## Reduction/exit review setups — not short (legacy SELL codes)

| Context count (heuristic) | Ticker | Close | RSI14 | ΔRSI | MACD | SMA% | ADX | Sec. |
|---:|:------|-----:|-----:|-----:|:----:|:----:|:---:|:----|
| 2 | PROT.OL | 528.50 | 65.53 | -0.43 | -1.20 ✅ | 9.56 ❌ | 32 🟢 | RSI6 66 ⚪ · MFI 66 🔴 |
| 1 | HERMA.OL | 15.90 | 65.98 | -4.56 | 0.26 ❌ | 9.41 ❌ | 61 🟢 | RSI6 71 ⚪ · MFI 80 🔴 |
| 1 | ENDUR.OL | 168.60 | 80.45 | -2.12 | 1.08 ❌ | 21.05 ❌ | 54 🟢 | RSI6 83 ⚠️ · MFI 80 🔴 |
| 1 | EIOF.OL | 18.50 | 65.01 | -1.33 | 0.05 ◻️ | 7.07 ❌ | 47 🟢 | RSI6 69 ⚪ · MFI 97 🔴 |
| 1 | ARR.OL | 5.94 | 65.56 | -4.57 | 0.04 ◻️ | 13.85 ❌ | 36 🟢 | RSI6 68 ⚪ · MFI 71 🔴 |
| 1 | PRS.OL | 4.71 | 66.01 | -0.21 | 0.11 ❌ | 10.46 ❌ | 26 🟢 | RSI6 80 ⚠️ · MFI 64 🔴 |
| 0 | KMAR.OL | 64.68 | 65.39 | -1.61 | 0.43 ❌ | 9.11 ❌ | 24 ⚪ | RSI6 73 ⚪ · MFI 76 🔴 |
| 0 | VVL.OL | 468.00 | 70.38 | -2.60 | 2.97 ❌ | 7.32 ❌ | 22 ⚪ | RSI6 71 ⚪ · MFI 97 🔴 |
| 0 | BOUV.OL | 55.90 | 71.05 | -0.79 | 0.43 ❌ | 9.33 ❌ | 20 ⚠️ | RSI6 83 ⚠️ · MFI 84 🔴 |
| 0 | ENTRA.OL | 106.80 | 65.72 | -3.32 | 0.06 ❌ | 6.93 ❌ | 14 ⚠️ | RSI6 69 ⚪ · MFI 63 🔴 |

**PROT.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 53,075,070; NOK 100k / 500k orders = 0.19% / 0.94% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**HERMA.OL**: KE suitability: Ineligible under daily-trading requirement: vendor reports 8/60 zero-volume sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 74,576; NOK 100k / 500k orders = 134.09% / 670.46% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**ENDUR.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 17,743,712; NOK 100k / 500k orders = 0.56% / 2.82% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**EIOF.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 247,840; NOK 100k / 500k orders = 40.35% / 201.74% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**ARR.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 1,811,235; NOK 100k / 500k orders = 5.52% / 27.61% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**PRS.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 5,192,363; NOK 100k / 500k orders = 1.93% / 9.63% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**KMAR.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 46,116,101; NOK 100k / 500k orders = 0.22% / 1.08% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**VVL.OL**: KE suitability: Ineligible under daily-trading requirement: vendor reports 3/60 zero-volume sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 83,534; NOK 100k / 500k orders = 119.71% / 598.56% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**BOUV.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 4,204,228; NOK 100k / 500k orders = 2.38% / 11.89% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**ENTRA.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 10,931,211; NOK 100k / 500k orders = 0.91% / 4.57% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.


**Example rule qualification (not a validated priority)**

PROT.OL kvalifiserte via gatekeeper (RSI≥65 & ned-dag). MACD støtter (✅). ADX≥25 (🟢).


## BUY-watch — rebound review (alphabetical, not proximity-ranked)

| Missing setup conditions (not ranked) | Ticker | Close | RSI14 | ΔRSI | MACD | SMA% | ADX | Sec. |
|:-------|:------|-----:|-----:|-----:|:----:|:----:|:---:|:----|
| RSI <=35 met; Needs up-close (current down); SMA50/MACD are confirmations only, not missing hard gates | 5PG.OL | 0.44 | 22.62 | -2.96 | 0.01 ◻️ | -36.80 ❌ | 38 🟢 | RSI6 19 ⚪ · MFI 21 ⚪ |
| RSI <=35 met; Needs up-close (current flat); SMA50/MACD are confirmations only, not missing hard gates | AFISH.OL | 19.00 | 34.65 | +0.00 | -0.21 ❌ | -13.32 ❌ | 29 🟢 | RSI6 27 ⚪ · MFI 58 ⚪ |
| RSI <=35 met; Needs up-close (current down); SMA50/MACD are confirmations only, not missing hard gates | AIX.OL | 2.70 | 34.96 | -4.66 | -0.00 ◻️ | -12.47 ❌ | 62 🟢 | RSI6 34 ⚪ · MFI 29 ⚪ |
| RSI <=35 met; Needs up-close (current down); SMA50/MACD are confirmations only, not missing hard gates | HBC.OL | 0.86 | 31.65 | -2.17 | 0.00 ◻️ | -20.24 ❌ | 30 🟢 | RSI6 29 ⚪ · MFI 7 ⚪ |
| RSI <=35 met; Needs up-close (current down); SMA50/MACD are confirmations only, not missing hard gates | HDLY.OL | 10.00 | 33.60 | -0.78 | 0.22 ✅ | -27.65 ❌ | 40 🟢 | RSI6 34 ⚪ · MFI 79 ⚪ |
| RSI <=35 met; Needs up-close (current down); SMA50/MACD are confirmations only, not missing hard gates | HKY.OL | 41.20 | 34.25 | -7.43 | -0.18 ❌ | -8.27 ❌ | 73 🟢 | RSI6 30 ⚪ · MFI 20 ⚪ |
| RSI <=35 met; Needs up-close (current down); SMA50/MACD are confirmations only, not missing hard gates | HPUR.OL | 1.89 | 28.95 | -1.62 | 0.01 ◻️ | -45.81 ❌ | 25 🟢 | RSI6 21 ⚪ · MFI 7 ⚪ |
| RSI <=35 met; Needs up-close (current down); SMA50/MACD are confirmations only, not missing hard gates | HSPG.OL | 110.02 | 27.01 | -7.69 | -0.41 ❌ | -9.74 ❌ | 26 🟢 | RSI6 18 ⚪ · MFI 76 ⚪ |
| RSI <=35 met; Needs up-close (current flat); SMA50/MACD are confirmations only, not missing hard gates | KLDVK.OL | 1.03 | 22.52 | +0.00 | 0.01 ◻️ | -55.78 ❌ | 41 🟢 | RSI6 11 ⚪ · MFI 3 ⚪ |
| RSI <=35 met; Needs up-close (current down); SMA50/MACD are confirmations only, not missing hard gates | NBX.OL | 0.38 | 28.55 | -2.21 | -0.00 ◻️ | -20.13 ❌ | 11 ⚠️ | RSI6 14 ⚪ · MFI 33 ⚪ |
| RSI <=35 met; Needs up-close (current down); SMA50/MACD are confirmations only, not missing hard gates | NOM.OL | 0.21 | 34.19 | -1.72 | 0.02 ◻️ | -51.44 ❌ | 8 ⚠️ | RSI6 29 ⚪ · MFI 59 ⚪ |
| RSI <=35 met; Needs up-close (current down); SMA50/MACD are confirmations only, not missing hard gates | OTOVO.OL | 6.10 | 31.06 | -0.44 | -0.07 ❌ | -21.18 ❌ | 33 🟢 | RSI6 30 ⚪ · MFI 8 ⚪ |
| RSI <=35 met; Needs up-close (current down); SMA50/MACD are confirmations only, not missing hard gates | ZLNA.OL | 14.35 | 33.33 | -11.98 | -0.12 ❌ | -14.28 ❌ | 11 ⚠️ | RSI6 19 ⚪ · MFI 22 ⚪ |

**5PG.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 163,061; NOK 100k / 500k orders = 61.33% / 306.63% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**AFISH.OL**: KE suitability: Ineligible under daily-trading requirement: vendor reports 13/60 zero-volume sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 8,338; NOK 100k / 500k orders = 1199.29% / 5996.46% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**AIX.OL**: KE suitability: Ineligible under daily-trading requirement: vendor reports 19/60 zero-volume sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 3,773; NOK 100k / 500k orders = 2650.73% / 13253.63% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**HBC.OL**: KE suitability: Ineligible under daily-trading requirement: vendor reports 1/60 zero-volume sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 85,582; NOK 100k / 500k orders = 116.85% / 584.24% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**HDLY.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 51,935; NOK 100k / 500k orders = 192.55% / 962.74% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**HKY.OL**: KE suitability: Ineligible under daily-trading requirement: vendor reports 8/60 zero-volume sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 32,620; NOK 100k / 500k orders = 306.57% / 1532.83% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**HPUR.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 184,285; NOK 100k / 500k orders = 54.26% / 271.32% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**HSPG.OL**: KE suitability: Ineligible under daily-trading requirement: vendor reports 37/60 zero-volume sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). Order-size comparison unavailable. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**KLDVK.OL**: KE suitability: Ineligible under daily-trading requirement: vendor reports 4/60 zero-volume sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 19,409; NOK 100k / 500k orders = 515.21% / 2576.07% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**NBX.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 228,455; NOK 100k / 500k orders = 43.77% / 218.86% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**NOM.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 348,916; NOK 100k / 500k orders = 28.66% / 143.30% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**OTOVO.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 222,044; NOK 100k / 500k orders = 45.04% / 225.18% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**ZLNA.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 316,585; NOK 100k / 500k orders = 31.59% / 157.94% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.


## SELL-watch — reduction/exit review, not short (alphabetical)

| Missing setup conditions (not ranked) | Ticker | Close | RSI14 | ΔRSI | MACD | SMA% | ADX | Sec. |
|:-------|:------|-----:|-----:|-----:|:----:|:----:|:---:|:----|
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | AFG.OL | 227.00 | 85.33 | +0.37 | 0.49 ❌ | 12.06 ❌ | 42 🟢 | RSI6 93 ⚪ · MFI 74 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | AKAST.OL | 10.76 | 66.28 | +1.47 | 0.09 ❌ | 9.23 ❌ | 24 ⚪ | RSI6 77 ⚪ · MFI 75 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | ATEA.OL | 190.80 | 78.98 | +0.83 | 1.45 ❌ | 12.78 ❌ | 39 🟢 | RSI6 88 ⚪ · MFI 93 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | AURG.OL | 269.50 | 65.21 | +7.72 | 0.72 ❌ | 2.77 ❌ | 42 🟢 | RSI6 74 ⚪ · MFI 25 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | AUTO.OL | 17.75 | 66.71 | +0.26 | 0.14 ❌ | 12.72 ❌ | 26 🟢 | RSI6 74 ⚪ · MFI 66 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | BOHUS.OL | 43.90 | 68.59 | +1.59 | 0.15 ❌ | 7.04 ❌ | 19 ⚠️ | RSI6 79 ⚪ · MFI 48 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | BONHR.OL | 299.50 | 65.14 | +6.56 | -0.03 ◻️ | 7.95 ❌ | 25 🟢 | RSI6 75 ⚪ · MFI 71 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | BRG.OL | 163.00 | 68.11 | +1.48 | 0.66 ❌ | 6.02 ❌ | 32 🟢 | RSI6 80 ⚪ · MFI 87 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | CAPT.OL | 195.56 | 65.68 | +4.12 | 2.01 ❌ | 8.76 ❌ | 18 ⚠️ | RSI6 81 ⚪ · MFI 64 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | CLOUD.OL | 13.66 | 70.11 | +1.13 | 0.09 ❌ | 6.48 ❌ | 25 ⚪ | RSI6 80 ⚪ · MFI 89 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | DOFG.OL | 152.80 | 71.83 | +2.79 | 0.56 ❌ | 14.93 ❌ | 24 ⚪ | RSI6 80 ⚪ · MFI 70 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | ENH.OL | 6.86 | 69.53 | +7.49 | 0.05 ❌ | 8.40 ❌ | 20 ⚠️ | RSI6 81 ⚪ · MFI 66 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | GOD.OL | 18.15 | 79.34 | +1.49 | 0.19 ❌ | 19.43 ❌ | 33 🟢 | RSI6 92 ⚪ · MFI 80 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | HAVI.OL | 1.35 | 83.72 | +0.58 | 0.07 ❌ | 63.30 ❌ | 37 🟢 | RSI6 94 ⚪ · MFI 93 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | HUNT.OL | 32.10 | 75.55 | +1.99 | 0.58 ❌ | 56.27 ❌ | 34 🟢 | RSI6 82 ⚪ · MFI 83 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | KOG.OL | 405.40 | 66.64 | +0.15 | -0.18 ✅ | 14.23 ❌ | 33 🟢 | RSI6 70 ⚪ · MFI 56 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | MEDI.OL | 356.00 | 66.10 | +4.03 | -1.45 ✅ | 9.90 ❌ | 35 🟢 | RSI6 74 ⚪ · MFI 51 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | MORLD.OL | 32.25 | 74.63 | +7.34 | -0.00 ◻️ | 19.08 ❌ | 37 🟢 | RSI6 83 ⚪ · MFI 56 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | NAS.OL | 14.68 | 73.25 | +0.62 | 0.04 ◻️ | 13.44 ❌ | 42 🟢 | RSI6 81 ⚪ · MFI 76 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | NKR.OL | 24.00 | 76.81 | +2.83 | -0.03 ◻️ | 22.15 ❌ | 47 🟢 | RSI6 83 ⚪ · MFI 75 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | NORCO.OL | 38.80 | 70.91 | +4.18 | 0.21 ❌ | 5.04 ❌ | 26 🟢 | RSI6 89 ⚪ · MFI 74 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | NRC.OL | 10.64 | 73.88 | +10.54 | 0.14 ❌ | 14.45 ❌ | 26 🟢 | RSI6 87 ⚪ · MFI 89 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | NSKOG.OL | 43.10 | 73.92 | +2.33 | 0.26 ❌ | 12.63 ❌ | 35 🟢 | RSI6 85 ⚪ · MFI 78 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | ODF.OL | 133.00 | 66.40 | +3.90 | 0.47 ❌ | 8.02 ❌ | 23 ⚪ | RSI6 75 ⚪ · MFI 69 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | ODFB.OL | 132.60 | 66.60 | +5.29 | 0.44 ❌ | 9.07 ❌ | 28 🟢 | RSI6 75 ⚪ · MFI 75 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | OKEA.OL | 50.30 | 66.05 | +6.97 | 0.22 ❌ | 10.10 ❌ | 18 ⚠️ | RSI6 74 ⚪ · MFI 79 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | ORK.OL | 111.30 | 66.13 | +0.28 | -0.13 ✅ | 6.93 ❌ | 34 🟢 | RSI6 71 ⚪ · MFI 63 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | PEXIP.OL | 82.70 | 66.74 | +0.22 | 0.27 ❌ | 11.27 ❌ | 19 ⚠️ | RSI6 71 ⚪ · MFI 72 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | PLGC.OL | 18.00 | 78.02 | +9.93 | 0.14 ❌ | 13.87 ❌ | 42 🟢 | RSI6 86 ⚪ · MFI 98 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | SB68.OL | 224.85 | 68.77 | +7.18 | 0.84 ❌ | 7.34 ❌ | 18 ⚠️ | RSI6 79 ⚪ · MFI 16 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | SEA1.OL | 28.30 | 65.20 | +2.34 | 0.19 ❌ | 7.61 ❌ | 17 ⚠️ | RSI6 79 ⚪ · MFI 63 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | SMOP.OL | 68.40 | 73.83 | +0.63 | 0.63 ❌ | 22.22 ❌ | 30 🟢 | RSI6 89 ⚪ · MFI 76 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | SNTIA.OL | 105.80 | 74.80 | +1.44 | 0.10 ❌ | 14.13 ❌ | 45 🟢 | RSI6 85 ⚪ · MFI 84 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | SOFF.OL | 77.90 | 70.01 | +2.50 | 0.50 ❌ | 11.65 ❌ | 20 ⚠️ | RSI6 80 ⚪ · MFI 75 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | SOMA.OL | 31.60 | 69.50 | +0.94 | 0.28 ❌ | 12.15 ❌ | 14 ⚠️ | RSI6 75 ⚪ · MFI 73 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | SUBC.OL | 405.00 | 73.06 | +0.90 | 1.20 ❌ | 17.54 ❌ | 37 🟢 | RSI6 83 ⚪ · MFI 82 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | TECH.OL | 2.49 | 69.41 | +14.67 | 0.10 ❌ | 47.70 ❌ | 27 🟢 | RSI6 80 ⚪ · MFI 81 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | TGS.OL | 152.80 | 65.27 | +2.71 | 1.32 ❌ | 11.46 ❌ | 16 ⚠️ | RSI6 76 ⚪ · MFI 85 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | VEI.OL | 249.00 | 76.76 | +2.81 | 0.06 ❌ | 9.37 ❌ | 39 🟢 | RSI6 88 ⚪ · MFI 80 ⚪ |
| RSI >=65 met; Needs down-close (current up); SMA50/MACD are confirmations only, not missing hard gates | WWI.OL | 984.00 | 65.67 | +3.01 | 2.81 ❌ | 8.13 ❌ | 27 🟢 | RSI6 76 ⚪ · MFI 70 ⚪ |

**AFG.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 12,680,505; NOK 100k / 500k orders = 0.79% / 3.94% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**AKAST.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 7,352,230; NOK 100k / 500k orders = 1.36% / 6.80% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**ATEA.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 17,140,125; NOK 100k / 500k orders = 0.58% / 2.92% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**AURG.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 91,759; NOK 100k / 500k orders = 108.98% / 544.91% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**AUTO.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 66,462,478; NOK 100k / 500k orders = 0.15% / 0.75% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**BOHUS.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 3,022,312; NOK 100k / 500k orders = 3.31% / 16.54% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**BONHR.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 6,400,706; NOK 100k / 500k orders = 1.56% / 7.81% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**BRG.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 11,290,485; NOK 100k / 500k orders = 0.89% / 4.43% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**CAPT.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 44,552,032; NOK 100k / 500k orders = 0.22% / 1.12% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**CLOUD.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 3,079,717; NOK 100k / 500k orders = 3.25% / 16.24% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**DOFG.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 59,123,091; NOK 100k / 500k orders = 0.17% / 0.85% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**ENH.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 13,388,001; NOK 100k / 500k orders = 0.75% / 3.73% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**GOD.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 2,764,697; NOK 100k / 500k orders = 3.62% / 18.09% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**HAVI.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 204,730; NOK 100k / 500k orders = 48.84% / 244.22% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**HUNT.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 105,240,541; NOK 100k / 500k orders = 0.10% / 0.48% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**KOG.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 437,494,677; NOK 100k / 500k orders = 0.02% / 0.11% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**MEDI.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 9,005,754; NOK 100k / 500k orders = 1.11% / 5.55% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**MORLD.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 12,357,740; NOK 100k / 500k orders = 0.81% / 4.05% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**NAS.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 63,134,831; NOK 100k / 500k orders = 0.16% / 0.79% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**NKR.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 3,965,055; NOK 100k / 500k orders = 2.52% / 12.61% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**NORCO.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 13,116,056; NOK 100k / 500k orders = 0.76% / 3.81% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**NRC.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 2,075,045; NOK 100k / 500k orders = 4.82% / 24.10% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**NSKOG.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 5,661,911; NOK 100k / 500k orders = 1.77% / 8.83% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**ODF.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 4,113,376; NOK 100k / 500k orders = 2.43% / 12.16% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**ODFB.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 1,361,707; NOK 100k / 500k orders = 7.34% / 36.72% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**OKEA.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 12,003,854; NOK 100k / 500k orders = 0.83% / 4.17% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**ORK.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 182,385,416; NOK 100k / 500k orders = 0.05% / 0.27% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**PEXIP.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 12,099,764; NOK 100k / 500k orders = 0.83% / 4.13% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**PLGC.OL**: KE suitability: Ineligible under daily-trading requirement: vendor reports 32/60 zero-volume sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 1,846; NOK 100k / 500k orders = 5418.29% / 27091.46% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**SB68.OL**: KE suitability: Ineligible under daily-trading requirement: vendor reports 20/60 zero-volume sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 2,114; NOK 100k / 500k orders = 4729.25% / 23646.25% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**SEA1.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 2,286,235; NOK 100k / 500k orders = 4.37% / 21.87% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**SMOP.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 17,181,745; NOK 100k / 500k orders = 0.58% / 2.91% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**SNTIA.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 14,029,042; NOK 100k / 500k orders = 0.71% / 3.56% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**SOFF.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 8,450,975; NOK 100k / 500k orders = 1.18% / 5.92% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**SOMA.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 5,560,296; NOK 100k / 500k orders = 1.80% / 8.99% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**SUBC.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 103,698,057; NOK 100k / 500k orders = 0.10% / 0.48% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**TECH.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 837,609; NOK 100k / 500k orders = 11.94% / 59.69% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**TGS.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 45,161,339; NOK 100k / 500k orders = 0.22% / 1.11% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**VEI.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 20,702,589; NOK 100k / 500k orders = 0.48% / 2.42% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.

**WWI.OL**: KE suitability: Daily activity: vendor reports positive volume on 60/60 expected open sessions (window 2026-10-02 to 2026-12-28, Yahoo Finance). 20-session median unadjusted-close × volume proxy NOK 11,659,164; NOK 100k / 500k orders = 0.86% / 4.29% of proxy. Execution suitability unverified; not exchange-confirmed turnover, depth or guaranteed fills. No safe participation cutoff assumed.


## Aksjer uten nødvendige data

Disse aksjene er ikke med i signallistene. Manglende data betyr ikke at en aksje er avnotert.

| Aksje | Datastatus | Observasjonsdato | Årsak |
|---|---|---|---|
| ACR.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-12-28 |
| AHTS.OL | invalid | — | error: HistoryUnavailable: inconsistent_dividend_adjustment:2026-04-29 |
| AJAXR.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-12-28 |
| BINT.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-08-10 |
| BSP.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-12-28 |
| BWLPG.OL | invalid | — | error: HistoryUnavailable: inconsistent_dividend_adjustment:2026-06-11 |
| BWO.OL | invalid | — | error: HistoryUnavailable: inconsistent_dividend_adjustment:2026-05-21,2026-08-27,2026-11-30 |
| CDLR.OL | invalid | 2026-12-28 | insufficient_indicator_warmup |
| CMBTO.OL | invalid | — | error: HistoryUnavailable: inconsistent_dividend_adjustment:2026-04-14,2026-06-02,2026-10-15,2026-12-08 |
| CONTX.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-12-28 |
| COSH.OL | invalid | — | error: HistoryUnavailable: inconsistent_dividend_adjustment:2026-11-25 |
| CTUS.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-12-28 |
| CYVIZ.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-12-28 |
| DDRIL.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-08-07 |
| DELIA.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-12-28 |
| FRO.OL | invalid | — | error: HistoryUnavailable: inconsistent_dividend_adjustment:2026-06-11,2026-09-17,2026-12-08 |
| GKP.OL | invalid | — | error: HistoryUnavailable: inconsistent_dividend_adjustment:2026-04-09,2026-09-10 |
| GOLDR.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-12-11 |
| GYL.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-12-28 |
| HAFNI.OL | invalid | — | error: HistoryUnavailable: inconsistent_dividend_adjustment:2026-06-03,2026-09-07 |
| HEDER.OL | invalid | 2026-12-28 | insufficient_indicator_warmup |
| HSHP.OL | invalid | — | error: HistoryUnavailable: inconsistent_dividend_adjustment:2026-04-17,2026-05-18,2026-06-19,2026-07-17,2026-08-20,2026-09-17,2026-10-16,2026-11-20,2026-12-18 |
| HUDL.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-12-28 |
| IWS.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-04-30 |
| JAREN.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-09-10 |
| JIN.OL | invalid | — | error: HistoryUnavailable: inconsistent_dividend_adjustment:2026-05-28 |
| KCC.OL | invalid | — | error: HistoryUnavailable: inconsistent_dividend_adjustment:2026-11-02 |
| KIT.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-12-28 |
| MOWI.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-12-28 |
| MPCES.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-09-10 |
| MVW.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-05-28 |
| NCOD.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-12-28 |
| NGS.OL | invalid | 2026-12-28 | insufficient_indicator_warmup |
| OCEAN.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-05-28 |
| OET.OL | invalid | — | error: HistoryUnavailable: inconsistent_dividend_adjustment:2026-05-27,2026-08-13,2026-11-20 |
| OMC.OL | invalid | 2026-12-28 | insufficient_indicator_warmup |
| POL.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-05-28 |
| PROXI.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-08-03 |
| PUBLI.OL | invalid | — | error: HistoryUnavailable: inconsistent_dividend_adjustment:2026-06-29,2026-09-29 |
| PYRUM.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-12-28 |
| REFL.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-12-28 |
| RING.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-12-28 |
| ROM.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-12-28 |
| SALME.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-12-28 |
| SBNOR.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-12-28 |
| SNI.OL | invalid | — | error: HistoryUnavailable: inconsistent_dividend_adjustment:2026-04-21,2026-11-24 |
| SPOG.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-12-28 |
| SWON.OL | invalid | — | error: HistoryUnavailable: inconsistent_dividend_adjustment:2026-05-27 |
| TRSB.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-12-28 |
| VISTN.OL | invalid | — | error: HistoryUnavailable: incomplete_historical_ohlc:2026-12-28 |
| WAWI.OL | invalid | — | error: HistoryUnavailable: inconsistent_dividend_adjustment:2026-08-26 |


---

**Kontroller:** Datakontroll: avsluttet handelssesjon, raddekning og snapshot-integritet verifisert. Datastatus degraded; begrensninger: ingen strukturelle avvik.

_Event- og fundamentaldekning: ikke tilgjengelig i denne tekniske screeningen. BUY/SELL er tekniske oppsett, ikke verifiserte handelsanbefalinger._
