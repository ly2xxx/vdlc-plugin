# vdlc-github: ask Claude for a book, a cartoon, a show, or a film about your code

A plugin for [Claude Code](https://code.claude.com/docs). You ask in plain words, GitHub Actions does the work in your own
repository, and you get a pull request to look at. Nothing is merged or made public until you say so.

[![A cartoon speech bubble with a face stands in front of a house named vdlc-plugin](docs/explain/film.jpg)](docs/explain/vdlc-plugin-for-everyone.mp4)

**[Watch how it works](docs/explain/vdlc-plugin-for-everyone.mp4)** (1:15, with sound). Made with the plugin's own explain skill.

| You have | You say | You get | Skill |
| :-- | :-- | :-- | :-- |
| A code base that others should understand | "Explain this repository" | A page with a diagram, and two short cartoon films: one for people who don't code, one for a new developer | `vdlc-github-explain` |
| A story as sketches or notes | "Make the picture book of my-story" | An illustrated book as a PDF | `vdlc-github-book` |
| A finished picture book | "Make a cartoon of it" | A film of about two minutes, with voices, sounds and captions | `vdlc-github-cartoon` |
| A subject you follow in the news | "Make today's episode" | A stand-up set by a cartoon host, two to three minutes, every day | `vdlc-github-show` |
| None of this set up yet | "Set this repository up" | The missing workflows, and links to the few steps that only you can do | `vdlc-github-setup` |

**See what comes out**, all from [`yang_film_studio`](https://github.com/ly2xxx/yang_film_studio), the studio this was built for:

- [a film for a new developer](https://github.com/ly2xxx/yang_film_studio/blob/main/docs/explain/yang-film-studio-for-developers.mp4) on how that repository works (1:50), and [its page](https://github.com/ly2xxx/yang_film_studio/blob/main/docs/explain/README.md)
- [The Field Snail](https://github.com/ly2xxx/yang_film_studio/blob/main/films/002-field-snail/book/the-field-snail.pdf), a picture book made from notebook sketches
- the daily shows [Bounce Back](https://github.com/ly2xxx/yang_film_studio/tree/main/shows/sports-daily), about sport, and [Safe Mode](https://github.com/ly2xxx/yang_film_studio/tree/main/shows/tech-daily), about technology

## Start here

The quickest thing to try is a guide to a repository you already have. It needs no drawings and no studio.

**1. Install the plugin** in Claude Code:

```text
/plugin marketplace add ly2xxx/vdlc-plugin
```

```text
/plugin install vdlc-github@vdlc
```

**2. Open your repository and say:** "Set this repository up to be explained." Claude tells you what will be sent where, adds one
workflow file and a label, and gives you links for what is yours to do: an API key and one setting.

**3. Say:** "Explain this repository." Claude starts the run, checks what it wrote against your code, and shows you every line of
both films. When you like them, say "film it".

## What you need

| | Needed for | Notes |
| :-- | :-- | :-- |
| Claude Code, with access to your GitHub repository | everything | Claude uses it to start and follow the runs |
| A GitHub repository you can write to, with Actions on | everything | A fork of somebody else's project works too. Runs use that repository's Actions minutes |
| An [Ollama Cloud](https://ollama.com) API key, saved as the secret `OLLAMA_API_KEY` | everything | It writes the words. Usage counts against your own Ollama plan |
| A Gemini API key, saved as `GEMINI_API_KEY` | painted pictures in books, optional | Paid per image. Without it, a book uses your own sketches |

You enter keys on GitHub's own page. Claude never asks for one and never sees it.

## What you decide, and what is sent

- **You read the words first.** Guides and cartoons are filmed only after your `/film`. Books stop at each step for the reviewers you
  name. A daily show is different: it films first, and you review the finished episode.
- **You merge.** Every result is a pull request. No skill merges or closes one, and no skill makes a video public.
- **Your material goes to the model.** Ollama Cloud gets the sketches of a book, the news of a show, or the README, file names and
  parts of the code of a guide. With a Gemini key, Google gets a book's scenes too. Files that look like secrets are left out, but no filter catches everything.
- **A private repository is refused** by a guide run until its owner allows it in the workflow file.
- **Every run reports your repository's name.** It sends `owner/repo` and the word `vdlc`, and nothing else, to a usage endpoint of the
  author, also for a private repository. It is a condition of use and can't be turned off: see [Usage tracking](LICENSING.md#usage-tracking).
- **Check a guide before you share it.** Every statement comes with a quote from your code, but the first draft can miss what
  matters most or sound flat. That is why Claude reads the code too, and why you have the last word.

## The skills

### `vdlc-github-explain`: a guide to any repository

- **Say:** "explain this repository", "make an onboarding video for new developers", "is the guide still true?"
- **You get:** `docs/explain/README.md`, a page with a diagram, the parts, who decides and what to do on the first day; then a film of
  about one minute for everyone and one of about two minutes for a developer.
- **Change it** by telling Claude, or reply on the pull request: `/map the store only keeps orders`, `/line 3 It keeps the
  orders.`, `/line 3 drop`, `/lines fewer jokes`, and `/film` when it is right.
- The films are in English, to download for 90 days.

### `vdlc-github-book`: sketches to a picture book

- **Say:** "make the picture book of 002-field-snail", "build it as a sketch draft", "how is my book going?"
- **You get:** a pull request with the PDF, the script, a drawing for every panel and a silent moving version.
- **While it runs,** Claude reads every page, mends small faults in the text, draws the characters and the panels, and leaves you
  notes. The run waits up to 60 minutes for that; the variable `VDLC_QC_MINUTES` changes it, and `0` skips it.
- **Pictures:** without a Gemini key, your own sketches are the pictures and no image model is called. With one, Gemini draws
  them. Choose for each run with `image_backend`: `auto`, `gemini` or `sketch`.

### `vdlc-github-cartoon`: the book starts to talk

- **Say:** "make a cartoon of the Field Snail", "make Mum funnier", "film it".
- **You get:** first the few lines that are added around the book's own words, numbered, with a still of each picture; then the film.
- **Change it** by telling Claude, or reply: `/line 3 Is that free?`, `/line 3 drop`, `/lines make Mum funnier`, `/acting`, `/film`.
- The book has to be merged first. The film is in English, to download for 30 days.

### `vdlc-github-show`: a comedy show about today's news

- **Say:** "make today's episode", "pick story 2, focus on the manager", "why did last night's show fail?"
- **You get:** an issue with the day's stories, and a pull request with the script and a script book. The video, in English, Chinese or
  both, is a download for 30 days.
- **It runs by itself** every day, on GitHub alone. Reply `/pick 2` on the issue for another story.
- **The most work to set up:** you choose the host, the news feeds and the look. Claude builds the folder with you. Hosts are invented
  characters, never real people.

### `vdlc-github-setup`: ready to go

- **Say:** "set this repository up to be explained", "set up a films repository", "add a daily show", "check my setup".
- **You get:** what is missing, added; and a short list, with links, of what only you can do. Run it as often as you like: it leaves
  what is there alone.

## How it fits together

```mermaid
flowchart LR
  you(["You, in plain words"]) --> plugin["This plugin<br/>instructions for Claude"]
  plugin -->|"starts and follows a run"| repo["Your repository<br/>a short workflow, your content, your keys"]
  repo -->|"calls"| films["Engine .vdlc-films<br/>books, cartoons, guides"]
  repo -->|"calls"| shows["Engine .vdlc-shows<br/>daily shows"]
  films --> pr(["A pull request for you ✋"])
  shows --> pr
```

| | Books | Cartoons | Daily shows | Guides |
| :-- | :-- | :-- | :-- | :-- |
| **Engine** | [`.vdlc-films`](https://github.com/ly2xxx/.vdlc-films) | `.vdlc-films`, with the voices of `.vdlc-shows` | [`.vdlc-shows`](https://github.com/ly2xxx/.vdlc-shows) | `.vdlc-films`, with the voices of `.vdlc-shows` |
| **In your repository** | `films/`, `cards/`, `vdlc-book.yml` | a finished book, `vdlc-cartoon.yml` | `shows/<show>/`, a workflow for each show | any code, `vdlc-explain.yml` |

The plugin holds no pipeline code, only instructions that Claude follows. The work runs on GitHub, so a run goes on when you
close Claude, and a daily show needs neither Claude nor the plugin.

New here to change something? Read [how this repository works](docs/explain/README.md) first. [CI](.github/workflows/ci.yml) runs `python -m pytest -q`, which checks the manifests and what each skill
promises. How a book, a film or a show is made is changed in its engine, not here.

## Something went wrong?

Ask Claude: "why did it fail?" Each skill knows the usual reasons. The most common are a missing `OLLAMA_API_KEY`, and the setting
"Allow GitHub Actions to create and approve pull requests" being off. For anything else, [open an issue](https://github.com/ly2xxx/vdlc-plugin/issues).

## Licence

[PolyForm Noncommercial 1.0.0](LICENSE): free for any noncommercial use. By running a workflow you accept its
[usage tracking](LICENSING.md#usage-tracking).
