---
name: vdlc-github-setup
description: Check that a films content repository (default ly2xxx/yang_film_studio) is ready for the VDLC Picture Book workflow from the engine repository ly2xxx/.vdlc-films, add what can be added (the thin caller workflow and the vdlc label), and walk the user through the steps only they can do (OLLAMA_API_KEY and optional GEMINI_API_KEY secrets, the vdlc-review environment with required reviewers, and the Actions setting that lets the workflow open pull requests), with direct links. Safe to run again; it changes only what is missing. Use for "vdlc-github-setup", "set up vdlc", "check my vdlc setup", "is my film studio ready for a run", "set up a new films repo", or when vdlc-github-book finds the workflow or a secret missing.
---

# VDLC GitHub setup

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
