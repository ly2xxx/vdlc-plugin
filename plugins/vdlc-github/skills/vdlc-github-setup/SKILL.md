---
name: vdlc-github-setup
description: Check that a films repository (default ly2xxx/vdlc-films) is ready for the VDLC Picture Book workflow, add what can be added (the vdlc label), and walk the user through the steps only they can do (OLLAMA_API_KEY and optional GEMINI_API_KEY secrets, the vdlc-review environment with required reviewers, and the Actions setting that lets the workflow open pull requests), with direct links. Safe to run again; it changes only what is missing. Use for "vdlc-github-setup", "set up vdlc", "check my vdlc setup", "is vdlc-films ready for a run", or when vdlc-github-book finds the workflow or a secret missing.
---

# VDLC GitHub setup

You make one films repository ready for the **VDLC Picture Book** workflow, then hand
over to the `vdlc-github-book` skill. Do what you can yourself, ask the user only for
what you can't do, and check before you change anything.

A repository is ready when it has:

| # | What | Who | Needed for |
| :-- | :-- | :-- | :-- |
| 1 | `.github/workflows/vdlc-github-book.yml`, `requirements.txt` and the `vdlc/` package on the default branch | already in `ly2xxx/vdlc-films` | every run |
| 2 | A film folder `films/<nnn-name>/` with `scenes/` (or `sources/*.jpg` photos) | the user | every run |
| 3 | The `vdlc` label | you | issue-started runs |
| 4 | Secret `OLLAMA_API_KEY` | **the user** | canvas, script, vision checks |
| 5 | Secret `GEMINI_API_KEY` (optional) | **the user** | real pictures; without it runs are free sketch drafts |
| 6 | Environment `vdlc-review` with required reviewers | **the user** | the ✋ gates to pause |
| 7 | "Allow GitHub Actions to create and approve pull requests" | **the user** | the last job to open the PR |

## Rules

- **Never handle a key.** Don't ask for one in chat or put it in a file or command.
  If the user pastes one anyway, don't repeat it, and tell them to revoke it and
  create a new one.
- **Check, then change.** Each step reads first and only adds what is missing.
- **Say what you couldn't check.** Many sessions can't read a repository's secrets,
  environments or Actions settings (the API answers 403 or 404). Report those as
  "couldn't check", with the link for the user, never as missing or present.

## 1. Find the repository and its default branch

The user names it, else `ly2xxx/vdlc-films`.
`gh api repos/<repo> --jq '.default_branch,.visibility'`. Note the visibility:
environment required reviewers need a public repository, or a paid plan for a private
one. If the repository is private on a free plan, tell the user the ✋ gates won't
pause.

## 2. Files

```bash
for p in .github/workflows/vdlc-github-book.yml requirements.txt vdlc/__main__.py; do
  gh api "repos/<repo>/contents/$p?ref=<default>" --jq .path >/dev/null 2>&1 && echo "ok $p" || echo "missing $p"
done
gh api "repos/<repo>/contents/films?ref=<default>" --jq '.[].name'
```

If the workflow or package is missing, this isn't a films repository built from
`ly2xxx/vdlc-films`. Say so and stop: copying the pipeline into another repository is
a separate job for the user to ask for.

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
- Optional variables (`https://github.com/<repo>/settings/variables/actions`):
  `VDLC_TEXT_MODEL`, `VDLC_VISION_MODEL`, `VDLC_IMAGE_MODEL`, `VDLC_MAX_IMAGES`.
  Each falls back to its default when unset.

## 5. Report

One line on readiness: "ready", "ready as sketch drafts only" (no `GEMINI_API_KEY`),
or "not ready" with what blocks it. Then the user's list from step 4. When it is
ready, offer to start a run with the `vdlc-github-book` skill.
