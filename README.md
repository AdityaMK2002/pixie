# Pixie

**My home assistant robot**

A cute, fun robot for my home. It talks, laughs, plays games and shows things like the weather on its screen.

## Contents

1. [What it will do](#1-what-it-will-do)
2. [What it runs on](#2-what-it-runs-on)
3. [My one rule](#3-my-one-rule)
4. [Folder structure](#4-folder-structure)
5. [How I work](#5-how-i-work)
6. [Branches](#6-branches)
7. [RFCs: one per task](#7-rfcs-one-per-task)
8. [Starting a new branch](#8-starting-a-new-branch)
9. [Coding conventions](#9-coding-conventions)
10. [Commits](#10-commits)
11. [Merging](#11-merging)
12. [Secrets](#12-secrets)
13. [Where I am](#13-where-i-am)

---

## 1. What it will do

- Wake up when you call it
- Answer questions out loud
- Speak English and Telugu, even mixed in one sentence
- Show information on its screen, such as the weather
- Show feelings on its face, and laugh
- Play games
- Move its arms

## 2. What it runs on

- Raspberry Pi 5 (8 GB)
- Python
- An AI service or local model, still to be chosen
- My MacBook for building, until the Pi is set up

## 3. My one rule

I write all the code and manage git myself.

## 4. Folder structure

```
pixie/
├── README.md
├── .gitignore
├── requirements.txt        # Python packages I use
├── main.py                 # the manager: starts everything and connects the parts
├── face/                   # what the screen shows: expressions and info cards
├── ears/                   # wake word and listening
├── thinking/               # gets the answer
├── voice/                  # speaks the answer
├── movement/               # moves the motors
├── tests/                  # small checks that things still work
├── assets/                 # pictures and sounds the robot uses
└── docs/
    └── rfcs/
        ├── TEMPLATE.md     # copy this to start a new RFC
        └── <branch-folder>/
            ├── 01-<task>.md
            ├── 02-<task>.md
            └── images/
```

- Make a code folder only when you first need it. Git ignores empty folders.
- Each code folder is one job. If a file does two jobs, split it.
- Everything about planning lives in `docs/`. Everything the robot runs lives outside it.

## 5. How I work

- **No coding straight on `main`.** Every change happens on a branch.
- **Every task starts with an RFC**, a short note on what I'm doing and why.
- **Every merge gets a self-review** of the full diff.
- **Small steps.** If a branch takes more than a week, it's too big. Split it.

## 6. Branches

**Name:** `what-it-does`, all lowercase, words joined with dashes.

| Good | Not good |
|---|---|
| `face-poc` | `my-branch` |
| `wake-word` | `Wake Word` |
| `head-motors` | `fix` |

**Rules**
- One branch, one goal.
- Start every branch from an up-to-date `main`.
- Delete the branch after it's merged.
- Prefix `poc-` for experiments that may be thrown away: `poc-local-model`.

**Folder name for its RFCs:** the same as the branch name.

## 7. RFCs: one per task

RFC means "request for comments". It's a short note written **before** coding, to think the task through.

**The rule:** each task gets its own RFC. All the RFCs of a branch live together in one folder, with their pictures.

```
docs/rfcs/face-poc/
├── 01-open-window.md
├── 02-draw-happy-face.md
├── 03-switch-expressions.md
└── images/
    ├── 02-happy-sketch.png
    └── 03-expression-flow.png
```

**Rules**
- Number RFCs per branch (`01`, `02`, `03`), in the order you do them.
- File name: `NN-short-task-name.md`.
- Pictures go in the branch's `images/` folder. Start the picture's name with the RFC number.
- Link pictures with a relative path: `![happy face](images/02-happy-sketch.png)`.
- Copy [`docs/rfcs/TEMPLATE.md`](docs/rfcs/TEMPLATE.md) to start.

**Status of an RFC**

| Status | Meaning |
|---|---|
| Draft | Still being written |
| Approved | Re-read and happy with it. Now I can code |
| Done | Built and merged |
| Dropped | Decided not to do it. Keep the file, and say why |

**When to skip an RFC:** typo fixes, renaming, and changes to the README. Anything else gets one.

**Each RFC is short.** One page is plenty. If it needs more, the task is too big.

## 8. Starting a new branch

1. Go to `main` and update it:
   `git switch main` then `git pull`
2. Create the branch:
   `git switch -c what-it-does`
3. Create its RFC folder: `docs/rfcs/what-it-does/`
4. Copy `TEMPLATE.md` there as `01-<first-task>.md` and fill it in.
5. Commit the RFC: `docs: add RFC 01 for <task>`
6. Push the branch: `git push -u origin what-it-does`
7. Re-read the RFC, change its status to **Approved**, then start coding.

## 9. Coding conventions

**Names**

| Thing | Style | Example |
|---|---|---|
| Files, folders, functions, variables | `snake_case` | `draw_face`, `wake_word.py` |
| Classes | `PascalCase` | `FaceScreen` |
| Fixed values | `UPPER_CASE` | `SCREEN_WIDTH` |

- Names say what a thing is or does. `draw_face()`, not `df()`.
- Yes/no names start with `is_` or `has_`: `is_listening`.

**Layout**
- 4 spaces to indent. No tabs.
- Lines up to about 80 characters.
- Two blank lines between functions at the top level.
- Imports at the top of the file, in this order: Python's own, then installed packages, then my own. A blank line between groups.

**Writing code**
- A function does one thing. If it grows past about 30 lines, split it.
- One file has one job.
- No magic numbers. Give them a name at the top of the file.
- No copy-pasted blocks. Make a function.
- Never leave commented-out code. Git remembers it.
- Never leave debugging `print` lines in merged code.

**Comments**
- Say **why**, not **what**. The code already says what.
- Every file starts with one line saying what the file is for.
- Every function gets a one-line description.

**Python setup**
- Use a virtual environment (`.venv`). It is ignored by Git.
- Add every installed package to `requirements.txt`.
- Use a Python version that matches what runs on the Pi, **3.11 or newer**.

**Hardware code**
- Wrap motor and sensor code in its own functions, so the rest of the program runs on a laptop without the robot.
- Anything that moves a motor starts slowly. Test with the arms free and nothing near the motors.

## 10. Commits

- Small and often. One idea per commit.
- Message: `area: what changed`, in the present tense, up to about 60 characters.

| Good | Not good |
|---|---|
| `face: draw happy eyes` | `updated stuff` |
| `docs: add RFC 02 for wake word` | `changes` |
| `movement: limit neck turn to 90 degrees` | `fix` |

- Areas: `face`, `ears`, `thinking`, `voice`, `movement`, `main`, `docs`, `tests`, `repo`.
- Commit only files you meant to. Check with `git status` first.

## 11. Merging

1. Make sure your code does what the RFC says.
2. Update your branch with the latest `main`: `git pull origin main`. Fix any conflicts.
3. Run the program and the tests once more.
4. Push, then open a **pull request** on GitHub.
5. In the pull request, write: which RFC, what changed, how you tested it. Add a picture or short video if it's visual.
6. Review the diff yourself: does it match the RFC, is it easy to read, does it run?
7. **Squash and merge**, so `main` gets one clean commit per task.
8. Delete the branch. Set the RFC status to **Done** in a tiny follow-up commit.

**Never**
- Push straight to `main`.
- Use force push on `main`.

## 12. Secrets

- API keys and passwords go in a file called `.env`. It is ignored by Git.
- Never paste a key into code, an RFC, a screenshot or a commit message.
- If a key ever reaches GitHub by mistake, **delete the key at its source and make a new one**. Removing the commit isn't enough.

## 13. Where I am

Setting up the repo.
