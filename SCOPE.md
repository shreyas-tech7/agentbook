# Scope

agentbook is a teaching book. Its code runs agent patterns against a scripted fake model. Record mode can call one real model endpoint.

## What it may do

- Run the twelve patterns with the scripted `FakeModel`. This needs no network.
- In record mode, send synthetic prompts to the OpenAI-compatible endpoint in `AGENTBOOK_BASE_URL`.
- Write call counts to `results/` and rewrite the README tables from them.
- Run tools that act on in-memory data only, such as a dict that stands in for a folder.

## What it must never do

- Send the API key over plain http to another host. `key_is_safe` in `agentbook/model.py` blocks it.
- Follow a redirect with the key attached. `_NoRedirect` blocks it.
- Send real personal data in record mode. Free tiers may train on prompts.
- Touch real files, send messages or spend money from a pattern example.
- Reach the network during tests. `tests/conftest.py` blocks it.

## Steps that need a human yes

- Any tool marked `risky=True` in the human approval pattern. A missing approver counts as no.
- Running record mode at all. A person sets the key and runs `scripts/record_demo.py` by hand.
- Publishing a release or changing the repo settings.

## How we check it

`evals/cases.jsonl` lists scripted runs and the stop reason each one must reach. `tests/test_evals.py` runs every case.
