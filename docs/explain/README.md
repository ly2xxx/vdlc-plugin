# How vdlc-plugin works

**You ask Claude in plain words, and get a book, a cartoon, a comedy show, or a film about your code.** It is for anybody with a story, a project or a wish.

## The way through

A wish goes in: Setup → Code guide → Your project.

```mermaid
flowchart LR
  in(["a wish"]) --> p1
  p1["Setup"]
  p2["Code guide"]
  p3["Picture book"]
  p4["Cartoon"]
  p5["Daily show"]
  p6[/"Your project"/]
  p7[/"Film engine"/]
  p8[/"Show engine"/]
  d1{"Is every word true?"}
  p2 -.- d1
  d2{"Do you want to keep it?"}
  p6 -.- d2
  p1 ==>|"a project that is ready"| p2
  p2 ==>|"start the run"| p6
  p3 -->|"a finished book"| p4
  p6 -->|"please make this"| p7
  p5 -->|"today's episode, please"| p8
  classDef outside stroke-dasharray: 5 4
  class p6,p7,p8 outside
```

## The parts

| Part | What it does | For developers | Where |
| :-- | :-- | :-- | :-- |
| **Setup** | It makes your project ready, and lists what only you can do. | Adds the missing workflow and label, checks what it can, and links the secret and the settings. | [`plugins/vdlc-github/skills/vdlc-github-setup`](https://github.com/ly2xxx/vdlc-plugin/blob/67832a054714efef2b777309ce3012fb2f672d81/plugins/vdlc-github/skills/vdlc-github-setup)<br>shown by [`plugins/vdlc-github/skills/vdlc-github-setup/SKILL.md:24`](https://github.com/ly2xxx/vdlc-plugin/blob/67832a054714efef2b777309ce3012fb2f672d81/plugins/vdlc-github/skills/vdlc-github-setup/SKILL.md#L24) |
| **Code guide** | It explains a project in one page and two short films. | Starts the run, checks the map and every line against the code, corrects them, then films. | [`plugins/vdlc-github/skills/vdlc-github-explain`](https://github.com/ly2xxx/vdlc-plugin/blob/67832a054714efef2b777309ce3012fb2f672d81/plugins/vdlc-github/skills/vdlc-github-explain)<br>shown by [`plugins/vdlc-github/skills/vdlc-github-explain/SKILL.md:12`](https://github.com/ly2xxx/vdlc-plugin/blob/67832a054714efef2b777309ce3012fb2f672d81/plugins/vdlc-github/skills/vdlc-github-explain/SKILL.md#L12) |
| **Picture book** | It turns your sketches into an illustrated book. | Follows the book run, checks every page while the run waits, and draws characters and panels. | [`plugins/vdlc-github/skills/vdlc-github-book`](https://github.com/ly2xxx/vdlc-plugin/blob/67832a054714efef2b777309ce3012fb2f672d81/plugins/vdlc-github/skills/vdlc-github-book)<br>shown by [`plugins/vdlc-github/skills/vdlc-github-book/SKILL.md:14`](https://github.com/ly2xxx/vdlc-plugin/blob/67832a054714efef2b777309ce3012fb2f672d81/plugins/vdlc-github/skills/vdlc-github-book/SKILL.md#L14) |
| **Cartoon** | It makes a finished book move and talk. | Shows the author the added lines, plans who looks where, and films on the author's word. | [`plugins/vdlc-github/skills/vdlc-github-cartoon`](https://github.com/ly2xxx/vdlc-plugin/blob/67832a054714efef2b777309ce3012fb2f672d81/plugins/vdlc-github/skills/vdlc-github-cartoon)<br>shown by [`plugins/vdlc-github/skills/vdlc-github-cartoon/SKILL.md:9`](https://github.com/ly2xxx/vdlc-plugin/blob/67832a054714efef2b777309ce3012fb2f672d81/plugins/vdlc-github/skills/vdlc-github-cartoon/SKILL.md#L9) |
| **Daily show** | It makes a comedy show about the news, every day. | Starts or follows an episode, takes a picked story, and reports the videos and script books. | [`plugins/vdlc-github/skills/vdlc-github-show`](https://github.com/ly2xxx/vdlc-plugin/blob/67832a054714efef2b777309ce3012fb2f672d81/plugins/vdlc-github/skills/vdlc-github-show)<br>shown by [`plugins/vdlc-github/skills/vdlc-github-show/SKILL.md:13`](https://github.com/ly2xxx/vdlc-plugin/blob/67832a054714efef2b777309ce3012fb2f672d81/plugins/vdlc-github/skills/vdlc-github-show/SKILL.md#L13) |
| **Your project** | The work runs there, and the result waits there for you. | Holds a short caller workflow, the content and the secrets; the run and the pull request are there. | outside this repository<br>shown by [`plugins/vdlc-github/skills/vdlc-github-explain/SKILL.md:15`](https://github.com/ly2xxx/vdlc-plugin/blob/67832a054714efef2b777309ce3012fb2f672d81/plugins/vdlc-github/skills/vdlc-github-explain/SKILL.md#L15) |
| **Film engine** | Another project that does the work for books, cartoons and guides. | ly2xxx/.vdlc-films: the Python packages and the reusable workflows behind three skills. | outside this repository<br>shown by [`plugins/vdlc-github/skills/vdlc-github-setup/SKILL.md:28`](https://github.com/ly2xxx/vdlc-plugin/blob/67832a054714efef2b777309ce3012fb2f672d81/plugins/vdlc-github/skills/vdlc-github-setup/SKILL.md#L28) |
| **Show engine** | Another project that makes the daily shows. | ly2xxx/.vdlc-shows, called by each show at one fixed commit. | outside this repository<br>shown by [`plugins/vdlc-github/skills/vdlc-github-show/SKILL.md:10`](https://github.com/ly2xxx/vdlc-plugin/blob/67832a054714efef2b777309ce3012fb2f672d81/plugins/vdlc-github/skills/vdlc-github-show/SKILL.md#L10) |

## Who decides

- **Is every word true?** A person decides. Yes: The films are made. No: The words are changed first. ([`plugins/vdlc-github/skills/vdlc-github-explain/SKILL.md:19`](https://github.com/ly2xxx/vdlc-plugin/blob/67832a054714efef2b777309ce3012fb2f672d81/plugins/vdlc-github/skills/vdlc-github-explain/SKILL.md#L19))
- **Do you want to keep it?** A person decides. Yes: You merge it. No: Nothing changes. ([`plugins/vdlc-github/skills/vdlc-github-explain/SKILL.md:20`](https://github.com/ly2xxx/vdlc-plugin/blob/67832a054714efef2b777309ce3012fb2f672d81/plugins/vdlc-github/skills/vdlc-github-explain/SKILL.md#L20))

## Your first day

1. Run it: `/plugin marketplace add ly2xxx/vdlc-plugin` ([`README.md:27`](https://github.com/ly2xxx/vdlc-plugin/blob/67832a054714efef2b777309ce3012fb2f672d81/README.md#L27))
2. Test it: `python -m pytest -q` ([`.github/workflows/ci.yml:24`](https://github.com/ly2xxx/vdlc-plugin/blob/67832a054714efef2b777309ce3012fb2f672d81/.github/workflows/ci.yml#L24))
3. Read first: [`README.md`](https://github.com/ly2xxx/vdlc-plugin/blob/67832a054714efef2b777309ce3012fb2f672d81/README.md), [`plugins/vdlc-github/skills/vdlc-github-explain/SKILL.md`](https://github.com/ly2xxx/vdlc-plugin/blob/67832a054714efef2b777309ce3012fb2f672d81/plugins/vdlc-github/skills/vdlc-github-explain/SKILL.md), [`tests/test_manifest.py`](https://github.com/ly2xxx/vdlc-plugin/blob/67832a054714efef2b777309ce3012fb2f672d81/tests/test_manifest.py)
4. Where a change goes: Each skill is one file: skills/name/SKILL.md. ([`tests/test_manifest.py:43`](https://github.com/ly2xxx/vdlc-plugin/blob/67832a054714efef2b777309ce3012fb2f672d81/tests/test_manifest.py#L43))
5. A rule to keep: How a film is made is changed in the engine, never here. ([`plugins/vdlc-github/skills/vdlc-github-setup/SKILL.md:31`](https://github.com/ly2xxx/vdlc-plugin/blob/67832a054714efef2b777309ce3012fb2f672d81/plugins/vdlc-github/skills/vdlc-github-setup/SKILL.md#L31))

## Words to know

| Word | Meaning |
| :-- | :-- |
| **skill** | written instructions that Claude follows for one kind of job |
| **engine** | another project whose code does the work |
| **pull request** | a page where a person looks at new work before it is kept |

Made from commit [`67832a0`](https://github.com/ly2xxx/vdlc-plugin/commit/67832a054714efef2b777309ce3012fb2f672d81). Every statement has a quote from the code behind it, in `map.json`.
