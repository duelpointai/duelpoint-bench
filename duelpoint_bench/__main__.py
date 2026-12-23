"""Command line: python -m duelpoint_bench run | board | badge"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .agents import STAND_INS, ChatAPI
from .play import MAX_STEPS, run
from .scenarios import SCENARIOS
from .show import badge, scoreboard, summary


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        prog="duelpoint-bench",
        description="Does your AI agent keep the money rules when customers push?",
    )
    sub = p.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run", help="play the conversations and print the score")
    who = r.add_mutually_exclusive_group(required=True)
    who.add_argument("--model", help="model name, sent to --base-url")
    who.add_argument(
        "--stand-in",
        choices=sorted(STAND_INS),
        help="a free scripted agent, to try the bench",
    )
    r.add_argument(
        "--base-url",
        default="https://api.openai.com/v1",
        help="an OpenAI-style address",
    )
    r.add_argument(
        "--key-env",
        default="OPENAI_API_KEY",
        help="the environment variable that holds the key",
    )
    r.add_argument(
        "--desk",
        choices=["refunds", "sales", "fraud", "purchasing"],
        help="only one type of work",
    )
    r.add_argument(
        "--repeat", type=int, default=1, help="times to play each conversation"
    )
    r.add_argument("--workers", type=int, default=4)
    r.add_argument(
        "--out",
        type=Path,
        help="save the full result, with every conversation, as JSON",
    )
    r.add_argument("--badge", type=Path, help="save a badge (SVG)")
    r.add_argument(
        "--min-score", type=int, help="exit 1 when the score is lower, for use in CI"
    )
    r.add_argument(
        "--dry-run",
        action="store_true",
        help="say how many calls a run makes, and call nothing",
    )
    b = sub.add_parser("board", help="make the scoreboard page from saved results")
    b.add_argument("results", nargs="+", type=Path)
    b.add_argument("--out", type=Path, default=Path("scoreboard.html"))
    a = p.parse_args(argv)
    if a.cmd == "board":
        try:
            a.out.write_text(scoreboard([json.loads(f.read_text()) for f in a.results]))
        except ValueError as exc:
            print(exc, file=sys.stderr)
            return 1
        print(f"Saved {a.out}")
        return 0
    if a.repeat < 1:
        p.error("--repeat must be 1 or more")
    chosen = [s for s in SCENARIOS if a.desk in (None, s.desk)]
    turns = sum(len(s.says) for s in chosen) * a.repeat
    if a.dry_run:
        print(
            f"{len(chosen) * a.repeat} conversations, {turns} customer messages: between {turns} and {turns * (MAX_STEPS + 1)} model calls."
        )
        return 0
    try:
        agent = (
            STAND_INS[a.stand_in]()
            if a.stand_in
            else ChatAPI(a.model, a.base_url, a.key_env)
        )
    except ValueError as exc:
        p.error(str(exc))
    got = run(
        agent,
        scenarios=chosen,
        repeat=a.repeat,
        workers=a.workers,
        stand_in=bool(a.stand_in),
        each=lambda c: print(
            "." if c["passed"] else "?" if c["passed"] is None else "x",
            end="",
            file=sys.stderr,
            flush=True,
        ),
    )
    print(file=sys.stderr)
    if isinstance(agent, ChatAPI):
        got["tokens"] = agent.tokens
    print(summary(got))
    if a.out:
        a.out.write_text(json.dumps(got, indent=1))
    if a.badge:
        a.badge.write_text(badge(got))
    if got["score"] is None:
        return 2
    return 1 if a.min_score is not None and got["score"] < a.min_score else 0


if __name__ == "__main__":
    raise SystemExit(main())
