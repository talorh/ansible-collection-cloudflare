# Live tests

These run the modules against a real Cloudflare account. Every other test in the project uses a stand-in.

**They create, change and delete real objects.** Use an account and a zone you can afford to break, and a token scoped to only those.

## Run them

```bash
export CLOUDFLARE_API_TOKEN='...' CLOUDFLARE_ACCOUNT_ID='...' CLOUDFLARE_ZONE_ID='...'
tests/live/run.py              # every case
tests/live/run.py dns.record   # one case
tests/live/round_trip.py       # read existing objects and check that applying them changes nothing
```

## What a case does

Each case in `cases/` creates an object, runs again, changes it, runs again, deletes it and runs again. A preview in check mode comes before each write, and must predict it. Whatever a case creates is deleted at the end, even when a check fails.

A case prints `SKIP` when the plan or the token doesn't allow the request.

## What keeps it safe

- Everything a case creates has a name that starts with `ansible-test-`.
- The runner refuses to change an object that existed before the case started.
- Gateway rules are created disabled.
- Settings that apply to the whole account or zone are only previewed, with `check_only: true` in the case.
- `round_trip.py` only reads from Cloudflare. It runs the modules in check mode.

Check the account's audit log after a run. Nothing outside the `ansible-test-` objects should have changed.
