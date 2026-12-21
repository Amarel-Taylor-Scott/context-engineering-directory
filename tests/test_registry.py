"""Registry integrity + CLI smoke tests (pure stdlib, no network)."""

from __future__ import annotations

import json

import data
import report
import main as cli


def test_registry_nonempty():
    # Focused, fast-moving space - curated for accuracy, not padded.
    assert len(data.TOOLS) >= 10


def test_unique_names():
    names = [t.name for t in data.TOOLS]
    assert len(names) == len(set(names)), "duplicate names"


def test_every_entry_has_link_and_fields():
    for t in data.TOOLS:
        assert t.url.startswith("http"), f"{t.name} has no url"
        assert isinstance(t.category, data.Category)
        assert t.org.strip() and t.license.strip() and t.note.strip()


def test_oss_has_real_license():
    for t in data.TOOLS:
        if t.open_source:
            assert t.license != "Proprietary", f"{t.name} marked OSS but Proprietary license"


def test_report_generates_markdown():
    md = report.generate()
    assert md.startswith("<!-- AUTO-GENERATED")
    assert "# 🧵 LLM Context Engineering Directory" in md
    for label in {t.category.label for t in data.TOOLS}:
        assert f"### {label}" in md


def test_export_json_roundtrips():
    rows = [cli._to_dict(t) for t in data.TOOLS]
    back = json.loads(json.dumps(rows))
    assert len(back) == len(data.TOOLS)
    assert all("name" in r and "category" in r for r in back)


def test_cli_parser_builds():
    parser = cli.build_parser()
    ns = parser.parse_args(["list", "--category", "repo_to_context"])
    assert ns.func is cli.cmd_list and ns.category == "repo_to_context"
    ns = parser.parse_args(["list", "--open-source"])
    assert ns.open_source
    ns = parser.parse_args(["search", "tiktoken"])
    assert ns.func is cli.cmd_search


def test_checked_in_readme_and_ecosystem_hygiene():
    from pathlib import Path
    import re

    root = Path(report.__file__).resolve().parent
    readme_text = (root / "README.md").read_text(encoding="utf-8")
    assert readme_text == report.generate() + "\n"

    names = {t.name for t in data.TOOLS}
    assert "org-brain-generator" in names
    assert "Teleion Labs Analog Org Brain & Policy Contradiction Shield" in names

    for url in (
        "https://github.com/Amarel-Taylor-Scott/org-brain-generator",
        "https://amarel-taylor-scott.github.io/playgrounds/",
        "https://teleionlabs.com/grader",
        "https://teleionlabs.com/pricing",
    ):
        assert url in readme_text

    skill_text = (root / "SKILL.md").read_text(encoding="utf-8")
    llms_text = (root / "llms.txt").read_text(encoding="utf-8")
    assert skill_text.startswith("---\nname: context-engineering-directory\n")
    assert "[README.md](README.md)" in llms_text

    banned_re = re.compile(
        bytes.fromhex(
            "5c6272756c65626f6f5b6b745d5b612d7a5f5d2a7c5c6272756c655b2d5f205d7061636b733f5c62"
            "7c5c62617070726f7665645c732b283f3a6974656d733f7c72756c65733f7c7265636f7264733f7c"
            "636f6e74726f6c733f7c706f6c6963283f3a797c696573297c736f75726365733f7c616e73776572"
            "733f7c66656564295c627c5c626163746976655c732b76657269666965645c732b72756c65733f5c62"
        ).decode("utf-8"),
        re.IGNORECASE,
    )
    for doc_name, content in (("README.md", readme_text), ("SKILL.md", skill_text), ("llms.txt", llms_text)):
        assert "\u2014" not in content, f"em-dash found in {doc_name}"
        assert not banned_re.search(content), f"banned phrase found in {doc_name}"

