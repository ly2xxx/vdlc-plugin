# How vdlc-plugin works

**Gives Claude written skills to set up, run, follow and report VDLC picture books, cartoons, daily shows and code guides.** It is for people using Claude with studio or code repositories.

## The parts

| Part | What it does | For developers | Where |
| :-- | :-- | :-- | :-- |
| **Setup skill** (?) | Checks a repository is ready and adds what is missing. | Checks or adds caller workflows, labels, secrets guidance and Actions settings. | [`plugins/vdlc-github/skills/vdlc-github-setup/SKILL.md`](https://github.com/ly2xxx/vdlc-plugin/blob/8a3bb6526c04db2c3171e34cacf3bb6308317891/plugins/vdlc-github/skills/vdlc-github-setup/SKILL.md)<br>shown by [`plugins/vdlc-github/skills/vdlc-github-setup/SKILL.md:3`](https://github.com/ly2xxx/vdlc-plugin/blob/8a3bb6526c04db2c3171e34cacf3bb6308317891/plugins/vdlc-github/skills/vdlc-github-setup/SKILL.md#L3) |
| **Book skill** (?) | Guides Claude through making and checking a picture book. | Starts, follows and quality-checks a VDLC Picture Book run; writes book/qc.md. | [`plugins/vdlc-github/skills/vdlc-github-book/SKILL.md`](https://github.com/ly2xxx/vdlc-plugin/blob/8a3bb6526c04db2c3171e34cacf3bb6308317891/plugins/vdlc-github/skills/vdlc-github-book/SKILL.md)<br>shown by [`plugins/vdlc-github/skills/vdlc-github-book/SKILL.md:3`](https://github.com/ly2xxx/vdlc-plugin/blob/8a3bb6526c04db2c3171e34cacf3bb6308317891/plugins/vdlc-github/skills/vdlc-github-book/SKILL.md#L3) |
| **Cartoon skill** (?) | Turns a finished picture book into a short talking cartoon. | Starts a VDLC Cartoon run, shows added lines and films after /film. | [`plugins/vdlc-github/skills/vdlc-github-cartoon/SKILL.md`](https://github.com/ly2xxx/vdlc-plugin/blob/8a3bb6526c04db2c3171e34cacf3bb6308317891/plugins/vdlc-github/skills/vdlc-github-cartoon/SKILL.md)<br>shown by [`plugins/vdlc-github/skills/vdlc-github-cartoon/SKILL.md:8`](https://github.com/ly2xxx/vdlc-plugin/blob/8a3bb6526c04db2c3171e34cacf3bb6308317891/plugins/vdlc-github/skills/vdlc-github-cartoon/SKILL.md#L8) |
| **Show skill** (?) | Runs a daily cartoon stand-up set from one news story. | Starts a daily show episode or picked story; follows six stages. | [`plugins/vdlc-github/skills/vdlc-github-show/SKILL.md`](https://github.com/ly2xxx/vdlc-plugin/blob/8a3bb6526c04db2c3171e34cacf3bb6308317891/plugins/vdlc-github/skills/vdlc-github-show/SKILL.md)<br>shown by [`plugins/vdlc-github/skills/vdlc-github-show/SKILL.md:8`](https://github.com/ly2xxx/vdlc-plugin/blob/8a3bb6526c04db2c3171e34cacf3bb6308317891/plugins/vdlc-github/skills/vdlc-github-show/SKILL.md#L8) |
| **Explain skill** | Makes a page and two films explaining a repository's code. | Starts a code guide, checks map and lines, films on /film. | [`plugins/vdlc-github/skills/vdlc-github-explain/SKILL.md`](https://github.com/ly2xxx/vdlc-plugin/blob/8a3bb6526c04db2c3171e34cacf3bb6308317891/plugins/vdlc-github/skills/vdlc-github-explain/SKILL.md)<br>shown by [`plugins/vdlc-github/skills/vdlc-github-explain/SKILL.md:8`](https://github.com/ly2xxx/vdlc-plugin/blob/8a3bb6526c04db2c3171e34cacf3bb6308317891/plugins/vdlc-github/skills/vdlc-github-explain/SKILL.md#L8) |
| **Explain caller** | Starts a code guide in any repository. | Caller workflow for VDLC Explain; dispatches or issue/comment calls engine. | [`.github/workflows/vdlc-explain.yml`](https://github.com/ly2xxx/vdlc-plugin/blob/8a3bb6526c04db2c3171e34cacf3bb6308317891/.github/workflows/vdlc-explain.yml)<br>shown by [`.github/workflows/vdlc-explain.yml:1`](https://github.com/ly2xxx/vdlc-plugin/blob/8a3bb6526c04db2c3171e34cacf3bb6308317891/.github/workflows/vdlc-explain.yml#L1) |
| **VDLC engines** | Does the actual making for books, cartoons, shows and guides. | External reusable workflows in ly2xxx/.vdlc-films and .vdlc-shows. | outside this repository<br>shown by [`README.md:20`](https://github.com/ly2xxx/vdlc-plugin/blob/8a3bb6526c04db2c3171e34cacf3bb6308317891/README.md#L20) |
| **Cloud models** | Writes words and draws or checks pictures for the runs. | Ollama writes/checks text; Gemini draws paid pictures when a key is present. | outside this repository<br>shown by [`plugins/vdlc-github/skills/vdlc-github-book/SKILL.md:14`](https://github.com/ly2xxx/vdlc-plugin/blob/8a3bb6526c04db2c3171e34cacf3bb6308317891/plugins/vdlc-github/skills/vdlc-github-book/SKILL.md#L14) · [`README.md:55`](https://github.com/ly2xxx/vdlc-plugin/blob/8a3bb6526c04db2c3171e34cacf3bb6308317891/README.md#L55) |

## Who decides

- **Approve the book review gate?** (?) A person decides. Yes: run continues past the gate No: run stops at the gate ([`plugins/vdlc-github/skills/vdlc-github-book/SKILL.md:98`](https://github.com/ly2xxx/vdlc-plugin/blob/8a3bb6526c04db2c3171e34cacf3bb6308317891/plugins/vdlc-github/skills/vdlc-github-book/SKILL.md#L98))
- **Start filming the cartoon?** A person decides. Yes: voices recorded and film made No: added lines wait for changes ([`plugins/vdlc-github/skills/vdlc-github-cartoon/SKILL.md:155`](https://github.com/ly2xxx/vdlc-plugin/blob/8a3bb6526c04db2c3171e34cacf3bb6308317891/plugins/vdlc-github/skills/vdlc-github-cartoon/SKILL.md#L155))
- **Are the map and lines true?** A person decides. Yes: film the guide on /film No: correct map and lines first ([`plugins/vdlc-github/skills/vdlc-github-explain/SKILL.md:19`](https://github.com/ly2xxx/vdlc-plugin/blob/8a3bb6526c04db2c3171e34cacf3bb6308317891/plugins/vdlc-github/skills/vdlc-github-explain/SKILL.md#L19))

## Your first day

1. Run it: `/plugin marketplace add ly2xxx/vdlc-plugin /plugin install vdlc-github@vdlc` ([`README.md:44`](https://github.com/ly2xxx/vdlc-plugin/blob/8a3bb6526c04db2c3171e34cacf3bb6308317891/README.md#L44) · [`README.md:45`](https://github.com/ly2xxx/vdlc-plugin/blob/8a3bb6526c04db2c3171e34cacf3bb6308317891/README.md#L45))
2. Test it: `pip install -q pytest && python -m pytest -q` ([`.github/workflows/ci.yml:24`](https://github.com/ly2xxx/vdlc-plugin/blob/8a3bb6526c04db2c3171e34cacf3bb6308317891/.github/workflows/ci.yml#L24))
3. Read first: [`README.md`](https://github.com/ly2xxx/vdlc-plugin/blob/8a3bb6526c04db2c3171e34cacf3bb6308317891/README.md), [`plugins/vdlc-github/.claude-plugin/plugin.json`](https://github.com/ly2xxx/vdlc-plugin/blob/8a3bb6526c04db2c3171e34cacf3bb6308317891/plugins/vdlc-github/.claude-plugin/plugin.json), [`plugins/vdlc-github/skills/vdlc-github-setup/SKILL.md`](https://github.com/ly2xxx/vdlc-plugin/blob/8a3bb6526c04db2c3171e34cacf3bb6308317891/plugins/vdlc-github/skills/vdlc-github-setup/SKILL.md)
4. Where a change goes: Change a book-run instruction in plugins/vdlc-github/skills/vdlc-github-book/SKILL.md. ([`plugins/vdlc-github/skills/vdlc-github-book/SKILL.md:3`](https://github.com/ly2xxx/vdlc-plugin/blob/8a3bb6526c04db2c3171e34cacf3bb6308317891/plugins/vdlc-github/skills/vdlc-github-book/SKILL.md#L3))
5. A rule to keep: Changes to how episodes, books, cartoons or guides are made belong in an engine, not here. ([`README.md:26`](https://github.com/ly2xxx/vdlc-plugin/blob/8a3bb6526c04db2c3171e34cacf3bb6308317891/README.md#L26) · [`README.md:27`](https://github.com/ly2xxx/vdlc-plugin/blob/8a3bb6526c04db2c3171e34cacf3bb6308317891/README.md#L27))

## Words to know

| Word | Meaning |
| :-- | :-- |
| **VDLC** | The video-making system for picture books, cartoons, shows and guides. |
| **skill** | Instructions Claude follows for one kind of task. |
| **caller** | A short workflow that starts another repository's workflow. |
| **engine** | The outside code that does the actual making. |
| **review gate** | A stop where a person approves or rejects the work. |
| **pull request** | A place to review and merge proposed changes. |
| **sketch draft** | A free book run that uses sketches instead of paid pictures. |
| **QC** | Quality control: checking the book's pages and words. |

(?) marks what the quoted code only partly shows.

Made from commit [`8a3bb65`](https://github.com/ly2xxx/vdlc-plugin/commit/8a3bb6526c04db2c3171e34cacf3bb6308317891). Every statement has a quote from the code behind it, in `map.json`.
