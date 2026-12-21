# vdlc-plugin

The `vdlc-github` Claude plugin, for the **VDLC Picture Book** pipeline: a hand-drawn storyboard in a
films content repository (such as `ly2xxx/yang_film_studio`) becomes a script,
consistent scene pictures and a readable `book.pdf`, through a stepped GitHub
Actions workflow with ✋ review gates.

Three parts:

- **Engine**: [`ly2xxx/.github-film`](https://github.com/ly2xxx/.github-film) holds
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
| `vdlc-github-book` | Start a run for a film folder (Run workflow, or a `vdlc` issue when dispatch isn't allowed), follow the stage jobs, tell you when a ✋ gate waits, and report the summary rows, thumbnails, the `book-pdf` artifact and the pull request. Says plainly when the run is a free **sketch draft**. |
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

## Separate from sdlc

Nothing in this plugin calls the sdlc repositories (`.github`, `sdlc-github`,
`sdlc-gateway`); a test checks that.

## Licence

[PolyForm Noncommercial 1.0.0](LICENSE).
