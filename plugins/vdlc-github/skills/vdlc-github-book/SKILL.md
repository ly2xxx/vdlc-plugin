---
name: vdlc-github-book
description: Start, follow and report a VDLC Picture Book run in a films content repository (default ly2xxx/yang_film_studio), which calls the engine workflow in ly2xxx/.github-film. Opens a vdlc issue or a workflow dispatch for a film folder, watches the numbered stage jobs, tells the user when a ✋ review gate is waiting (with the run link), and reports each stage's summary rows, the picture thumbnails, the book-pdf artifact and the pull request, saying plainly when the run is a sketch draft. Use for "vdlc-github-book" followed by a film, "make the picture book for 001-walter-dad", "run the vdlc pipeline", "build the book as a sketch draft", "how is my vdlc run going", or to continue a run that is waiting at a gate.
---

# VDLC GitHub book

You drive one run of the **VDLC Picture Book** workflow in a films content
repository. The content repository's thin caller, `.github/workflows/vdlc-book.yml`,
runs the engine's reusable workflow from `ly2xxx/.github-film`; the run, its jobs,
branch `vdlc/<film>` and pull request all belong to the content repository. The
jobs show as `book / <job name>` (for example `book / 1 · Canvas from the sketch`).
The workflow does
the work: Ollama reads the sketches and writes the script, Gemini (or the sketch
draft) makes the pictures, and each stage's own report decides pass or fail. You
start the run, keep the user informed at every ✋ gate, and report the result. You
never approve a gate, merge the pull request or say a stage passed unless its job
says so.

```text
resolve → 1 · Canvas from the sketch → ✋ Review canvas → 2 · Ollama writes the script
        → ✋ Review script → 3 · Reference sheets → ✋ Review sheets
        → 4 · Scene pictures + consistency check → 5 · Book PDF → 6 · ✋ Open the pull request
```

## 0. Check the ground

1. The repository: the user names it, else `ly2xxx/yang_film_studio`.
2. The caller is on the default branch: `gh api repos/<repo>/contents/.github/workflows/vdlc-book.yml`.
   Call it `<wf>` = `vdlc-book.yml` below. If it isn't there but
   `.github/workflows/vdlc-github-book.yml` is (the engine repository running its own
   films), use `<wf>` = `vdlc-github-book.yml`. If neither is there, or the user asks
   about setup, use the `vdlc-github-setup` skill first.
3. The film folder exists: `gh api repos/<repo>/contents/films/<film>`. List `films/`
   if the user didn't name one, and ask which.
4. Look for a run already going for the same film (`gh api "repos/<repo>/actions/workflows/<wf>/runs?per_page=10"`,
   status `queued`, `in_progress` or `waiting`). Runs for one film share a
   concurrency group, so a second run waits for the first. Offer to follow the
   existing run instead.

## 1. Choose the options

| Option | Values | Default | Ask when |
| :-- | :-- | :-- | :-- |
| `film` | a folder under `films/` | none | always needed |
| `start` | `auto`, `canvas`, `script`, `refs`, `pictures`, `book` | `auto` | the user wants to redo from a stage |
| `force` | `true`, `false` | `false` | the user wants to replace outputs that exist |
| `image_backend` | `auto`, `gemini`, `sketch` | `auto` | the user mentions cost, drafts or Gemini |

`image_backend` `auto` means Gemini when the repository has a `GEMINI_API_KEY` secret,
otherwise a **sketch draft**: each scene's notebook sketch becomes its panels'
picture, with no paid image calls. `gemini` with no key makes the run fail at
`resolve`. Say which backend you expect before starting, because Gemini costs money
(up to 3 image calls per reference sheet and per panel, capped by `VDLC_MAX_IMAGES`
for the pictures stage).

## 2. Start the run

Prefer **workflow dispatch** when you can:

```bash
gh api -X POST repos/<repo>/actions/workflows/<wf>/dispatches \
  -f ref=main -f 'inputs[film]=<film>' -f 'inputs[start]=auto' \
  -f 'inputs[force]=false' -f 'inputs[image_backend]=auto'
```

If dispatch is refused (Claude Code on the web returns 403), **open an issue**
labelled `vdlc` instead. An issue run always starts at `auto` without `force`:

```bash
gh api repos/<repo>/issues -f title="Picture book: <film>" -f 'labels[]=vdlc' \
  -f body=$'film: <film>\nimage_backend: <auto|gemini|sketch>'
```

Then find the run: the newest run of `<wf>` created after you
started (`created` later than your request). Give the user its link.

## 3. Follow it

Read the jobs every minute or two, never in a tight loop:

```bash
gh api repos/<repo>/actions/runs/<run_id>/jobs --jq '.jobs[] | [.name, .status, .conclusion] | @tsv'
```

- **`resolve`** writes "Image backend: Gemini" or "Image backend: sketch draft (no
  GEMINI_API_KEY)" to its summary. Tell the user which one it is.
- **A stage finished**: report its rows (status, item, note) from the job's
  summary or log. A `fail` row is the stage's own verdict; quote it.
- **A ✋ gate is waiting** (the run's status is `waiting`, or
  `gh api repos/<repo>/actions/runs/<run_id>/pending_deployments` lists
  `vdlc-review`): stop and tell the user what to look at on the branch
  `vdlc/<film>` (canvas: `films/<film>/story.canvas` and `scenes/`; script:
  `films/<film>/book/script.md`; sheets: `cards/refs/`), and give the run link to
  approve or reject. Don't approve it yourself.
- **A stage failed**: the gates after it are skipped by design, so the run ends.
  Report the failing rows and the log lines around them, and suggest the fix and
  the `start` stage to rerun from.
- **Sketch draft**: stage 3 reports "sketch draft: no sheet" rows and stage 4
  "sketch draft from <crop>". That is expected, not a failure.

## 4. Report

When `6 · ✋ Open the pull request` (shown as `book / 6 · ✋ Open the pull request`) succeeds:

1. The pull request: `gh api "repos/<repo>/pulls?head=<owner>:vdlc/<film>&state=open"`.
   Its title starts "VDLC Picture Book (sketch draft):" for a sketch run.
2. The book: the `book-pdf` artifact of the run
   (`gh api repos/<repo>/actions/runs/<run_id>/artifacts`), and
   `films/<film>/book/book.pdf` on the branch.
3. The thumbnails stage 4 put in its summary, or the pictures under
   `films/<film>/book/pictures/` on the branch.
4. `films/<film>/book/checks.json`: panels that failed or needed redraws, and the
   `backend` of each.

Lead with the outcome in one line (book ready, sketch draft or Gemini, PR link), then
anything the user must decide. Leave merging the pull request to the user.

## Gotchas

- **Two runs for one film** queue behind each other; an issue edited after opening
  doesn't start a run, only opening or labelling it does.
- **A canvas that already exists** makes stage 1 report "exists" and pass. That is
  normal for films drawn by hand in Obsidian.
- **Prompts use scene sections, never raw scene files**: a scene's transcription can
  quote names on the IP blocklist, so a blocked-term failure usually means a card's
  prompt text needs changing, not the scene file.
- **No Gemini key, but the user wants real pictures**: the run will be a sketch
  draft. Point them at the `vdlc-github-setup` skill to add the secret first.
