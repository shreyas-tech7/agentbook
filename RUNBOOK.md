# Runbook

agentbook is a Python package and a book. It has no server and no deploy target.

## Start

1. Install Python 3.11 or newer.
2. Run `./init.sh`. It makes `.venv`, installs the package and runs every check.
3. Run `.venv/bin/python -m agentbook` to list the patterns.

## Stop

Nothing keeps running. Each command exits when it is done.

## Deploy

There is no deploy. A release is a git tag and a GitHub release, made by the owner by hand.

## Roll back

1. Find the last good commit on `main` with `git log`.
2. Open a pull request that reverts the bad merge commit.
3. Wait for CI to pass, then merge.

## Check health

- `./init.sh` ends with `init.sh: all checks passed`.
- The CI badge in the README is green.
- `.venv/bin/python scripts/run_examples.py --check` says the call counts are current.

## Rotate a key (owner does this)

Only record mode uses a key, `AGENTBOOK_API_KEY`. It lives in your shell, never in the repo.

1. Make a new key on the provider's site.
2. Delete the old key there.
3. Set the new value in your shell with `export AGENTBOOK_API_KEY=...`.

## Common errors

- `ScriptExhausted`: a FakeModel script ran out of replies. The pattern made more calls than the test expected.
- README check fails: the results changed. Run `scripts/run_examples.py`, then `scripts/gen_readme.py`.
- Quote check fails: a lesson quotes old lines. Run `scripts/fill_quotes.py` and read the diff.
- Record mode says the key is unsafe: the base URL is plain http to another host. Use https.
