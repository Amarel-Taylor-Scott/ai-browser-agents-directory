"""Registry integrity + CLI smoke tests (pure stdlib, no network)."""

from __future__ import annotations

import json

import data
import main as cli
import report


def test_registry_nonempty():
    # Smaller, fast-moving space — curated for accuracy, not padded.
    assert len(data.TOOLS) >= 12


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


def test_source_available_is_not_proprietary():
    agent_qa = next(t for t in data.TOOLS if t.name == "Agent QA")
    assert not agent_qa.open_source
    assert agent_qa.license == "FSL-1.1-ALv2"
    assert report._source(agent_qa) == "🔃 Source-available"


def test_report_generates_markdown():
    md = report.generate()
    assert md.startswith("<!-- AUTO-GENERATED")
    assert "# 🌐 AI Browser Agents Directory" in md
    for label in {t.category.label for t in data.TOOLS}:
        assert f"### {label}" in md


def test_export_json_roundtrips():
    rows = [cli._to_dict(t) for t in data.TOOLS]
    back = json.loads(json.dumps(rows))
    assert len(back) == len(data.TOOLS)
    assert all("name" in r and "category" in r for r in back)


def test_cli_parser_builds():
    parser = cli.build_parser()
    ns = parser.parse_args(["list", "--open-source"])
    assert ns.func is cli.cmd_list and ns.open_source
    ns = parser.parse_args(["list", "--category", "consumer_agent"])
    assert ns.category == "consumer_agent"
    ns = parser.parse_args(["search", "browser-use"])
    assert ns.func is cli.cmd_search
