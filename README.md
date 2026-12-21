# vdlc-plugin

The `vdlc-github` Claude plugin, for the **VDLC Picture Book** pipeline: a hand-drawn storyboard in a
films content repository (such as `ly2xxx/yang_film_studio`) becomes a script,
consistent scene pictures and a readable, quality-checked book PDF, through a stepped GitHub
Actions workflow with ✋ review gates.

Three parts:

- **Engine**: [`ly2xxx/.vdlc-films`](https://github.com/ly2xxx/.vdlc-films) holds
  the `vdlc` Python package and the reusable workflow.
- **Content**: your films repository holds `cards/`, `films/` and a thin caller,
  `.github/workflows/vdlc-book.yml`, copied from the engine's
  `templates/vdlc-book.yml`. Secrets, the `vdlc` label and the `vdlc-review`
  environment are set there.
- **This plugin** adds the Claude parts: setting a content repository up, starting
  a run, following it through the gates, and reporting the result.

## Skills

| Skill | Use it for |
| :-- | :-- |
| `vdlc-github-book` | Start a run for a film folder (Run workflow, or a `vdlc` issue when dispatch isn't allowed), follow the stage jobs, tell you when a ✋ gate waits, do the **quality-control** step while the run waits for it (check the story and every PDF page, fix small text faults, draw the film's character kit once and an SVG illustration per panel, add notes to the author questions, push `book/qc.md`), report the summary rows, the story-named book PDF, the QC verdict, the silent animatic artifact, the open questions and the pull request, and apply the author's answers when asked. Says plainly when the run is a free **sketch draft**. |
| `vdlc-github-setup` | Check a films content repository: adds the caller workflow and the `vdlc` label if missing, then checks secrets, the `vdlc-review` environment, the Actions pull-request setting and engine access, and lists, with links, what only you can do. |

## Install

In Claude Code:

```text
/plugin marketplace add ly2xxx/vdlc-plugin
/plugin install vdlc-github@vdlc
```

The marketplace is named `vdlc` so it sits beside the `ly2xxx` marketplace of
`sdlc-github` without a clash.

## Sketch drafts and costs

With no `GEMINI_API_KEY` secret in the content repository, runs are sketch drafts:
each scene's notebook sketch becomes its panels' picture and no image model is
called. With the key, Gemini draws the reference sheets and pictures (paid), and
Ollama Cloud checks them against the sheets. Choose per run with the
`image_backend` option: `auto`, `gemini` or `sketch`.

## Quality control

Before the pull request opens, the run waits (job `6 · ⏸ Quality control`, up to
`VDLC_QC_MINUTES` minutes, default 60) for the Claude session driving it to check
the book. The `vdlc-github-book` skill renders every page, fixes only narration,
glosses and typos in `book/script.json`, draws comic-style SVG illustrations that
the book places below each notebook sketch, and writes `book/qc.md` (a verdict,
the changes made and the findings for the author). The run rebuilds the book and
puts the report at the top of the pull request. Set `VDLC_QC_MINUTES` to `0` to
skip the wait.

## Separate from sdlc

Nothing in this plugin calls the sdlc repositories (`.github`, `sdlc-github`,
`sdlc-gateway`); a test checks that.

## Licence

[PolyForm Noncommercial 1.0.0](LICENSE).
