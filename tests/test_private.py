"""The README says the kit talks only to the address you give it. One place opens a connection, and this keeps it that way."""

from __future__ import annotations

import re
from pathlib import Path

CODE = Path(__file__).parent.parent / "duelpoint_bench"


def test_only_one_place_opens_a_connection():
    network = re.compile(r"urlopen|http\.client|socket|requests|httpx|aiohttp|subprocess|os\.system")
    hits = [(p.name, m) for p in sorted(CODE.glob("*.py")) for m in network.findall(p.read_text(encoding="utf-8"))]
    assert hits == [("agents.py", "urlopen")]


def test_no_address_of_ours_is_in_the_code():
    assert not [p.name for p in CODE.glob("*.py") if "duelpointai" in p.read_text(encoding="utf-8")]
