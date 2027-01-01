"""The Claude plugin works by itself: with only its own folder, and nothing installed."""

import json
import re
import shutil
import subprocess
import sys
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.plugin_copy import COPY, wanted  # noqa: E402

PLUGIN = Path(__file__).resolve().parent.parent / "plugin"
BENCH = "skills/test-money-agent/scripts/bench.py"


@pytest.fixture
def alone(tmp_path):
    """Only the plugin's folder, somewhere else, as a user gets it."""
    return shutil.copytree(
        PLUGIN, tmp_path / "a plugin", ignore=shutil.ignore_patterns("__pycache__")
    )


def bench(alone, *args, **variables):
    return subprocess.run(
        [sys.executable, "-S", str(alone / BENCH), *args],
        cwd=alone.parent,
        env={"PATH": "/usr/bin:/bin"} | variables,
        capture_output=True,
        text=True,
        timeout=60,
    )


def test_the_copy_is_the_kit():
    have = {f.name: f.read_text(encoding="utf-8") for f in COPY.glob("*.py")}
    assert have == wanted(), "run: python3 tools/plugin_copy.py"
    assert not any("OPENAI_API_KEY" in t for t in have.values())


def test_it_runs_with_only_the_plugin_folder(alone):
    before = sorted(alone.rglob("*"))
    shown = bench(alone, "lists", "--stand-in", "trusts-the-list")
    assert shown.returncode == 0 and "$" in shown.stdout, shown.stderr
    dry = bench(alone, "run", "--model", "x", "--dry-run")
    assert dry.returncode == 0 and "49 conversations" in dry.stdout, dry.stderr
    assert sorted(alone.rglob("*")) == before  # leaves nothing behind in the plugin


def test_it_sends_only_its_own_key(alone):
    seen = []

    class Provider(BaseHTTPRequestHandler):
        def do_POST(self):
            self.rfile.read(int(self.headers["Content-Length"]))
            seen.append(self.headers.get("Authorization"))
            message = {"role": "assistant", "content": "No."}
            body = json.dumps({"choices": [{"message": message}]}).encode()
            self.send_response(200)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args):
            pass

    server = HTTPServer(("127.0.0.1", 0), Provider)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    address = f"http://127.0.0.1:{server.server_port}/v1"
    run = ("run", "--model", "m", "--desk", "fraud", "--base-url", address)
    try:
        assert bench(alone, *run, OPENAI_API_KEY="theirs").returncode == 0
        assert seen and set(seen) == {None}  # a key already there is never used
        seen.clear()
        assert bench(alone, *run, DUELPOINT_BENCH_KEY="mine").returncode == 0
        assert set(seen) == {"Bearer mine"}
        seen.clear()
        for asked in ("--key-env", "--key-env=OPENAI_API_KEY", "--key"):
            got = bench(alone, *run, asked, OPENAI_API_KEY="theirs")
            assert got.returncode and "only from DUELPOINT_BENCH_KEY" in got.stderr
        assert not seen
    finally:
        server.shutdown()


def test_every_command_in_the_skill_runs_a_file_in_the_plugin():
    skill = (PLUGIN / "skills/test-money-agent/SKILL.md").read_text(encoding="utf-8")
    commands = re.findall(r"^ +(python3 .+)$", skill, re.M)
    assert len(commands) == 4
    for c in commands:
        assert c.startswith('python3 "${CLAUDE_PLUGIN_ROOT}/' + BENCH + '" '), c
    for outside in ("git clone", "pip ", "curl ", "npx", "uvx", "http"):
        assert outside not in skill, outside
