# Oslo Børs Screener (RSI14/RSI6, SMA50, MACD, ADX, MFI)

**Formål:** Automatisk daglig screening av Oslo Børs, Euronext Expand Oslo og Euronext Growth Oslo (Yahoo Finance `.OL`), med BUY/SELL/Watch-signaler og risikomodul.

## Hvordan kjøre lokalt
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python screener.py
```

## Oppdatere/latest.csv og bygge rapport manuelt

`scripts/build_report.py` bygger dagsrapport fra lokal `latest.csv`.

```bash
# kjør screeneren først, slik at latest.csv finnes lokalt
python screener.py

# bygg dagsrapport i summaries/
python scripts/build_report.py
```

## Tickerunivers

`universe.yaml` styrer hvilke Oslo-noterte aksjer som følges: hvilke markeder (MIC-koder) som hentes automatisk, pluss `include`/`exclude` for manuelle unntak.

Alle tre markeder (`XOSL`, `XOAS`, `MERK`) er med. Screeneren leser hele `tickers.txt`, slik at en Yahoo-feil eller kort IPO-historikk ikke skjuler en notert aksje fra rapportens dekningsgrunnlag. `valid_tickers.txt` og `invalid_tickers.csv` er diagnostikk fra den ukentlige kontrollen. `SCREENER_TICKERS_FILE` kan velge en annen liste ved lokal testing; det eldre eksplisitte `VALID_TICKERS_FILE` støttes fortsatt.

`instruments.csv` bevarer ISIN og marked for hvert symbol fra samme universsynkronisering. En aksje uten entydig børsidentitet kan ikke bruke børsens prisbackup.

Ukessynken utelater tegningsretter som Euronext merker med `TR`, `Subscription Right(s)` eller `Tegningsrett(er)` sist i instrumentnavnet, også med et etterfølgende nummer. Disse vises i jobbsammendraget selv når aksjelisten er uendret. Filteret bruker navnet, slik at en aksje som `HUNT` beholdes. Bruk `exclude` for andre navneformer.

```bash
# hent noterte aksjer fra Euronext og oppdater tickers.txt
python sync_universe.py

# verifiser mot Yahoo → valid_tickers.txt + invalid_tickers.csv
python validate_tickers.py
```

Begge skriptene avbryter uten å skrive filer hvis listen krymper unormalt mye (strupet/feilende nedlasting ser ellers ut som en masseavnotering). Overstyr med `FORCE_SYNC=1` henholdsvis `ALLOW_TICKER_SHRINK=1` når endringen er reell. Valideringen bruker samme historikk-krav som screeneren (`min_history_days` i `config.yaml`).

## Drift, datakvalitet og publisering

`Daily Screener` har tre gratis forsøk per handelssesjon: 19:37 og 23:37 UTC mandag–fredag, samt 03:37 UTC tirsdag–lørdag. Første forsøk er 20:37 CET / 21:37 CEST; siste forsøk er 04:37 CET / 05:37 CEST neste morgen. Dette gir Yahoo tid til å ferdigstille dagsdata og margin før børsåpning kl. 09:00 Oslo. Fredagens siste forsøk er lørdag morgen. GitHub kan forsinke eller miste planlagte kjøringer; tidspunktene er mål, ikke en garantert leveringstid.

`yahoo_history.py` henter ni måneders historikk med eksplisitt sluttdato, inkludert manglende observasjoner. Den venter mellom **alle** forespørsler (standard 0,6 sekunder), og prøver nettverksfeil på nytt opptil tre ganger med økende ventetid. Inntil åtte ufullstendige/manglende sesjoner per aksje hentes på nytt én dag av gangen. Dette håndterer feilen der Yahoo gir blank Close i lange forespørsler, men komplett dagsbar i en kort forespørsel. Hele OHLCV-baren og Yahoo Adjusted Close må være gyldig; historiske hull, ugyldige priser og umulige OHLC-forhold blokkerer aksjen. Det lages ingen priser fra intradagdata, gamle sluttkurser eller interpolering. Yahoo-ratebegrensning stanser flere nedlastinger i den kjøringen og overlater neste forsøk til planen.

Yahoo sine justeringsfaktorer brukes først etter at hele vinduet er validert. Historikken lastes på nytt hver kjøring for å ta med senere splitt-/utbyttejusteringer. Nye selskaper må ha nok ekte historikk for indikatorenes oppvarming, også SMA50. Alle indikatorer beregnes **etter** at uavsluttede dagsbarer er fjernet. `fetch_diagnostics.json` lagres som Actions-artifact med forespørselsantall, gjenhentede datoer og gjenværende feil. Yahoo er fortsatt en gratis kilde uten oppetidsgaranti; gyldighetskontrollene gjelder også etter vellykket HTTP-svar.

`USE_EURONEXT_BACKUP=1` aktiverer en eksperimentell leser for Euronexts historiske CSV-nedlasting. **Ingen arbeidsflyt aktiverer den.** [Nettsidens vilkår](https://www.euronext.com/en/terms-use) begrenser systematisk og automatisert innhenting; teknisk tilgjengelighet er ikke en tillatelse til fast drift. Slik bruk må avklares med datakilden først. Dette er en annen tjeneste enn Euronexts [gratis MiFID-handelsfiler](https://marketdata.euronext.com/data-reporting-service/trades-file), som har egne vilkår.

CSV-leseren krever ingen nettleser. Instrumentets ISIN, marked, datoer og OHLCV kontrolleres. En børsobservasjon brukes bare når prisgrunnlaget stemmer med en komplett Yahoo-observasjon. Justeringsfaktoren må komme fra samme dato eller en avstemt nabodato uten mellomliggende utbytte/splitt. Uavklarte kursforskjeller, manglende justeringer og nullhandel med manglende OHLC holdes tilbake. Det konstrueres ingen dagsbarer fra intradagkurser eller fra en eldre sluttkurs.

Ved slik gjenhenting vises kilde og dato i CSV-radens `note` og i diagnostikken. MFI beregnes fra et komplett vindu med samme volumkilde; hvis børsens vindu ikke er komplett, vises MFI som utilgjengelig. Dette hindrer at ulike volumdefinisjoner blandes i én indikator. Både PR-akseptansetesten og ordinær drift bruker Yahoo alene.

`Live free-data acceptance` tester samme fullstendige pris- og rapportløp på GitHubs runner ved relevante PR-er. Rapport og diagnostikk kan lastes ned fra Actions, også når dekningen blokkeres. Denne testen skriver ikke til main eller Pages. En manuell `Daily Screener`-kjøring fra en annen branch bygger også kun review-artifacts; publisering er begrenset til main.

`Free MiFID source audit` kontrollerer en annen, uttrykkelig gratis Euronext-tjeneste med én vanlig HTTP-nedlasting for alle tre Oslo-markedene. `python scripts/audit_mifid.py` bevarer kildefilen lokalt, avstemmer ISIN/marked og identifiserer kanselleringer og uavklarte endringer. GitHub laster bare opp kontrollresultatet. Foreløpige ordrebokkurser og ordrebokvolum **brukes ikke i signaler**: offisiell sluttkurs, totalvolum, justeringer og full historikk må verifiseres først. Tjenestens korte tilgjengelighetsvindu erstatter ikke et historisk arkiv. Se [akseptanseresultatene](docs/free-data-validation.md).

Endringer i produksjonskoden på main utløser også en ny dagskjøring, slik at en rettelse publiseres etter merge uten å vente til neste planlagte forsøk. Prisinnhenting har en øvre grense på 90 minutter. Fire samtidige arbeidere kan vente på trege svar, men deler én pause mellom forespørslene. Fremdrift og delvis diagnostikk lagres for hver tiende aksje, slik at langsomme/avbrutte kjøringer kan undersøkes.

`health.json` og metadata i hver CSV deler `snapshot_id`, `generated_at`, `expected_session`, `market_data_as_of` og `status`. Hver rad har `data_status`, observasjonsdato og en eventuell årsak til at den er utelatt. Fersk genereringstid gjør aldri gamle observasjoner aktuelle. `last_valid_ohlc_date` skiller siste brukbare prisbar fra en nyere datostemplet rad med manglende OHLC; `market_data_as_of` viser siste brukbare observasjon på tvers av universet.

- `current`: 100% av universet har aktuelle, gyldige observasjoner.
- `degraded`: universet er ufullstendig, men minst én aksje består datakontrollen i den midlertidige `per_stock`-modusen. Bare gyldige, aktuelle rader kan gi oppsett. I `minimum`-modus kreves minst `MIN_CURRENT_COVERAGE` (standard 90%).
- `blocked`: ingen gyldige, aktuelle aksjer, ugyldig metadata eller uavsluttet/utdatert sesjon. I `minimum`-modus blokkeres også dekning under prosentkravet. Alle signaler holdes tilbake (`WITHHELD`).
- `coverage` inneholder universe_count, received_count, current, stale, missing, invalid, current_ratio, min_current_ratio og actionable_count.
- `reasons`, `excluded`, `observation_dates` og `signal_counts` forklarer dekningen. `artifacts` inneholder SHA-256 for publiserte CSV-er og rapporter.
- `valid_until` er når neste handelssesjon pluss datamargin er ferdig. Konsumenter skal blokkere en bufret status etter dette tidspunktet, selv om siste kjøring var vellykket.

**Midlertidig dekningspolicy (22. september 2026):** `coverage_policy: per_stock` i `config.yaml` suspenderer 90%-kravet for samlet dekning etter eiers ønske. Ingen ugyldige kurser fylles inn, og kontroller per aksje beholdes. Manglende/ugyldige aksjer vises med årsak i rapporten, på helsesiden og i `health.json`; de gir ikke signaler. Ufullstendige rapporter er merket `degraded`, også ved svært lav dekning. Det finnes ikke et nytt prosentgulv. Null brukbare aksjer gir fortsatt `blocked`.

For å avslutte unntaket, sett `coverage_policy: minimum`; da brukes igjen `MIN_CURRENT_COVERAGE` (standard 0.9). Manglende konfigurasjon og eldre snapshot uten policyfelt bruker `minimum`. Hvert nytt snapshot lagrer policyen i CSV-metadata og helsemanifestet. I den eksisterende ratio-kontrakten representeres kravet om én brukbar aksje som `1 / universe_count`, slik at eldre konsumenter kan lese delvise rapporter uten å godta tomme datasett.

Dette endrer bare samlet dekningspolicy. Utvidet univers og strengere historikkontroll er separate kontroller. Endringen innfører ikke en ny datakilde eller godkjenner de ekskluderte observasjonene.

Alle kategori-CSV-er overskrives også når de er tomme. Rapport, hoved-CSV og kategori-CSV-er valideres som ett snapshot; rapportfeil stanser publisering. En gyldig **blocked**-rapport publiseres med tomme handlingslister og synlig helse, før workflowen markeres feilet. Status er tilgjengelig på https://keresell-coder.github.io/oslo-screener/health.json sammen med de tilhørende filene.

**Yahoo-begrensning:** Alle Yahoo-kall deler nå kø, ventetid og høyst to forsøk etter nedkjøling på fem og ti minutter. En fortsatt gyldig rapport for samme sesjon beholdes når bare rate limiting har redusert dekningen, uten nye motstridende observasjoner eller endrede kontroller. Da hoppes commit og deploy over; et blokkert henteforsøk registreres fortsatt som feil. Se [rate-limit- og publiseringsreglene](docs/yahoo-rate-limits.md). Kode-push starter regresjonstester, ikke en ekstra full datainnhenting.

`scripts/prepare_publication.py` lager én helseside og `.nojekyll` i repo-roten, legger dem i checksum-manifestet og kopierer nøyaktig samme publiseringspakke til `site/`. Både den eldre branch-baserte Pages-byggingen og workflowens Pages-artifact får dermed samme `index.html`, helse, rapport og alle deklarerte CSV-er. Allerede Git-sporede `report_*.csv` og `summaries/*.md` kopieres også fra Git-indeksen, slik at eksisterende arkivlenker virker i begge publiseringsveier uten å publisere uvedkommende lokale endringer. `--stage` validerer begge kopiene og legger bare manifestets eksakte filnavn i Git, også tidsstemplet CSV som ellers er ignorert. Tidligere arkiver endres ikke. Helsesiden starter uverifisert, kontrollerer levende manifest og snapshot-ID, og sperrer ved hentefeil eller utløpt gyldighet.

Pull requests og kodeendringer på main kjører regresjonstester. Direkte avhengigheter er låst til versjonene brukt ved kontrollen:

```bash
pip install -r requirements-dev.txt
python -m pytest -q
python screener.py
python scripts/build_report.py
python scripts/prepare_publication.py
python scripts/validate_snapshot.py --require-report --allow-blocked
python scripts/prepare_publication.py --verify
```

`--allow-blocked` tillater validering av en trygg sperret publisering; det endrer aldri datastatus. Uten flagget gir blocked returkode ulik null.

Kalenderen er kontrollert mot Euronexts 2026-kalender og gjeldende kontanthandelstider: slutt på trading-at-last 16:30 Oslo, 13:10 på onsdag før påske. En konservativ **15 minutters datamargin** kommer i tillegg. 24. og 31. desember er stengt. Primærkildene står i `market_health.py`. **Neste års offisielle kalender må kontrolleres før 2027; ukjente fremtidige år blokkerer oppsett.**

BUY/SELL-reglene er fortsatt RSI-terskel og dagsretning. SMA50/MACD-støtte endrer primærantall, ikke selve merkelappen. ADX-bånd og prosentvise stopp/posisjoner er heuristikker, og nyhets-/fundamentaldekning inngår ikke. Dette er tekniske forskningskandidater, ikke en empirisk validert handelsstrategi.

## Sprint 3 manual observation pilot

The isolated [validation pilot](validation/README.md) imports frozen daily CSV and
weekly case/report evidence into an append-only ledger. It is manually invoked,
not part of production screening or scheduled capture. It makes no execution or
performance claim and preserves unknown availability and missing evidence.


## Separate KE activity and order-size evidence
Technical BUY/SELL/watch classifications are unchanged. `liquidity.py` reports the last 60 expected completed Oslo open sessions, not the last 60 available bars. Explicit vendor zero volume means ineligible under the daily-trading requirement; absent, negative/nonfinite volume, duplicate dates or unverified calendars remain unknown. Positive volume on all sessions is vendor evidence, not independent exchange verification. The existing annual calendar validity boundary is preserved.

Capacity is a separate descriptive comparison: NOK 100,000 and NOK 500,000 divided by the median of unadjusted close × volume on all 20 expected sessions. Confirmed NOK quote currency is required; otherwise no NOK ratio is emitted. This is a price-volume turnover proxy, not actual exchange turnover, order-book depth, execution cost or guaranteed fills. No safe participation threshold is invented, and passing activity never certifies executable capacity. Legacy snapshots show unknown evidence. No schedule, signal threshold or capture job changes.

## Dashboard refresh reliability

The producer's Pages deployment and the separate dashboard publication are two
separate outcomes. The refresh step must not silently succeed when
`DASHBOARD_WORKFLOW_TOKEN` is absent. It now dispatches the exact producer
`snapshot_id`, then checks the public dashboard health and HTML for that snapshot
for up to 15 minutes. An accepted dispatch (HTTP 204) alone is not completion.
A missing/invalid token, stale page or timeout fails the refresh step visibly;
the already-published producer bundle is retained. A published blocked snapshot
still remains blocked, and the existing data-health failure is preserved.

Rollout order (owner approval required):
1. Merge the companion dashboard change accepting the optional `snapshot_id`
   dispatch input and verifying its public deployment.
2. Configure the existing `DASHBOARD_WORKFLOW_TOKEN` repository Actions secret
   with a fine-grained token restricted to `oslo-screener-dashboard` and
   **Actions: write**, or an equivalently scoped GitHub App token mechanism.
   Do not grant unrelated-repository or account-admin access. Track expiration.
3. Merge this producer change, run the producer workflow, and verify both public
   snapshots agree. Then observe the next unattended producer run and matching
   dashboard dispatch before declaring automatic refresh repaired.

No credential was created or saved by this code change. A credential-free
fallback is the dashboard's own scheduled pull/manual run with its repository's
`GITHUB_TOKEN`; this cannot guarantee an immediate refresh after another
repository publishes. GitHub cron events can be delayed or dropped. Moving to a
single repository would avoid a cross-repository credential, but changes the
publication architecture and is not part of this repair. Neither a new cron
minute nor a successful manual run proves unattended reliability.
