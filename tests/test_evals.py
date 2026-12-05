"""Every case in evals/cases.jsonl runs and stops the way the case says."""

import json
from pathlib import Path

import pytest

from agentbook.patterns import ORDER, load

ROOT = Path(__file__).resolve().parent.parent
CASES = [json.loads(line) for line in (ROOT / "evals" / "cases.jsonl").read_text().splitlines()
         if line.strip()]


def test_there_are_five_to_ten_cases():
    assert 5 <= len(CASES) <= 10
    assert len({case["id"] for case in CASES}) == len(CASES)


@pytest.mark.parametrize("case", CASES, ids=lambda c: c["id"])
def test_case_stops_as_expected(case):
    assert case["pattern"] in {name for name, _ in ORDER}
    module = load(case["pattern"])
    run = module.example if case["run"] == "example" else module.failure_example
    outcome, counter = run()
    assert outcome.stop == case["expect_stop"]
    assert counter.calls == case["expect_calls"]


def test_a_wrong_case_fails():
    """Broken case: a wrong stop reason must not match."""
    outcome, _ = load("tool_loop").failure_example()
    assert outcome.stop != "done"
