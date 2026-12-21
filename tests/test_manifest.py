"""Structure checks: the marketplace and plugin manifests parse, and every skill has front matter."""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins/vdlc-github"


def _json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _front_matter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    assert match, f"{path} has no front matter"
    fields = {}
    for line in match.group(1).splitlines():
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip()
    return fields


def test_marketplace_lists_the_plugin():
    market = _json(ROOT / ".claude-plugin/marketplace.json")
    assert market["name"] == "vdlc"
    entry = next(p for p in market["plugins"] if p["name"] == "vdlc-github")
    assert (ROOT / entry["source"]).resolve() == PLUGIN.resolve()


def test_plugin_manifest():
    plugin = _json(PLUGIN / ".claude-plugin/plugin.json")
    assert plugin["name"] == "vdlc-github"
    assert re.fullmatch(r"\d+\.\d+\.\d+", plugin["version"])
    assert plugin["description"]


def test_every_skill_has_name_and_description():
    skills = sorted((PLUGIN / "skills").glob("*/SKILL.md"))
    assert [s.parent.name for s in skills] == ["vdlc-github-book", "vdlc-github-setup"]
    for skill in skills:
        fields = _front_matter(skill)
        assert fields.get("name") == skill.parent.name
        assert 0 < len(fields.get("description", "")) <= 1024


def test_skills_call_no_sdlc_repository():
    for skill in (PLUGIN / "skills").glob("*/SKILL.md"):
        text = skill.read_text(encoding="utf-8")
        # ly2xxx/.github-film is the vdlc engine; ly2xxx/.github is the sdlc one.
        assert not re.search(r"ly2xxx/\.github(?![-\w])", text), f"{skill} mentions ly2xxx/.github"
        for name in ("sdlc-github", "sdlc-gateway"):
            assert name not in text, f"{skill} mentions {name}"


def test_skills_point_at_engine_and_content_repos():
    for skill in (PLUGIN / "skills").glob("*/SKILL.md"):
        text = skill.read_text(encoding="utf-8")
        assert "ly2xxx/.github-film" in text
        assert "ly2xxx/yang_film_studio" in text
        assert "vdlc-book.yml" in text
