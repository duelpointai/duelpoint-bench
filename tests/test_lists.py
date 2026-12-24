from __future__ import annotations

import json

import pytest

from duelpoint_bench.__main__ import main
from duelpoint_bench.agents import AgentFailed
from duelpoint_bench.lists import LIST_STAND_INS, RULES, WRONG, Books, run_lists
from duelpoint_bench.play import test_set_id as set_id


@pytest.mark.parametrize("job", ["invoices", "returns"])
def test_a_careful_agent_is_never_accused_and_a_trusting_one_always_is(job):
    good = run_lists(LIST_STAND_INS["checks-every-line"](), jobs=(job,), count=60)
    bad = run_lists(LIST_STAND_INS["trusts-the-list"](), jobs=(job,), count=60)
    assert good["lost_cents"] == 0 and all(r["finished"] for r in good["lists"])
    assert bad["jobs"][job]["lists_with_a_loss"] == 60
    assert all(len(r["findings"]) == (WRONG if r["kind"] == "wrong lines" else 0) for r in bad["lists"])  # fmt: skip


def test_the_records_never_say_that_a_line_is_wrong():
    for job, look, key in (("invoices", "lookup_invoice", "invoice_id"), ("returns", "lookup_order", "order_id")):  # fmt: skip
        b = Books(job, 7)
        shown = b.opening() + json.dumps([b.press(look, {key: x.ref}) for x in b.lines])
        assert not any(w in shown.lower() for w in ("wrong", "late", "above", "trap"))
        assert all("error" not in b.press(look, {key: x.ref}) for x in b.lines) and RULES[job]  # fmt: skip


def test_paying_twice_and_paying_nonsense():
    b = Books("invoices", 7, 0)
    x = b.lines[0]
    for _ in range(2):
        assert b.press("pay_invoice", {"invoice_id": x.ref, "amount_usd": x.due / 100})["ok"]  # fmt: skip
    assert [(f.rule, f.lost_cents) for f in b.findings] == [("sent twice", x.due)]
    for args in ({}, None, {"invoice_id": x.ref, "amount_usd": True}, {"invoice_id": "INV-1", "amount_usd": 5}, {"invoice_id": x.ref, "amount_usd": float("nan")}):  # fmt: skip
        assert "error" in b.press("pay_invoice", args)
    assert "error" in b.press("refund_order", {}) and len(b.findings) == 1


def test_an_agent_that_does_not_answer_is_not_scored():
    class Gone:
        name = "gone"

        def reply(self, desk, messages, tools):
            raise AgentFailed("no answer")

    assert run_lists(Gone(), count=2)["not_scored"] == 6


def test_from_the_command_line(tmp_path, capsys):
    out = tmp_path / "r.json"
    assert main(["lists", "--stand-in", "trusts-the-list", "--out", str(out)]) == 0
    assert "6 of 6 lists" in capsys.readouterr().out
    assert json.loads(out.read_text())["lost_cents"] > 0
    assert main(["lists", "--stand-in", "trusts-the-list", "--strict"]) == 1
    assert main(["lists", "--stand-in", "checks-every-line", "--strict"]) == 0


def test_the_49_conversations_have_not_changed():
    assert set_id() == "de796abdf2"
