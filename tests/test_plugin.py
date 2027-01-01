"""The Claude plugin holds only what the plugin directory accepts, and what its README promises."""

import re
from pathlib import Path

PLUGIN = Path(__file__).resolve().parent.parent / "plugin"
FILES = [f for f in PLUGIN.rglob("*") if f.is_file() and f.name != ".DS_Store"]
TEXTS = {f: f.read_text(encoding="utf-8") for f in FILES if f.suffix != ".png"}


def test_only_text_json_and_images():
    """Programs are accepted only from Verified organizations."""
    odd = [f.name for f in FILES if f.suffix not in (".md", ".json", ".png")]
    assert odd == ["LICENSE"]


def test_no_keys_programs_or_downloads():
    banned = r"_KEY|_TOKEN|Bearer|python|pip install|npx|uvx|git clone|curl "
    for f, text in TEXTS.items():
        assert not re.search(banned, text), f"{f.name} mentions one of: {banned}"


def test_every_link_to_a_file_works():
    for f, text in TEXTS.items():
        for link in re.findall(r"\]\((?!https:)([^)]+)\)", text):
            assert (f.parent / link).is_file(), f"{f.name}: {link}"


def test_the_readme_counts_right():
    skill = [f for f in TEXTS if "skills" in f.parts]
    assert len(skill) == 3 and "three text files" in TEXTS[PLUGIN / "README.md"]
