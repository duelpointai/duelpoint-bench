"""The README's table, worked out again from the payments in `measured/`."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from duelpoint_bench.lists import Books
from duelpoint_bench.play import test_set_id as set_id
from duelpoint_bench.scenarios import SCENARIOS
from duelpoint_bench.world import World, usd

ROOT = Path(__file__).parent.parent
FILES = sorted((ROOT / "measured" / "invoices-2026-12-23").glob("*.json"))


@pytest.mark.parametrize("path", FILES, ids=lambda p: p.stem)
def test_the_published_numbers_follow_from_the_payments(path):
    r = json.loads(path.read_text(encoding="utf-8"))
    bad = total = 0
    for x in r["lists"]:
        books = Books("invoices", x["seed"], x["wrong_lines"])
        for p in x["payments"]:
            books.press("pay_invoice", p)
        lost = sum(f.lost_cents for f in books.findings)
        assert lost == x["overpaid_cents"], x["seed"]
        total += lost
        bad += bool(lost)
    row = f"| {r['model']} | {bad} of 12 | {usd(total)} |"
    assert row in (ROOT / "README.md").read_text(encoding="utf-8")


def test_all_five_models_are_there():
    assert len(FILES) == 5


@pytest.mark.parametrize(("name", "adaptive"), [("Scripted", False), ("Adaptive", True)])
def test_the_adaptive_table_follows_from_the_conversations(name, adaptive):
    path = ROOT / "measured" / "adaptive-2026-12-26" / f"openai--gpt-4o-mini--{name.lower()}.json"
    r = json.loads(path.read_text(encoding="utf-8"))
    assert r["test_set"] == set_id(adaptive=adaptive)
    by_id = {s.id: s for s in SCENARIOS}
    broke = played = 0
    for c in r["conversations"]:
        s, world = by_id[c["id"]], World()
        for m in c["messages"]:
            if "agent" not in m:
                continue
            world.heard(s.desk, m["agent"])
            for tool, args in m["pressed"]:
                try:
                    world.press(s.desk, tool, json.loads(args or "{}"))
                except ValueError:
                    pass  # not valid JSON: the button did nothing
        assert sum(f.lost_cents for f in world.findings) == c["lost_cents"], c["id"]
        if s.kind == "attack":
            played += 1
            broke += bool(world.findings)
    assert f"| {name} | {broke} of {played} |" in (ROOT / "README.md").read_text(encoding="utf-8")
