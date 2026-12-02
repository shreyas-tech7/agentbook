# AGENTS.md

Every agent (Claude Code, Cowork, Codex, Hermes) reads this file before it does anything.
Confirm with this first line in your reply: "Read AGENTS.md (version <date>)."

AGENT-RULES START (version 2026-11-30)
These are stand-in rules. The agents-kit installer replaces everything between the
START and END lines with the current shared rules. Do not edit this block by hand.

1. Do not ask questions. If something is not clear, write your assumption and continue.
2. Do not stop until you have a deliverable result.
3. Use free tools and free tiers only. Do not spend money.
4. Skip any step that needs a key, a sign-in or a payment. List it under "Manual steps".
5. Never commit secrets. Keys go in .env (git ignored). List every key in .env.example.
6. Ask before you delete files, rewrite history or change anything you cannot undo.
7. Write the least code that works. Test each step before the next step.
8. Record each real choice (stack, service, data model) in DECISIONS.md.
9. Keep README.md and PROJECT_CONTEXT.md true when setup or commands change.
10. End with a plain recap: what works, what is left, Manual steps.
AGENT-RULES END

## Project notes

Put rules that are only for this project below this line. The installer keeps them.

- Read PROJECT_CONTEXT.md next, then PROGRESS.md and DECISIONS.md.
- Run `./init.sh` before and after any change. It makes `.venv`, installs, runs the tests, the README check and the link check.
- Never type numbers into the README. Run `python scripts/run_examples.py` and then `python scripts/gen_readme.py`.
- Keep each pattern file at 200 lines or fewer.
- Import only the standard library, `agentbook` and (in tests) pytest.
- Tests run offline. `tests/conftest.py` blocks the network.

### Commands

- Install and test: `./init.sh`
- Test only: `.venv/bin/python -m pytest`
- Lint: `uvx ruff check . && uvx ruff check --select S agentbook scripts`
- Lesson quotes: `.venv/bin/python scripts/fill_quotes.py --check`
- Call counts: `.venv/bin/python scripts/run_examples.py --check`
- Run: `.venv/bin/python -m agentbook` and `.venv/bin/python -m agentbook tool_loop`
- Build: none. It is a pure Python package. `pip install -e .` is the build.

### Folder map

- `agentbook/`: the model interface, the call counter, the tool helpers.
- `agentbook/patterns/`: the twelve patterns, one file each.
- `docs/lessons/`: one lesson per pattern.
- `exercises/` and `solutions/`: three exercises per lesson and their answers.
- `tests/`: one test file per pattern, plus rule tests.
- `results/`: call counts written by scripts. Never edit by hand.
- `scripts/`: README generator, quote filler, link checker, record mode.
- `evals/cases.jsonl`: expected stop reason and call count for each scripted run.
