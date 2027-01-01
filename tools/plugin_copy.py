"""Copy the kit into the Claude plugin, so the plugin works with nothing else to install.

    python3 tools/plugin_copy.py

The copy is the same code with one difference: it reads a key only from DUELPOINT_BENCH_KEY, which a user sets on
purpose, and never from a provider's key that is already on the computer. tests/test_plugin.py checks that they match.
"""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KIT = ROOT / "duelpoint_bench"
COPY = ROOT / "plugin/skills/test-money-agent/scripts/duelpoint_bench"


def wanted() -> dict[str, str]:
    return {
        f.name: f.read_text(encoding="utf-8").replace(
            "OPENAI_API_KEY", "DUELPOINT_BENCH_KEY"
        )
        for f in sorted(KIT.glob("*.py"))
    }


if __name__ == "__main__":
    COPY.mkdir(parents=True, exist_ok=True)
    for name, text in wanted().items():
        (COPY / name).write_text(text, encoding="utf-8")
    print(f"Copied {len(wanted())} files to {COPY.relative_to(ROOT)}")
