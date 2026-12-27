# Live tests

These run the modules against a real Cloudflare account. Every other test in the project uses a stand-in.

**They create, change and delete real objects.** Use an account and a zone you can afford to break, and a token scoped to only those.

## Run them

```bash
export CLOUDFLARE_API_TOKEN='...' CLOUDFLARE_ACCOUNT_ID='...' CLOUDFLARE_ZONE_ID='your-test-zone.com'
tests/live/run.py              # every case
tests/live/run.py dns.address  # one case
tests/live/run.py dns          # every case of one area
tests/live/round_trip.py       # read existing objects and check that applying them changes nothing
```

`CLOUDFLARE_ZONE_ID` is the zone's name here, because the cases build host names from it. The Stream case also needs `LIVE_TEST_VIDEO_URL`, the address of a short public video file.

## What a case does

There are four kinds.

| Kind | What it does |
| --- | --- |
| Object | Creates an object, runs again, changes it, runs again, deletes it and runs again. A preview in check mode comes before each write and must predict it |
| Setting (`setting: true`) | Changes a setting of the zone or account, checks it, then puts back the value it had. 19 cases do this, such as the minimum TLS version and Always Use HTTPS |
| Unchanged (`unchanged: true`) | Describes something that already exists and checks that the module finds nothing to change |
| Preview only (`check_only: true`) | Runs in check mode and writes nothing. Used where a change would affect people, such as Gateway settings |

Cleanup runs when a case fails and when you stop the run with Ctrl-C. If the process is killed outright, a setting can stay changed: compare the zone's settings with what you expect afterwards.

A case prints `SKIP` when the plan or the token doesn't allow the request.

## What keeps it safe

- The cases name what they create `ansible-test-` something, so anything left over is easy to find. Keep to that in new cases.
- The runner refuses to change an object that existed before the case started.
- Gateway rules are created disabled.
- `round_trip.py` only reads from Cloudflare. It runs the modules in check mode.

Setting cases do change the zone for a few seconds. Don't run them against a zone that serves real traffic.

Check the account's audit log after a run. Nothing outside the `ansible-test-` objects should have changed.
