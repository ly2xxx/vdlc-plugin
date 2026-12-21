---
name: vdlc-github-book
description: Start, follow and report a VDLC Picture Book run in a films content repository (default ly2xxx/yang_film_studio), which calls the engine workflow in ly2xxx/.vdlc-films. Opens a vdlc issue or a workflow dispatch for a film folder, watches the numbered stage jobs, tells the user when a ✋ review gate is waiting (with the run link), and does the quality-control step while the run waits for it, checking the story and every PDF page, fixing small text faults, drawing an SVG illustration per panel when able, and pushing book/qc.md. Then reports the summary rows, the story-named book PDF and the pull request, saying plainly when the run is a sketch draft. Use for "vdlc-github-book" followed by a film, "make the picture book for 001-walter-dad", "run the vdlc pipeline", "build the book as a sketch draft", "how is my vdlc run going", "quality-check the book", or to continue a run that is waiting at a gate.
---

# VDLC GitHub book

You drive one run of the **VDLC Picture Book** workflow in a films content
repository. The content repository's thin caller, `.github/workflows/vdlc-book.yml`,
runs the engine's reusable workflow from `ly2xxx/.vdlc-films`; the run, its jobs,
branch `vdlc/<film>` and pull request all belong to the content repository. The
jobs show as `book / <job name>` (for example `book / 1 · Canvas from the sketch`).
The workflow does
the work: Ollama reads the sketches and writes the script, Gemini (or the sketch
draft) makes the pictures, and each stage's own report decides pass or fail. You
start the run, keep the user informed at every ✋ gate, do the quality-control step
when the run waits for it (step 4), and report the result. You never approve a
gate, merge the pull request or say a stage passed unless its job says so. The
quality-control step is the only time you write to the branch `vdlc/<film>`.

```text
resolve → 1 · Canvas from the sketch → ✋ Review canvas → 2 · Ollama writes the script
        → ✋ Review script → 3 · Reference sheets → ✋ Review sheets
        → 4 · Scene pictures + consistency check → 5 · Book PDF
        → 6 · ⏸ Quality control (waits for book/qc.md from you) → 7 · ✋ Open the pull request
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
- **`5 · Book PDF` succeeded**: start step 4 at once. Don't wait for job 6 to
  show as running: it counts any `qc.md` committed after the book job's commit.

## 4. Quality control

Job `6 · ⏸ Quality control` waits up to `VDLC_QC_MINUTES` minutes (default 60;
its summary says "Waiting up to N minutes …") for `films/<film>/book/qc.md` on
`vdlc/<film>`. When the file arrives, it rebuilds the book with `--force`, commits
the result, and job 7 puts `qc.md` at the top of the pull request. If nothing
arrives, the pull request opens marked "Not quality-checked". If the summary says
"Quality control skipped", the repository set `VDLC_QC_MINUTES=0`: skip this
step. Pushing needs write access to the content repository; without it, tell the
user and let the wait time out.

1. **Get the branch** into a scratch folder: `git clone -q --depth 50 -b
   vdlc/<film> https://github.com/<repo> <dir>`.
2. **Look at every page.** `book/book.json` names the PDF in `pdf` and lists the
   pages. Render each page to an image and look at all of them:

   ```bash
   pip install -q pymupdf
   python -c "import pymupdf,sys; d=pymupdf.open(sys.argv[1]); [p.get_pixmap(dpi=80).save(f'{sys.argv[2]}/page-{i+1:02}.png') for i,p in enumerate(d)]" <pdf> <out-dir>
   ```

   Also read the book job's summary for `layout` warn rows ("text runs past the
   bottom margin") and `panel <id> illustration` warn rows.
3. **Read the story**: `book/script.json` (the panels), `scenes/*.md` (each
   scene's Action and Dialogue), the cards the scenes link (`cards/characters`,
   `cards/props`, `cards/styles`), and each panel's picture,
   `book/pictures/<panel>.jpg` (in a sketch draft, the notebook sketch).
4. **Check**:
   - layout: text overlapping, cut off or past the bottom margin; the title page;
   - story: each narration matches its picture and its scene's Action; the panels
     tell the scenes in order; names stay the same throughout;
   - language: typos and grammar; each gloss means what its dialogue line says.
5. **Fix only text**, and only in `book/script.json`: a panel's `narration`, a
   dialogue item's `gloss`, and typos in them. Narration stays English, at most
   40 words, with no Chinese characters; a gloss stays non-empty English. Never
   change panel ids, the number of panels, speakers, dialogue `line`s, scene
   files, cards, `book/script.md`, or `book.json` and the PDF (the job rebuilds
   them). Anything bigger, such as a wrong scene order, a missing beat or a
   character who doesn't match the sketch, is a finding for the author, not a fix.
6. **Draw illustrations, if you can.** One `book/illustrations/<panel>.svg` per
   panel, drawn after looking at that panel's picture and reading its narration
   and its scene's Action. It shows the same moment as the sketch, in comic style.
   The book puts it below the sketch, with the narration in a caption box under it.
   - `<svg xmlns="http://www.w3.org/2000/svg" width="800" height="600"
     viewBox="0 0 800 600">`, with a full-size background `<rect>`.
   - Bold dark ink outlines (`stroke-width` 4–6), flat fills, at most about 6
     colours, taken from the style card's tokens where it names any.
   - Characters and props as their cards' prompt text describes them, the same in
     every panel (same clothes, hair and colours).
   - Only `rect`, `circle`, `ellipse`, `line`, `polyline`, `polygon`, `path` and
     `g`. No `<text>` (the words are already on the page), and no `<filter>`,
     `<image>`, `<script>`, `<style>`, gradients, external links or entities.
   - Under 200 KB each. Check every file loads and has a size:
     `python -c "import sys; from svglib.svglib import svg2rlg; d=svg2rlg(sys.argv[1]); assert d is not None and d.width > 0 and d.height > 0" <svg>`
     (`pip install -q svglib`).
   - Optional preview: copy the film into another scratch folder, run the
     engine's `python -m vdlc book films/<film> --force` there with `PYTHONPATH`
     pointing at a clone of `ly2xxx/.vdlc-films`, and render the pages again.
     Don't commit what the preview writes.

   If you can't draw, say so in `qc.md` and leave the pages as they are.
7. **Write `films/<film>/book/qc.md`** in exactly this shape:

   ```markdown
   # Quality control: <film>

   Verdict: ready

   ## Changes made
   - 2-p1 narration: "recieves" → "receives".
   - Illustrations for 13 of 13 panels.

   ## Findings for the author
   - Scene 3: the sketch shows two bodyguards; the cards define one.
   ```

   `Verdict: ready` when the book reads well as it stands after your fixes;
   `Verdict: needs author` when a finding needs the author before video work.
   Write "None." under a heading with nothing in it.
8. **Push one commit** with only `book/script.json`, `book/illustrations/` and
   `book/qc.md`: `git add` those paths, `git commit -m "vdlc: qc <film>"`, `git
   push origin HEAD:vdlc/<film>`. Push before the wait ends; when time is short,
   push `qc.md` with what you have and list what you didn't check.
9. **Follow job 6**: it should rebuild, commit "vdlc: qc <film>" and succeed. If
   it fails, the rebuild rejected your changes: report its rows. Fix them on the
   branch, then rerun with `start: book` (which waits for quality control again).

## 5. Report

When `7 · ✋ Open the pull request` (shown as `book / 7 · ✋ Open the pull request`) succeeds:

1. The pull request: `gh api "repos/<repo>/pulls?head=<owner>:vdlc/<film>&state=open"`.
   Its title starts "VDLC Picture Book (sketch draft):" for a sketch run.
2. The book: the `book-pdf` artifact of the run
   (`gh api repos/<repo>/actions/runs/<run_id>/artifacts`), and the PDF on the
   branch, named after the story: `films/<film>/book/<story-name>.pdf`, the file
   `book/book.json` names in `pdf`.
3. The thumbnails stage 4 put in its summary, or the pictures under
   `films/<film>/book/pictures/` on the branch.
4. `films/<film>/book/checks.json`: panels that failed or needed redraws, and the
   `backend` of each.

5. The quality-control verdict and findings from `qc.md`, or that the book was
   not quality-checked.

Lead with the outcome in one line (book ready, sketch draft or Gemini, QC verdict,
PR link), then anything the user must decide, starting with the QC findings. Leave merging the pull request to the user.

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
- **The run waits at `6 · ⏸ Quality control` and nobody is doing step 4** (for
  example the session that started the run has ended): a new session can do it
  while the wait lasts. Otherwise the pull request opens "Not quality-checked"
  when the wait ends.
- **Illustrations added after a run** show only after a rebuild: rerun with
  `start: book` (or `force`), which waits for quality control again.
