---
name: vdlc-github-cartoon
description: Turn a finished picture book into a cartoon film of about two minutes, with a narrator, talking characters, sounds and captions, through the VDLC Cartoon workflow in the user's films repository. Shows the author the few added lines and changes them as they wish, improves who is who and what moves, films only when the author says so, watches the result and reports the video and the pull request. Use for "vdlc-github-cartoon", "make a cartoon of the Field Snail", "turn the book into a film", "animate my picture book", "change line 3 of the cartoon", "make Mum funnier in the cartoon", "film the cartoon", "where is the cartoon's video", "why did the cartoon fail". To make the book first use vdlc-github-book; for daily stand-up shows use vdlc-github-show; for a film about a code base use vdlc-github-explain.
---

# VDLC GitHub cartoon

You take one finished picture book to a cartoon: about two minutes, 1280×720, English.
The book's own drawings move and talk, and its words are kept word for word; Ollama
adds a few short lines of dialogue. The studio's `vdlc-cartoon.yml` calls the engine's
`vdlc-github-cartoon.yml` in `ly2xxx/.vdlc-films`; the branch `cartoon/<film>`, the
run and the pull request belong to the studio.

**The author decides twice**: which added lines stay, and whether to merge. You never
say `/film` before the author has seen the lines, never merge or close the pull
request, and never post the film anywhere. **GitHub does the making, with or without
you**: without you the film is only plainer (step 4).

```text
1 · Read the book → 2 · Write the lines → 3 · Plan the acting → 4 · ✋ Open the pull request
                          ↑ /line, /lines        ↑ /acting              │ the author reads the lines
                                                                        ↓ /film
           5 · Record the voices → 6 · Mix the sound → 7 · Film → 8 · Link the video
```

## 0. Check the ground

1. The repository: the one the user names, else the one this session works on when it has `films/`.
   Else the author's own studio, `ly2xxx/yang_film_studio`, but only when
   `gh api repos/ly2xxx/yang_film_studio --jq .permissions.push` says `true`. Otherwise ask; offer
   `vdlc-github-setup` to somebody who has no studio yet.
   The film is a folder in `films/` (`002-field-snail`); from a title, find it with
   `gh api repos/<repo>/contents/films --jq '.[].name'`.
2. The book must be finished **on the default branch**: `films/<film>/book/script.json` and
   an `illustrations/<panel>.svg` for every panel. The film moves these drawings, so a book
   without them can't be filmed: make them with the `vdlc-github-book` skill first. A book
   that is still in a pull request has to be merged first.
3. `.github/workflows/vdlc-cartoon.yml` must be there. If not, use `vdlc-github-setup`.
4. A cartoon already under way? `gh api "repos/<repo>/pulls?state=open" --jq '.[] |
   select(.head.ref | startswith("cartoon/")) | [.number, .head.ref] | @tsv'`. Go on with
   that one (step 3) instead of starting again.

## 1. Start it

Prefer **workflow dispatch**:

```bash
gh api -X POST repos/<repo>/actions/workflows/vdlc-cartoon.yml/dispatches \
  -f ref=<default branch> -f 'inputs[film]=002-field-snail'
```

If that is refused (Claude Code on the web returns 403), open an **issue**. The label
starts the run, so it must be there; create it if the studio doesn't have it yet.

```bash
gh api repos/<repo>/labels/vdlc-cartoon > /dev/null 2>&1 ||
  gh api repos/<repo>/labels -f name=vdlc-cartoon -f color=F2A03D -f description="Start a VDLC Cartoon run"
gh api repos/<repo>/issues -f title="Cartoon: The Field Snail" -f body="film: 002-field-snail" \
  -f 'labels[]=vdlc-cartoon' --jq .html_url
```

Starting again on a film that has a cartoon keeps its lines and its plan.

## 2. Follow it

```bash
gh api "repos/<repo>/actions/workflows/vdlc-cartoon.yml/runs?per_page=5" \
  --jq '.workflow_runs[] | [.id, .event, .status, .conclusion, .display_title] | @tsv'
gh api repos/<repo>/actions/runs/<run_id>/jobs --jq '.jobs[] | [.name, .status, .conclusion] | @tsv'
```

Jobs 1 to 4 take some minutes, mostly the model's two answers; 5 to 8 take several
more, mostly the voices and the film. Look every minute or two, never in a tight loop.
`skipped` jobs are by design: a `/film` skips 1 to 4, a start skips 5 to 8. A comment that is no
reply leaves a run that is skipped whole.

## 3. Show the author the lines ✋

When job 4 is done, read the pull request (branch `cartoon/<film>`) and show the author
**every added line with its number and who says it**, picture by picture, and the pull request's
link. Say what isn't theirs yet: the lines are Ollama's, the unnumbered ones are the
book's. If the run's page says "the book's words only", the model gave no good answer:
say so, and offer to try again with `/lines` and a wish.

Turn what they say into replies on the pull request. Their wish is the go-ahead for the
comment; the comment holds **only** the reply, no signature:

| They want | Comment |
| :-- | :-- |
| Other words | `/line 3 Is that free?` |
| A line out | `/line 3 drop` |
| Several of these | one comment, one a row, with the numbers they see now |
| Another tone for all of them | `/lines make Mum funnier` (it replaces **every** added line) |
| Another plan of camera and movements | `/acting` (it replaces your own plan of step 4, too) |

Wait for the answer to one comment before the next: the numbers may have changed. An
added line has at most 12 words, says nothing the pictures contradict, and is spoken by
somebody of the story. Only an owner, a member or a collaborator is heard.

## 4. Make the acting better, before `/film`

This is your part, and the difference between a plain film and a good one. Do it when
the author is happy with the lines, because a changed line can throw the plan away.

1. Get the branch and look at every still in `films/<film>/cartoon/stills/`, beside the
   pull request's lines.

   ```bash
   git clone -q --depth 1 --branch cartoon/<film> https://github.com/<repo> <scratch>/studio
   git clone -q --depth 1 https://github.com/ly2xxx/.vdlc-films <scratch>/engine
   ```

2. **Names**, `cartoon/cast.json`. `panels.<panel>.people` names the people of a drawing in the
   order they are drawn. An `extra-1`, or a wrong name, is somebody the engine couldn't
   recognise: write the right name there, one that `people` has. They keep still and
   silent until they have one. The captions show `name` from `people` and `voices`: write "Mum" and
   "Dad" for a "Parents 2". In `voices`, `speakers` are the script's names for that
   voice; you may add `"voice"` (a Kokoro voice), `"pace"` (0.5 to 1.6) and `"change"`
   (`small`, `deep`, `muffled`).
3. **Things that move.** A thing can act when its drawing has a label:
   `<g id="prop:jar">` around the shapes that belong together, `<g id="who:sister">` on a
   person's group. Add only these `<g>` tags and ids in `book/illustrations/<panel>.svg`; the
   picture must look the same as before. `cast.json` is not made again: write the new name in its
   place in `panels.<panel>.props` or `people`, too, in the order they are drawn.
4. **The plan**, `cartoon/acting.json`. For each panel a `camera` (`hold`, `push-in`, `pull-back`,
   `pan-left`, `pan-right`, or `close-up` with `on` a name) and at most 8 `cues`:

   ```json
   {"line": "4-p2-2", "at": "start", "who": "snail", "do": "slide", "to": "jar"}
   ```

   `line` is an id of `cartoon/script.json`; `at` is `start`, `end` or a word of that line. A person can
   `look`, `point`, `reach` (to a name, `left`, `right`, `up`, `down` or `camera`), `face`
   (`calm`, `smile`, `worried`, `scared`, `sly`), `shake`, `walk-in`, `walk-out`. A thing can
   `slide`, `hop`, `shake`, `rise`, `drop`, `appear`, `vanish`. `"who": "room", "do": "sound"` has
   `to` one of `footsteps`, `door`, `clunk`, `slither`, `whoosh`, `splash`, `engine`, `birds`, `traffic`.
   Spend cues where the story turns: a look before a line, a face after a surprise, the thing
   that moves when the words say so, one sound. Leave quiet pictures quiet.
5. **Check it with the engine**, from the studio's folder. `acting` must say "kept as it is":
   anything else names what can't be played, and it has written a plan of its own over yours,
   so keep a copy. Then take the stills again and look at them:
   the thing a line speaks of is in the picture, and the camera is on who speaks. Needs a Chrome; `VDLC_CHROME`
   names one that isn't Google Chrome.

   ```bash
   pip install -q -r <scratch>/engine/requirements.txt playwright
   export PYTHONPATH=<scratch>/engine
   python -m vdlc_cartoon acting films/<film> && python -m vdlc_cartoon film films/<film> --stills
   ```

6. Commit `films/<film>/cartoon` and any labels as `cartoon: acting of <film>` and push to
   `cartoon/<film>`. Tell the author in two or three lines what will move.

If you can't look at pictures or push, say so and go on: the plan that is there works.

## 5. Film it

When the author says the lines are right, comment `/film` on the pull request (or dispatch
with `inputs[step]=film`). The run films the branch as it is at that moment; a line
changed meanwhile needs another `/film`.

## 6. Watch it and report

Job 8 puts the link to the video on the pull request. Download it if you can (a refused
artifact download is common; then the author is the first to see it, and you say so), and
look at a frame every few seconds: heads whole, captions readable and off the faces, the
right mouth moving. You can't hear it: say that the voices need the author's ears.

Report in this order:

1. **One line**: the film's title, its length, the link to the video, the pull request.
2. **What is in it**: the added lines that stayed, who speaks with which voice, what moves.
3. **What failed or is plain**, in plain words: the book's words only, the simple plan,
   people who keep still.
4. **What is theirs**: download the video within 30 days (sound and video are never
   committed), change lines and reply `/film` again, then merge to keep the words, the plan
   and the stills, or close to drop them.

## 7. When something failed

A failure leaves a comment with the stage and the reason, and changes nothing that was there.

- **"missing …/book/script.json" or a drawing**: the book isn't finished on the default
  branch (step 0).
- **"there is no added line 11"**: the numbers changed. Read the pull request again.
- **"the branch cartoon/… does not fit the main branch any more"**: the book changed under an
  old cartoon. Ask the author before you delete that branch: their lines are on it.
- **"the pull request could not be opened"**: the Actions setting in `vdlc-github-setup`.
- **A download or a time limit in 5 to 7**: "Re-run failed jobs" on the run's page.
- **The same stage fails twice, or an error in the engine's own code**: report the log
  lines around it. It is fixed in `ly2xxx/.vdlc-films`.

## Gotchas

- **`vdlc-cartoon` is not `vdlc`**: the second label starts a new book.
- **The book stays as it is**: the cartoon writes in `films/<film>/cartoon/` only. A mistake in the
  book's words is mended in the book, and then the cartoon is started again.
- **A person cut at the waist** gets legs in the film, down to what they stand behind.
- **Two replies at once**: GitHub keeps one run waiting and drops the ones between.
