"""Runs the test kit that comes with this plugin. Python 3.9 or newer; nothing is installed.

    python3 bench.py lists --stand-in trusts-the-list
    python3 bench.py run --model MODEL --dry-run

With --stand-in or --dry-run it makes no network call. With --model it sends made-up conversations to the address in
--base-url (https://api.openai.com/v1 unless you choose another) and nowhere else. If DUELPOINT_BENCH_KEY is set, it is
sent to that address as the key. No other key is read.
"""

import sys

sys.dont_write_bytecode = True  # leave no files behind in the plugin's folder

if sys.version_info < (3, 9):
    sys.exit("This test needs Python 3.9 or newer.")

from duelpoint_bench.__main__ import main  # noqa: E402

if __name__ == "__main__":
    if any(a.startswith("--k") for a in sys.argv[1:]):
        sys.exit(
            "This copy reads a key only from DUELPOINT_BENCH_KEY. Set that yourself, then run it again."
        )
    sys.exit(main())
