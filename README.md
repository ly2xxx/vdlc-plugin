# vdlc-plugin

The `vdlc-github` Claude plugin, for a studio repository such as `ly2xxx/yang_film_studio`. It covers three things:

- **Films**, with the **VDLC Picture Book** pipeline: a hand-drawn storyboard becomes a script,
  consistent scene pictures and a readable, quality-checked book PDF, through a stepped GitHub
  Actions workflow with ✋ review gates.
- **Cartoons**: the finished book becomes a film of about two minutes, with a narrator, characters who talk
  and move, sounds and captions. You read the few added lines before anything is recorded.
- **Daily shows**: every day one news story becomes a two to three minute cartoon stand-up set, with a
  script book and a video, in a pull request for you to review.

## What runs where

| | Films | Cartoons | Daily shows |
| :-- | :-- | :-- | :-- |
| **Engine**: the code that GitHub Actions runs | [`ly2xxx/.vdlc-films`](https://github.com/ly2xxx/.vdlc-films) | the same, with the voices of `.vdlc-shows` | [`ly2xxx/.vdlc-shows`](https://github.com/ly2xxx/.vdlc-shows) |
| **Studio**: your repository, with the content, the secrets and a short workflow that calls the engine | `cards/`, `films/`, `vdlc-book.yml` | a finished book in `films/`, `vdlc-cartoon.yml` | `shows/<show>/`, one workflow for each show |
| **This plugin**: what Claude does with them | `vdlc-github-book` | `vdlc-github-cartoon` | `vdlc-github-show` |

The plugin holds no pipeline code. It is written instructions that Claude follows when you ask it to set a repository
up, start a run, follow it or report it. A scheduled show runs on GitHub alone: no Claude and no plugin take part, so
it goes on whether or not the plugin is installed. A change to how episodes, books or cartoons are made is therefore a change in an
engine, not here.

## Skills

| Skill | Use it for |
| :-- | :-- |
| `vdlc-github-book` | Start a run for a film folder (Run workflow, or a `vdlc` issue when dispatch isn't allowed), follow the stage jobs, tell you when a ✋ gate waits, do the **quality-control** step while the run waits for it (check the story and every PDF page, fix small text faults, draw the film's character kit once and an SVG illustration per panel, add notes to the author questions, push `book/qc.md`), report the summary rows, the story-named book PDF, the QC verdict, the silent animatic artifact, the open questions and the pull request, and apply the author's answers when asked. Says plainly when the run is a free **sketch draft**. |
| `vdlc-github-cartoon` | Start a cartoon of a finished book (Run workflow, or a `vdlc-cartoon` issue when dispatch isn't allowed), show you the added lines and change them as you say, improve who is who and what moves before filming, start the film on your word, follow the eight stages, and report the video and the pull request, saying plainly what stayed simple or failed. |
| `vdlc-github-show` | Start the day's episode of a show, or another of its stories (Run workflow, or a `/pick 2` comment when dispatch isn't allowed), follow the six stages, and report the videos, the script books and the pull request, with what a person must check before posting. Says plainly what failed or was skipped. |
| `vdlc-github-setup` | Check a studio repository for films, cartoons, shows or all of them. For films it adds the caller workflow and the `vdlc` label if missing, then checks secrets, the `vdlc-review` environment, the Actions pull-request setting and engine access. For cartoons it adds the caller and the `vdlc-cartoon` label. For a show it checks the folder with the engine's own `check`, or prepares a new show's folder and workflow in a pull request. It lists, with links, what only you can do. |

## Install

In Claude Code:

```text
/plugin marketplace add ly2xxx/vdlc-plugin
/plugin install vdlc-github@vdlc
```

The marketplace is named `vdlc` so it sits beside the `ly2xxx` marketplace of
`sdlc-github` without a clash.

## Films: sketch drafts and costs

With no `GEMINI_API_KEY` secret in the content repository, runs are sketch drafts:
each scene's notebook sketch becomes its panels' picture and no image model is
called. With the key, Gemini draws the reference sheets and pictures (paid), and
Ollama Cloud checks them against the sheets. Choose per run with the
`image_backend` option: `auto`, `gemini` or `sketch`.

## Films: quality control

Before the pull request opens, the run waits (job `6 · ⏸ Quality control`, up to
`VDLC_QC_MINUTES` minutes, default 60) for the Claude session driving it to check
the book. The `vdlc-github-book` skill renders every page, fixes only narration,
glosses and typos in `book/script.json`, draws comic-style SVG illustrations that
the book places below each notebook sketch, and writes `book/qc.md` (a verdict,
the changes made and the findings for the author). The run rebuilds the book and
puts the report at the top of the pull request. Set `VDLC_QC_MINUTES` to `0` to
skip the wait.

## Cartoons: your lines

The run opens a pull request with the added lines, numbered, and a still of each picture. Tell Claude what to change, or
reply there yourself: `/line 3 Is that free?`, `/line 3 drop`, `/lines make Mum funnier`, `/acting`, and `/film` when you
like them. The video is a download for 30 days; it is never committed and never posted anywhere.

## Shows: another story

Each morning or evening run opens an issue with up to eight stories and makes the first. For another one, ask Claude
("pick story 2 in Chinese, focus on the manager"), or reply `/pick 2 chinese focus on the manager` on the issue
yourself. The videos are downloads from the run, for 30 days; the scripts and the books are in the pull request.

## Separate from sdlc

Nothing in this plugin calls the sdlc repositories (`.github`, `sdlc-github`,
`sdlc-gateway`); a test checks that.

## Licence

[PolyForm Noncommercial 1.0.0](LICENSE).
