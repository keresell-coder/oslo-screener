# Yahoo rate limits and publication retries

A temporary rate limit must not immediately discard the rest of a daily run.
Yahoo calls now share one queue, including optional currency metadata. The
default pause is one second between calls. A rate-limit response pauses that
queue for five minutes, then allows one recovery probe. A second response uses
a ten-minute cooldown. Each cooldown adds up to 30 seconds of random delay.
After a rate limit, ordinary pacing increases to at least two seconds.
These are local retry settings, not a promised Yahoo reset time. The pinned
[yfinance rate-limit exception](https://github.com/ranaroussi/yfinance/blob/0.2.66/yfinance/exceptions.py)
does not expose a `Retry-After` value.

There are only two recovery cooldowns for the entire run, including all stocks,
exact-session requests and currency lookups. Success does not replenish that
budget. Another rate-limit response stops further Yahoo calls until the next
scheduled run. No new IPs, credentials, proxies or data sources are used.
`yfinance` can make several HTTP requests inside one library call; the queue
serializes those calls but does not claim to measure every underlying request.

`fetch_diagnostics.json` records whether a limit occurred, whether the budget
was exhausted, each cooldown, and the number of library calls and metadata
calls. A recovered limit is distinguishable from a terminal one. Missing
currency remains unknown; it is never assumed to be NOK.

All recovered observations still pass the existing price, complete-history,
session, dividend/split, indicator and snapshot checks. The `per_stock` policy
remains unchanged: valid stocks can appear in a partial report, every excluded
stock has a reason, and zero eligible stocks remains blocked. Raw histories are
not cached in the public repository or uploaded as a new artifact.

## Preserve a valid report for the same session

The daily workflow captures the committed publication before downloading. If
Yahoo rate limiting alone removes eligible rows, it can retain the earlier
report only when the complete bundle still validates, has not expired, and has
the same session, universe, source, coverage policy and producer inputs. Shared
eligible rows must have unchanged observations, and there must be no newly
eligible rows. A newly detected history or dividend error, a price correction,
changed inputs or an expired report prevents retention. No old signals are
copied into the new attempted bundle and validity is never extended.

On retention, the workflow skips the data commit, Pages upload, deployment and
dashboard refresh. The attempted report, diagnostics and publication decision
remain available for review. A zero-eligible attempt still fails the separate
source-health job even when a valid earlier report is retained. Otherwise the
existing safe blocked-publication behavior remains available. If main advances
during a download, a non-forced push fails; the workflow does not rebase a report
over a newer publication or changed code.

Daily downloads run at the existing 19:37 and 23:37 UTC weekday times, with a
03:37 UTC retry Tuesday through Saturday. Code pushes run software tests rather
than another full daily download; manual dispatch remains available. PR live
acceptance still creates review artifacts only and cannot publish main or Pages.

These changes improve recovery and preserve already validated data. They cannot
guarantee a new daily report while Yahoo continues denying access. Persistent
limits remain visible failures, and a cached previous-session report is never
relabeled as current. Live recovery and the independent source-acceptance checks
in [free-data-validation.md](free-data-validation.md) remain necessary before merge.
