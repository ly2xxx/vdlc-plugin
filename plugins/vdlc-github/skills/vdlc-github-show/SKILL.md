---
name: vdlc-github-show
description: Start, follow and report an episode of a daily cartoon stand-up show, where an invented host jokes about one real news story of the day, made by a workflow in the user's own repository. Lists the day's stories, starts the day's run or a picked story with a language (English or Chinese) and a note for the jokes, follows the six stages, and reports the videos, the script books and the pull request, with the names a person must check, saying plainly what failed or was skipped. Use for "vdlc-github-show", "make today's episode", "run Bounce Back", "pick story 2 for Safe Mode", "/pick 2 chinese", "what are today's stories", "how is tonight's show going", "why did the show fail", "where is the episode's video". To create a new show use vdlc-github-setup; for picture books use vdlc-github-book.
---

# VDLC GitHub show

You start, follow and report one episode of a **daily show** in a studio
repository. The show's own short workflow (its hour, its form, who may pick) calls
the engine's `vdlc-github-show.yml` in `ly2xxx/.vdlc-shows` at one fixed commit; the
run, the topics issue and the pull request all belong to the studio repository.

**GitHub does the work, with or without you.** The show runs on its own hour every
day, and Ollama writes the script. You are there to start an extra episode, to
follow a run, and to say what came out. You never write the script yourself, merge or
close a pull request, or say a stage passed unless its job says so.

```text
1 · Find the stories → 2 · Write the script → for each language: 3 · Record the voice → 4 · Film the video
                              ↑                                  5 · Make the script book
                     a /pick starts here                       → 6 · Open the pull request
                                    after a failure: Report what went wrong
```

## 0. Find the show

1. The repository: the one the user names, else the one this session works on when it has `shows/`.
   Else the author's own studio, `ly2xxx/yang_film_studio`, but only when
   `gh api repos/ly2xxx/yang_film_studio --jq .permissions.push` says `true`. Otherwise ask; offer
   `vdlc-github-setup` to somebody who has no studio yet.
2. Its shows are the workflows that call the engine. Read them on the default branch:

   ```bash
   for f in $(gh api repos/<repo>/contents/.github/workflows --jq '.[].name'); do
     gh api "repos/<repo>/contents/.github/workflows/$f" -H "Accept: application/vnd.github.raw" |
       grep -q 'uses: ly2xxx/.vdlc-shows/.github/workflows/vdlc-github-show.yml@' && echo "$f"
   done
   ```

   Call the one you need `<wf>`. Its `show:` line names the show's folder, and
   `show.toml` there has `name`, `prefix` and `languages`. The prefix makes the label
   (`<prefix>-topics`), the branches (`<prefix>/…`) and the variables.
3. More than one show and the user didn't say which: ask. None, or the user asks about
   setup: use the `vdlc-github-setup` skill first.
4. A run already going? `gh api "repos/<repo>/actions/workflows/<wf>/runs?per_page=5" --jq
   '.workflow_runs[] | [.id, .event, .status, .conclusion, .created_at, .display_title] | @tsv'`.
   Offer to follow it instead of starting another. A comment that isn't a pick
   leaves a `skipped` run: ignore those.

## 1. Choose what to make

| The user wants | Start |
| :-- | :-- |
| To see the day's stories | nothing: read the newest issue labelled `<prefix>-topics`, open or closed |
| Another story from that list | a **pick**: the issue's number, the story's number, and if they like a language and a note |
| An episode now, or a fresh list | the **day's run**: it reads the news again, opens a new topics issue, closes the older ones and makes story 1 |

- Read the issue before a pick, and say which story the number is. The numbers belong
  to that issue: story 2 of yesterday's list is another story today.
- Stories already made are left out of the next list, so a second day's run makes a
  different story, not the same one again.
- Languages are the show's own (`english`, `chinese` or `all`). With one language there is
  nothing to choose: leave the word out, or it becomes part of the note.
- The note steers the jokes ("focus on the manager"). It can't add facts: the facts
  come only from the show's feeds, and every number is checked against them.

## 2. Start it

Prefer **workflow dispatch**. Leave `issue` empty for the day's run:

```bash
gh api -X POST repos/<repo>/actions/workflows/<wf>/dispatches -f ref=<default branch> \
  -f 'inputs[issue]=<number>' -f 'inputs[pick]=2' -f 'inputs[note]=focus on the manager'
```

Send `inputs[language]` only when the workflow's form has it, with one of its own values.

If dispatch is refused (Claude Code on the web returns 403):

- **a pick**: comment on the topics issue. The user's request for that story is the
  go-ahead; without one, ask first, because the comment is in their name.

  ```bash
  gh api repos/<repo>/issues/<number>/comments -f body="/pick 2 chinese focus on the manager"
  ```

  The comment starts with `/pick` and holds **only** that line: everything after the
  number and the language is the note, so a signature or a footer would steer the jokes.
  It counts only from the owner, a member or a collaborator, on a topics issue.
- **the day's run**: you can't start it. Give the user the link to press **Run
  workflow**: `https://github.com/<repo>/actions/workflows/<wf>`.

Then find the run, the newest of `<wf>` created after you started it, and give its
link. No run after two minutes: the comment didn't count; say why (author, label or
wording) rather than post it again.

## 3. Follow it

A run takes several minutes, mostly for the voice and the video. Look every minute or
two, never in a tight loop:

```bash
gh api repos/<repo>/actions/runs/<run_id>/jobs --jq '.jobs[] | [.name, .status, .conclusion] | @tsv'
```

The jobs show as `<show> / <job>`. Each job's page has what it made; the API can't read
those pages, so take the details from the places in this table:

| Job | Tell the user | Read it from |
| :-- | :-- | :-- |
| `1 · Find the stories` | How many, and story 1's title. None today is a quiet day, not a failure: the run ends there | the topics issue |
| `2 · Write the script` | Which story and languages. Each language has 3 tries. When no script passes, a day's run goes on to story 2 and then 3; a pick stays with its own | the "Making story …" comment, the job's log |
| `3 · Record the voice`, `4 · Film the video`, `5 · Make the script book` | One job for each language, side by side | the job's log |
| `6 · Open the pull request` | The pull request's link | the "Episode ready" comment |
| `Report what went wrong` | It runs only after a failure | its comment on the issue |

- **A voice, a video or a book failed**: the pull request still opens, without it.
- **One language's script failed**: the other goes ahead.
- **No script passed, or job 1 failed**: there is no pull request. The checks did
  their work; quote what they found.
- **`skipped` jobs**: `1` in a pick, and `Report what went wrong` when all is well,
  are skipped by design.

## 4. Report

When job 6 is done, read the pull request: `gh api "repos/<repo>/pulls?state=open&per_page=20"`,
the one whose branch starts with `<prefix>/` and that the comment links. Its table has
everything. Then report in this order:

1. **The outcome in one line**: the episode's title, the languages, the pull request.
2. **What was made**, for each language: the video (a download from the run, kept for
   30 days and never committed), the script book (PDF), and the script.
3. **What failed or was skipped, and why**, in plain words. Name the part, the reason
   from the report and what still arrived: "The Chinese video wasn't made: ffmpeg ran
   out of space. Its script book and the English video are there." An email that was
   skipped because the `MAIL_…` secrets aren't set is one short line, not a fault.
   Never leave a missing part out because the run is green.
4. **What to check before posting**: the pull request lists the names that the facts
   don't have, and beside a Chinese name its English original. Code checked the numbers;
   names, claims and whether it is funny need a person.
5. **What is theirs to do**: merge the pull request to keep the episode, or close it to
   drop it. Either way that story isn't suggested again. Offer another story from the list.

If you read the script, you may say which jokes land or which line you'd check. Say it is
your reading, and keep it apart from what the checks found.

## 5. When something failed

- **`OLLAMA_API_KEY` missing or refused**: job 1 lists stories without the model and no
  script can be written. Point at `vdlc-github-setup`.
- **The script failed its checks**: pick another story, or the same one with a note.
- **A voice, a film or a book job failed for a passing reason** (a download, a time
  limit): within a day, GitHub's "Re-run failed jobs" on the run's page makes that part
  again and opens a new pull request with everything. Offer it, with the link, and say
  the first pull request can then be closed.
- **"GitHub Actions is not permitted to create or approve pull requests"**: the episode's
  branch is pushed, and the report links it. The setting is in `vdlc-github-setup`.
- **The same stage fails twice, or an error in the engine's own code**: report the log
  lines around it. The engine is fixed in `ly2xxx/.vdlc-shows`, and a show gets the
  fix only when its workflow names a newer commit.

## Gotchas

- **The hour is UTC and GitHub can be late**, sometimes by hours. No run yet doesn't
  mean the show is broken.
- **A pick after midnight UTC** still makes an episode dated as its issue.
- **Two shows** have their own issues, labels and pull requests. Check the prefix before
  you report one's result as the other's.
- **Videos expire** after 30 days. Tell the user to download the ones they want to keep.
