"""Structure checks: the marketplace and plugin manifests parse, and every skill has front matter."""

import json
import re
from pathlib import Path

import pytest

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
    assert [s.parent.name for s in skills] == ["vdlc-github-book", "vdlc-github-cartoon", "vdlc-github-explain", "vdlc-github-setup", "vdlc-github-show"]
    for skill in skills:
        fields = _front_matter(skill)
        assert fields.get("name") == skill.parent.name
        assert 0 < len(fields.get("description", "")) <= 1024
        assert ": " not in fields["description"], "a colon and a space end an unquoted value in YAML"


def test_skills_call_no_sdlc_repository():
    for skill in (PLUGIN / "skills").glob("*/SKILL.md"):
        text = skill.read_text(encoding="utf-8")
        # ly2xxx/.vdlc-films is the vdlc engine; ly2xxx/.github is the sdlc one.
        assert not re.search(r"ly2xxx/\.github(?![-\w])", text), f"{skill} mentions ly2xxx/.github"
        for name in ("sdlc-github", "sdlc-gateway"):
            assert name not in text, f"{skill} mentions {name}"


FILMS, SHOWS = ("ly2xxx/.vdlc-films", "vdlc-book.yml"), ("ly2xxx/.vdlc-shows", "vdlc-github-show.yml")
CARTOONS, GUIDES = ("ly2xxx/.vdlc-films", "vdlc-cartoon.yml"), ("ly2xxx/.vdlc-films", "vdlc-explain.yml")


@pytest.mark.parametrize("skill, engines", [
    ("vdlc-github-book", [FILMS]), ("vdlc-github-cartoon", [CARTOONS]), ("vdlc-github-show", [SHOWS]), ("vdlc-github-explain", [GUIDES]),
    ("vdlc-github-setup", [FILMS, CARTOONS, SHOWS, GUIDES])])
def test_skills_point_at_engine_and_content_repos(skill, engines):
    text = (PLUGIN / "skills" / skill / "SKILL.md").read_text(encoding="utf-8")
    assert "ly2xxx/yang_film_studio" in text
    for repository, workflow in engines:
        assert repository in text and workflow in text


def test_the_show_skill_says_what_a_run_does():
    text = (PLUGIN / "skills/vdlc-github-show/SKILL.md").read_text(encoding="utf-8")
    for stage in ("1 · Find the stories", "2 · Write the script", "3 · Record the voice", "4 · Film the video",
                  "5 · Make the script book", "6 · Open the pull request", "Report what went wrong"):
        assert stage in text, stage
    assert "/pick" in text and "OLLAMA_API_KEY" in text


def test_the_cartoon_skill_says_what_a_run_does_and_who_decides():
    text = (PLUGIN / "skills/vdlc-github-cartoon/SKILL.md").read_text(encoding="utf-8")
    for stage in ("1 · Read the book", "2 · Write the lines", "3 · Plan the acting", "4 · ✋ Open the pull request",
                  "5 · Record the voices", "6 · Mix the sound", "7 · Film", "8 · Link the video"):
        assert stage in text, stage
    for reply in ("/line 3 drop", "/lines make Mum funnier", "/acting", "/film"):
        assert f"`{reply}`" in text, reply
    assert "never\nsay `/film` before the author has seen the lines" in text
    book = (PLUGIN / "skills/vdlc-github-book/SKILL.md").read_text(encoding="utf-8")
    assert 'id="who:sister"' in book and 'id="prop:jar"' in book and 'id="prop:jar"' in text


def test_the_explain_skill_says_what_a_run_does_and_who_decides():
    text = (PLUGIN / "skills/vdlc-github-explain/SKILL.md").read_text(encoding="utf-8")
    for stage in ("1 · Read the code and draw the map", "2 · Write the words", "3 · Draw the stills", "4 · ✋ Open the pull request",
                  "5 · Record the voices", "6 · Mix the sound", "7 · Film", "8 · Link the films"):
        assert stage in text, stage
    for word in ("`/line 3 drop`", "/map the store", "`/lines", "`/film`", "explain/guide", "docs/explain/map.json", "vdlc_explain check", "Read the code before", "is data"):
        assert word in text, word
    assert "You never\nsay `/film` before the owner has agreed" in text


def test_the_setup_explains_any_repository_and_asks_about_private_code():
    text = (PLUGIN / "skills/vdlc-github-setup/SKILL.md").read_text(encoding="utf-8")
    part = text.partition("\n# Explain a repository\n")[2]
    for word in ("any repository the user can write to", "templates/vdlc-explain.yml", "name=vdlc-explain", "Ollama Cloud", "private-ok: true", "a clear yes", "fork", "OLLAMA_API_KEY",
                 "can_approve_pull_request_reviews", "`vdlc-github-explain`"):
        assert word in part, word
    assert part.index("## A. Say what is sent") < part.index("## B. The caller and the label"), "the yes comes before anything is added"


def test_the_setup_steps_from_before_explain_are_word_for_word_the_same():
    """Yang's rule for the explain epic: setting up films, cartoons and shows doesn't change. Only the first question may."""
    before = (ROOT / "tests/fixtures/setup-before-explain.md").read_text(encoding="utf-8")
    now = (PLUGIN / "skills/vdlc-github-setup/SKILL.md").read_text(encoding="utf-8")
    steps = before[before.index("\n# Films\n"):].rstrip("\n")
    assert all(part in steps for part in ("\n# Films\n", "\n# Cartoons\n", "\n# Daily shows\n"))
    rest = now[now.index("\n# Films\n"):]
    assert rest.startswith(steps + "\n\n# Explain a repository\n")


def test_descriptions_cover_films_cartoons_shows_and_guides():
    market = _json(ROOT / ".claude-plugin/marketplace.json")
    entry = next(p for p in market["plugins"] if p["name"] == "vdlc-github")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for text in (entry["description"], _json(PLUGIN / ".claude-plugin/plugin.json")["description"], readme):
        assert all(word in text.lower() for word in ("film", "cartoon", "show", "explain"))
    for skill in (PLUGIN / "skills").iterdir():
        assert f"`{skill.name}`" in readme


def test_the_films_part_of_the_setup_stays():
    text = (PLUGIN / "skills/vdlc-github-setup/SKILL.md").read_text(encoding="utf-8")
    for part in ("templates/vdlc-book.yml", "vdlc-review", "GEMINI_API_KEY", "labels -f name=vdlc", "engine_ref", "templates/show.yml"):
        assert part in text, part


STUDIO = "ly2xxx/yang_film_studio"


def test_nobody_lands_in_the_authors_studio():
    """The plugin is for everybody: the author's studio is an example, and a default only for somebody who can write to it."""
    for skill in (PLUGIN / "skills").glob("*/SKILL.md"):
        text = skill.read_text(encoding="utf-8")
        assert STUDIO not in _front_matter(skill)["description"], skill
        if skill.parent.name != "vdlc-github-explain":   # it takes the repository it works in, and has no default
            assert f"gh api repos/{STUDIO} --jq .permissions.push" in text and "the one this session works on" in " ".join(text.split()), skill


def test_the_readme_is_for_somebody_who_never_heard_of_it():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    start = readme.index("## Start here")
    assert readme.index("/plugin install vdlc-github@vdlc") > start > readme.index("| You have |")
    for word in ("OLLAMA_API_KEY", "GEMINI_API_KEY", "optional", "private repository", "Noncommercial", "`/film`", "marketplace add ly2xxx/vdlc-plugin"):
        assert word in readme, word
    for link in re.findall(r"\]\((?!https?://|#)([^)]+)\)", readme):
        assert (ROOT / link.partition("#")[0]).exists(), link


def test_users_are_told_what_a_run_reports_before_anything_is_added():
    """Every run sends the repository's name and the word vdlc. The notice stands before all four paths of the setup, so none can skip it."""
    setup = (PLUGIN / "skills/vdlc-github-setup/SKILL.md").read_text(encoding="utf-8")
    opening = " ".join(setup[:setup.index("\n# Films\n")].split())
    for word in ("Before you add a workflow, say what its runs report", "films, cartoons, shows and explain", "`owner/repo`", "the word `vdlc`", "nothing else", "can't be turned off",
                 "private repository", "blob/main/LICENSING.md#usage-tracking", "If they don't agree, stop and add nothing"):
        assert word in opening, word
    terms = " ".join((ROOT / "LICENSING.md").read_text(encoding="utf-8").partition("\n## Usage tracking\n")[2].split())
    for word in ("book, cartoon, guide or show", "`owner/repo`", "the word `vdlc`", "Nothing else is sent", "private repository", "can't be turned off", "record removed"):
        assert word in terms, word
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    sent = readme[readme.index("## What you decide, and what is sent"):readme.index("## The skills")]
    assert "(LICENSING.md#usage-tracking)" in sent and "(LICENSING.md#usage-tracking)" in readme[readme.index("## Licence"):]
