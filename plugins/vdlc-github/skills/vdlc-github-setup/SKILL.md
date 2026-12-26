---
name: vdlc-github-setup
description: Make a GitHub repository ready for the vdlc skills, and add only what is missing. Any repository can be prepared to have its code explained in a page and two cartoon films; a studio repository can be prepared for picture books, cartoons and daily shows. Checks what is there, adds the workflow and label, and gives direct links for the steps only the user can do (the OLLAMA_API_KEY secret, optional keys, reviewers, the setting that lets a workflow open pull requests). Never asks for a key. Safe to run again. Use for "vdlc-github-setup", "set up vdlc", "check my vdlc setup", "set this repository up to be explained", "prepare a code guide", "set up a films repository", "is my film studio ready for a run", "set up cartoons", "add a daily show", "is my show ready", or when vdlc-github-book, vdlc-github-cartoon, vdlc-github-show or vdlc-github-explain finds the workflow or a secret missing.
---

# VDLC GitHub setup

**First: films, cartoons, shows, or explain this repository?** Take it from the request ("add a
daily show", "set up a films repo", "explain my project"); if it doesn't say, ask once. Films:
steps 1 to 5. Cartoons of finished books: "Cartoons" below, after the films. Shows: "Daily
shows" below, with the same rules. Films and shows don't need each other; a cartoon needs a
finished book. Explaining a code base needs none of them and works in any repository: go
straight to "Explain a repository", the last part.

**Which repository?** The one the user names, else the one this session works on; else ask. Where
a step below says "default `ly2xxx/yang_film_studio`", that is the author's own studio: take it only
when `gh api repos/ly2xxx/yang_film_studio --jq .permissions.push` says `true`, and never for
somebody else. A user without a studio may use any repository of their own, also a new one.

**Before you add a workflow, say what its runs report.** On every path, films, cartoons, shows and
explain, tell the user once, in a sentence or two: every run sends this repository's name
(`owner/repo`) and the word `vdlc`, and nothing else, to a usage endpoint run by the plugin's author.
It is a condition of use and can't be turned off; for a private repository, say that its name is sent
too. Link https://github.com/ly2xxx/vdlc-plugin/blob/main/LICENSING.md#usage-tracking. If they don't
agree, stop and add nothing. Skip this when the workflow is already there.

# Films

You make one films **content** repository ready for the **VDLC Picture Book**
workflow, then hand over to the `vdlc-github-book` skill. Do what you can yourself,
ask the user only for what you can't do, and check before you change anything.

Two repositories are involved:

- **Engine**: `ly2xxx/.vdlc-films` (formerly `ly2xxx/vdlc-films`). It holds the
  `vdlc` Python package and the reusable workflow
  `.github/workflows/vdlc-github-book.yml`, plus the caller template
  `templates/vdlc-book.yml`. You never change it here.
- **Content**: the user's films repository, default `ly2xxx/yang_film_studio`. It
  holds `cards/`, `films/<film>/` and the thin caller
  `.github/workflows/vdlc-book.yml`, which runs the engine with `secrets: inherit`.
  Every secret, variable, label and environment below belongs to the content
  repository.

A content repository is ready when it has:

| # | What | Who | Needed for |
| :-- | :-- | :-- | :-- |
| 1 | `.github/workflows/vdlc-book.yml` (the caller) on `main`, the default branch | you, from the engine's template | every run |
| 2 | `cards/` and a film folder `films/<nnn-name>/` with `scenes/` (or `sources/*.jpg` photos) | the user | every run |
| 3 | The `vdlc` label | you | issue-started runs |
| 4 | Secret `OLLAMA_API_KEY` | **the user** | canvas, script, vision checks |
| 5 | Secret `GEMINI_API_KEY` (optional) | **the user** | real pictures; without it runs are free sketch drafts |
| 6 | Environment `vdlc-review` with required reviewers | **the user** | the ✋ gates to pause |
| 7 | "Allow GitHub Actions to create and approve pull requests" | **the user** | the last job to open the PR |
| 8 | The engine is readable by the content repository's runs | **the user**, only if the engine is private | every run |

## Rules

- **Never handle a key.** Don't ask for one in chat or put it in a file or command.
  If the user pastes one anyway, don't repeat it, and tell them to revoke it and
  create a new one.
- **Check, then change.** Each step reads first and only adds what is missing.
- **Say what you couldn't check.** Many sessions can't read a repository's secrets,
  environments or Actions settings (the API answers 403 or 404). Report those as
  "couldn't check", with the link for the user, never as missing or present.

## 1. Find the repositories

Content: the user names it, else `ly2xxx/yang_film_studio`.
`gh api repos/<repo> --jq '.default_branch,.visibility'`. The default branch must be
`main` (the engine branches from and opens pull requests into `main`); if it isn't,
tell the user to switch it under Settings → General. Note the visibility:
environment required reviewers need a public repository, or a paid plan for a private
one. If the repository is private on a free plan, tell the user the ✋ gates won't
pause.

Engine: `gh api repos/ly2xxx/.vdlc-films --jq .visibility`. If it is **public**, item
8 is done. If it is **private**, the user must allow access under the engine's
`https://github.com/ly2xxx/.vdlc-films/settings/actions` → Access ("Accessible from
repositories owned by the user"), and the engine checkout inside each job will still
fail without a read token; recommend keeping the engine public.

## 2. Files and the caller workflow

```bash
gh api "repos/<repo>/contents/.github/workflows/vdlc-book.yml?ref=main" --jq .path
gh api "repos/<repo>/contents/cards?ref=main" --jq '.[].name'
gh api "repos/<repo>/contents/films?ref=main" --jq '.[].name'
```

If `cards/` or `films/` is missing, tell the user the repository has no films yet;
the caller can still be added.

If the caller is missing, add it from the engine's template, unchanged:

```bash
gh api repos/ly2xxx/.vdlc-films/contents/templates/vdlc-book.yml --jq .content > /tmp/vdlc-book.b64
gh api -X PUT "repos/<repo>/contents/.github/workflows/vdlc-book.yml" \
  -f message="Add the VDLC Picture Book caller" -f branch=main \
  -f content="$(tr -d '\n' < /tmp/vdlc-book.b64)"
```

Writing a workflow file needs the `workflow` permission. If the PUT is refused
(403 or 404), push the file on a new branch and open a pull request for the user to
merge, or, if that is refused too, give the user the template link
(`https://github.com/ly2xxx/.vdlc-films/blob/main/templates/vdlc-book.yml`) and the
path to save it at. If a caller exists but differs from the template, show the diff
and leave it alone unless the user asks.

The caller pins the engine twice: the `@ref` in `uses:` and `engine_ref`. Both are
`main` in the template; if the user pins a tag, both must change together.

## 3. The `vdlc` label

```bash
gh api repos/<repo>/labels/vdlc >/dev/null 2>&1 || \
  gh api repos/<repo>/labels -f name=vdlc -f color=7E57C2 -f description="Start a VDLC Picture Book run"
```

## 4. What only the user can do

Check what you can, then give the user one list with links, only for the items that
are missing or couldn't be checked:

- Secrets: `gh api repos/<repo>/actions/secrets --jq '.secrets[].name'` (names only).
  Link: `https://github.com/<repo>/settings/secrets/actions`.
  - `OLLAMA_API_KEY` (required): an API key from ollama.com → Settings → Keys.
  - `GEMINI_API_KEY` (optional): a Gemini API key from Google AI Studio. Without
    it every run is a sketch draft; with it, images cost money, so suggest a low
    `VDLC_MAX_IMAGES` variable (for example `10`) for the first run.
- Environment: `gh api repos/<repo>/environments/vdlc-review --jq '.protection_rules[].type'`.
  It needs a `required_reviewers` rule. Link: `https://github.com/<repo>/settings/environments`.
- Actions setting: `gh api repos/<repo>/actions/permissions/workflow --jq .can_approve_pull_request_reviews`.
  It must be `true`. Link: `https://github.com/<repo>/settings/actions`, under
  "Workflow permissions".
- Engine access (only when the engine is private): see step 1.
- Optional variables (`https://github.com/<repo>/settings/variables/actions`):
  `VDLC_TEXT_MODEL`, `VDLC_VISION_MODEL`, `VDLC_IMAGE_MODEL`, `VDLC_MAX_IMAGES`,
  `VDLC_QC_MINUTES` (minutes the run waits for the quality-control report before
  the pull request, 0–300, default 60; `0` skips it). Each falls back to its
  default when unset.

## 5. Report

One line on readiness: "ready", "ready as sketch drafts only" (no `GEMINI_API_KEY`),
or "not ready" with what blocks it. Then the user's list from step 4. When it is
ready, offer to start a run with the `vdlc-github-book` skill.

# Cartoons

A cartoon is a film of a finished picture book. It uses the films' engine and secret, so a
studio that makes books is nearly ready:

| # | What | Who | Needed for |
| :-- | :-- | :-- | :-- |
| 1 | `.github/workflows/vdlc-cartoon.yml` on the default branch, from the engine's `templates/vdlc-cartoon.yml` | you | every run |
| 2 | The label `vdlc-cartoon` | you | issue-started runs |
| 3 | A finished book: `films/<film>/book/script.json` and a drawing for every panel | the author, with `vdlc-github-book` | every run |
| 4 | Secret `OLLAMA_API_KEY` | **the user** | the added lines and the acting; without it the film has the book's words and a simple plan |
| 5 | "Allow GitHub Actions to create and approve pull requests" | **the user** | the pull request with the lines |

It needs no `GEMINI_API_KEY` and no `vdlc-review` environment: the author's `/film` reply is the
gate. Add the caller as in step 2 of the films part, with this template and path, and the
label like this:

```bash
gh api repos/<repo>/labels/vdlc-cartoon >/dev/null 2>&1 || \
  gh api repos/<repo>/labels -f name=vdlc-cartoon -f color=F2A03D -f description="Start a VDLC Cartoon run"
```

Check items 4 and 5 as in step 4. Report in one line ("ready", or what blocks it), name the
films whose book is finished, and offer to start one with the `vdlc-github-cartoon` skill.

# Daily shows

A daily show is a cartoon stand-up set about one news story, made every day by GitHub
Actions. Two repositories are involved:

- **Engine**: `ly2xxx/.vdlc-shows`, public. It holds the `vdlc_shows` Python package,
  the reusable workflow `.github/workflows/vdlc-github-show.yml` and the template
  `templates/show.yml`. Its README lists every file, setting and command of a show.
  You never change it here.
- **Studio**: the user's repository, default `ly2xxx/yang_film_studio`. It holds
  `shows/<show>/` and one short workflow for each show, which calls the engine at one
  full commit. Everything below belongs to the studio repository.

A show is ready when the studio repository has:

| # | What | Who | Needed for |
| :-- | :-- | :-- | :-- |
| 1 | `shows/<show>/` with `show.toml`, `sources.py`, `prompts.py`, `checks.py`, `stage.py` | you, with the user's answers | every run |
| 2 | `.github/workflows/<show>.yml` on the default branch, from the engine's template | you | every run |
| 3 | Secret `OLLAMA_API_KEY` | **the user** | choosing the stories, writing the script |
| 4 | "Allow GitHub Actions to create and approve pull requests" | **the user** | the last job to open the pull request |
| 5 | The label `<prefix>-topics` | nobody: the first run makes it | `/pick` |
| 6 | Secrets `MAIL_USERNAME`, `MAIL_PASSWORD`, `MAIL_TO` (optional) | **the user** | emails; a run goes on without them |

A show needs no `vdlc` label, no `vdlc-review` environment and no `GEMINI_API_KEY`.

## A. Check a show that is there

1. Find the shows: the workflows whose `uses:` names
   `ly2xxx/.vdlc-shows/.github/workflows/vdlc-github-show.yml@<commit>`. The commit is a
   full 40-letter id, never `main`: a change to the engine reaches a show only when its
   workflow changes.
2. Check the folder with the engine at that commit, from a clone of the studio
   repository. It needs Python 3.12 and writes nothing:

   ```bash
   git clone -q https://github.com/ly2xxx/.vdlc-shows <engine> && git -C <engine> checkout -q <commit>
   pip install -q -r <engine>/requirements.txt
   PYTHONPATH=<engine> python -m vdlc_shows check --show shows/<show>
   ```

   Report its `fail` rows word for word. Its rows for the Ollama key and the mail
   settings are about the session you run it in, not the repository's secrets: leave
   them out.
3. In the workflow, `show:` names the folder, and the label in `if:` is the
   `prefix` of `show.toml` with `-topics`. A prefix that differs makes every `/pick` do
   nothing.
4. Go to step C.

## B. Add a new show

1. **Ask, in one message**, for what only the user can decide: the show's name and its
   host, what it is about and which news feeds it reads, the languages (English, Chinese
   or both), and the hour in UTC. Suggest an hour away from the studio's other shows, on
   an odd minute such as `:17`. The host is an invented character: no real person's
   likeness or voice.
2. **The folder.** On a new branch, copy the engine's `tests/fixtures/show`, a small
   invented show, to `shows/<show>/` and put the user's answers in `show.toml`. The other
   four files are only an example: the news is made up, and the host is a placeholder.
   Say so, and build the real ones with the user (`sources.py` first, from feeds whose
   terms allow it) before the show goes live.
3. **The workflow.** Copy the engine's `templates/show.yml` to
   `.github/workflows/<show>.yml`. Change every `my-show`, `My Show` and `MY_SHOW`, the
   folder and the hour. For `COMMIT`, use the commit that the studio's other shows name, so
   that their tests can share one engine; for a first show, the newest:
   `gh api repos/ly2xxx/.vdlc-shows/commits/main --jq .sha`.
4. **Check it** as in step A, until no row fails.
5. **Open a pull request; don't put the files on the default branch yourself.** Once the
   workflow is there, the show runs every day and opens an issue and a pull request each
   time. Merging is the user's word for "go live", and it waits until the example files
   are replaced. If a push of the workflow file is refused, give the user the template
   link (`https://github.com/ly2xxx/.vdlc-shows/blob/main/templates/show.yml`) and the
   path to save it at.

## C. What only the user can do for a show

Check what you can, then list, with links, only what is missing or couldn't be checked:

- Secrets, as in step 4 of the films part (names only): `OLLAMA_API_KEY` (required), and
  for emails `MAIL_USERNAME`, `MAIL_PASSWORD` (for Gmail an app password), `MAIL_TO`, and
  `MAIL_SERVER` when it isn't Gmail.
- The Actions setting `can_approve_pull_request_reviews`, as in step 4.
- Optional variables: `<PREFIX>_LANGUAGE`, `<PREFIX>_MODEL`, `<PREFIX>_VOICE` and
  `<PREFIX>_VOICE_ZH`, with the prefix in capitals (`SAFE_MODE_MODEL`), and `OLLAMA_HOST`.

Report each show in one line: "ready", "ready, without emails", or "not ready" with what
blocks it. When one is ready, offer to start an episode with the `vdlc-github-show` skill.

# Explain a repository

A page and two short cartoon films on how a code base works: one for people who don't code, one
for a developer on the first day. This part is for **any repository the user can write to**. It
needs no studio, no `cards/` or `films/`, no `vdlc-review` environment and no `GEMINI_API_KEY`.
For somebody else's project, the user makes a fork and sets that up.

The engine is `ly2xxx/.vdlc-films`; you never change it here. The rules of the films part hold here
too: never handle a key, check before you change, say what you couldn't check.

| # | What | Who | Needed for |
| :-- | :-- | :-- | :-- |
| 1 | `.github/workflows/vdlc-explain.yml` on the default branch, from the engine's `templates/vdlc-explain.yml` | you, after the yes of step A | every run |
| 2 | The label `vdlc-explain` | you | issue-started runs |
| 3 | GitHub Actions is on (a fork starts with it off) | **the user** | every run |
| 4 | Secret `OLLAMA_API_KEY` | **the user** | the map and the words |
| 5 | "Allow GitHub Actions to create and approve pull requests" | **the user** | the pull request with the guide |

## A. Say what is sent, and get a yes ✋

`gh api repos/<repo> --jq '.visibility,.fork,.default_branch,.permissions.push'`. The default branch
may have any name. Without `push`, stop and suggest a fork.

Before you add anything, tell the user in two or three sentences: each start sends the README,
the names of the files and parts of the code to Ollama Cloud, with their key. Files that look
like secrets are skipped and values that look like keys are hidden; that catches the usual ones,
not every one.

- **Public repository**: their request to set it up is the yes, once they have been told.
- **Private or internal repository**: ask plainly whether code of this repository may go to Ollama
  Cloud, and wait for a clear yes from somebody who may decide that. Only then write
  `private-ok: true` in the caller. Without it every run refuses. Tell them also that the guide
  quotes the code, so its films and page are as private as the code.

## B. The caller and the label

```bash
gh api "repos/<repo>/contents/.github/workflows/vdlc-explain.yml" --jq .path   # there already? leave it as it is
gh api repos/ly2xxx/.vdlc-films/contents/templates/vdlc-explain.yml -H "Accept: application/vnd.github.raw" > <scratch>/vdlc-explain.yml
gh api -X PUT "repos/<repo>/contents/.github/workflows/vdlc-explain.yml" \
  -f message="Add the VDLC Explain caller" -f branch=<default branch> -f content="$(base64 -w0 < <scratch>/vdlc-explain.yml)"
gh api repos/<repo>/labels/vdlc-explain >/dev/null 2>&1 || \
  gh api repos/<repo>/labels -f name=vdlc-explain -f color=2E7D6B -f description="Start a VDLC Explain run"
```

Change nothing in the file but `private-ok`, and that only after step A. When the default branch is
protected, or the PUT is refused, open a pull request with the file; when that is refused too, give the
user the template's link (`https://github.com/ly2xxx/.vdlc-films/blob/main/templates/vdlc-explain.yml`)
and the path to save it at. A repository that lints its workflows may need the file's long lines allowed:
its owner decides that.

## C. What only the user can do, and the report

- Actions: `gh api repos/<repo>/actions/permissions --jq '.enabled,.allowed_actions'`. On a fork they are turned on
  at `https://github.com/<repo>/actions`. With `selected`, an owner has to allow `ly2xxx/.vdlc-films`.
- `OLLAMA_API_KEY`, an API key from ollama.com → Settings → Keys. Check its name with
  `gh api repos/<repo>/actions/secrets --jq '.secrets[].name'`; link:
  `https://github.com/<repo>/settings/secrets/actions`.
- The pull request setting: `gh api repos/<repo>/actions/permissions/workflow --jq .can_approve_pull_request_reviews`;
  link: `https://github.com/<repo>/settings/actions`, under "Workflow permissions".

Report in one line, "ready" or "not ready" with what blocks it, then the list of what is the user's.
When it is ready, offer to start the guide with the `vdlc-github-explain` skill.
