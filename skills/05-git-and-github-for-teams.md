# Skill 05: Git and GitHub for teams

Phase 2 · Working like an engineer. Prerequisite: [Skill 04, Accessibility and WCAG](04-accessibility-and-wcag.md), and Phase 0 Chapter 7 (Git basics). Next: [Skill 06, The command line, Node and npm](06-command-line-node-npm.md).

Phase 0 taught you Git as a safety net: commit your work, push it to GitHub, get it back if your laptop dies. That is Git for one person. This skill is Git as *collaboration* — branches, pull requests, code review, and the small set of commands for undoing things without panic — which is how every software team on earth actually works, and it is the version of Git that job postings mean.

It is also the skill people fake for longest. You can get surprisingly far pattern-matching commands you do not understand, right up until the day a push is rejected or a merge conflict appears and you have no model of what is happening. This skill is about building that model, so that when Git surprises you — and it will — you can reason your way out instead of pasting the error into a search box and hoping.

## Why this matters for a product designer

The UXPin Design System Engineer guide calls "Proficiency in Git" flatly "non-negotiable." Aggregated UX Engineer listings specify "branching, merging, pull requests, and collaborative workflows" by name. The bar is not "can you commit"; it is "can you work in a shared codebase without breaking things or stepping on teammates."

For a designer moving into a Design Engineer role, this is the skill that lets you contribute to the real product repository instead of a personal sandbox. When you can open a branch, make your change, and raise a pull request that an engineer reviews and merges, you have joined the team's actual workflow. That is often the literal moment a designer stops being "the person who hands off Figma" and becomes "the person who ships the front end" — which is the whole transition this site is about.

There is a second, quieter payoff. Because a pull request is where a team argues about what "good" looks like, being fluent in it means your taste — for spacing, for states, for the accessible version of a component — enters the codebase as review comments, not as a Slack message an engineer may or may not act on. Git fluency is how a designer's judgement becomes binding.

## What a branch actually is

Before the workflow, the model. Almost every Git confusion comes from not having this picture, so spend a minute on it.

A **commit** is a full snapshot of your project at a moment, plus a pointer to the commit that came before it. Because each commit points back to its parent, the commits form a chain, and that chain *is* your history. A commit is identified by a **hash**, the string like `a1b2c3d` you saw in Phase 0.

A **branch** is not a copy of your files, and it is not a folder. A branch is simply a *movable label pointing at one commit* — a sticky note stuck to the latest commit in a line of work. When you make a new commit, Git moves the label forward to it automatically. That is the whole mechanism. This is why creating a branch is instant and free even on a huge project: you are creating a label, not duplicating anything.

There is one more label, `HEAD`, which points at the branch you are currently on — it is Git's answer to "where am I?". When you run `git checkout main`, you are moving `HEAD` to point at `main`. Understanding that branches and `HEAD` are just pointers turns most "how did I get here" moments into something you can read off directly.

The mental model to carry: `main` is the published book. A branch is your draft chapter. You write and revise the draft freely; nothing reaches the book until an editor approves the merge.

## The problem branches solve

On a real project, many people change the same codebase at once, and the version that is live must never break. If everyone committed straight to one shared line of history, one person's half-finished work would sit on top of the working product, and a single mistake would be live immediately. That is unworkable.

Branches solve it by giving each task its own line of history. The default branch (usually `main`) holds the known-good version, and you never work directly on it. For every task — a feature, a fix, an experiment — you make a new branch, do your work there, and only merge it back into `main` once it has been reviewed. If the experiment fails, you throw the branch away and `main` never knew it existed.

## The everyday workflow

Here is the loop you will run for every piece of work. These are the commands; type them.

**1. Start from an up-to-date `main`.**

```bash
git checkout main
git pull
```

`git checkout main` switches you to the `main` branch. `git pull` downloads any changes teammates have merged since you last looked, so you branch off the current truth rather than a stale copy. Starting stale is the single most common cause of the conflicts people blame on bad luck.

**2. Create a branch for your task.**

```bash
git checkout -b add-unit-toggle
```

`checkout -b` creates a new branch and switches to it in one step. Name it for the task, in the shape your team uses — often `add-unit-toggle`, `fix/contrast-in-dark-mode`, or `masih/settings-panel`. A good branch name is a sentence fragment describing one job. You are now on your own draft; `main` is untouched.

**3. Do the work, committing as you go.**

```bash
git add .
git commit -m "Add Celsius/Fahrenheit toggle to forecast"
```

Commit in small, meaningful steps, each describing *what changed and why*. You know this from Phase 0; the only difference is that these commits land on your branch, not `main`. Aim for commits that each do one comprehensible thing — a commit is the unit a reviewer reads and the unit you will later undo, and both are easier when it is small.

**4. Push the branch to GitHub.**

```bash
git push -u origin add-unit-toggle
```

`-u origin add-unit-toggle` publishes your branch and links your local branch to it, so future `git push`es need no arguments. Your draft now exists on the server, backed up and visible, but still separate from `main`.

**5. Open a pull request.** On GitHub, your freshly pushed branch shows a "Compare & pull request" button. That is the next section.

### `fetch` and `pull` are not the same thing

`git pull` is really two commands in a coat: `git fetch`, which downloads what is on the server without touching your files, followed by a merge of those changes into your current branch. Knowing they are separable is useful. When you just want to *see* whether a teammate has pushed something without disturbing your working copy, run `git fetch` and then `git log --oneline origin/main`. `pull` is `fetch` plus "and apply it to me now."

## Keeping your branch up to date

A branch that lives for more than a few hours has a problem: `main` moves underneath it as teammates merge their work, and your branch slowly drifts out of date. If you let it drift far, the eventual merge is a large, surprising conflict. The fix is to bring `main`'s new work into your branch regularly, and there are two ways to do it. This is the one genuinely two-sided decision in everyday Git, so understand both.

**Merge `main` into your branch** ties the two histories together with a new "merge commit":

```bash
git checkout add-unit-toggle
git merge main
```

This is safe, honest, and never rewrites existing commits. The cost is that your branch's history grows little merge commits and, viewed later, is a slightly tangled record of when you synced.

**Rebase your branch onto `main`** instead lifts your commits off, updates the base to the current tip of `main`, and replays your commits on top:

```bash
git checkout add-unit-toggle
git rebase main
```

The result is a clean, straight line: your work appears to have been written *after* everything on `main`, as if you had started today. The trade-off is that rebasing *rewrites* your commits — they get new hashes — so there is one iron rule: **never rebase commits you have shared and that others may have branched from.** On your own feature branch, before anyone else builds on it, rebasing is a wonderful tidying tool. On `main`, never.

Which to use is partly taste and mostly team convention. Ask what your team does and match it. Many teams standardise on "rebase your own branch to stay current, merge via the PR" precisely to keep `main`'s history readable.

One consequence of rebasing worth flagging now: after a rebase, your local branch and its pushed copy on GitHub disagree about history, so a normal `git push` is rejected. The correct fix is a *lease-checked* force push:

```bash
git push --force-with-lease
```

`--force-with-lease` overwrites your branch on the server but refuses if someone else pushed to it in the meantime — it force-pushes without clobbering a teammate's surprise commit. Prefer it over the blunt `--force`, always.

## Pull requests and code review

A **pull request** (PR) is a proposal: "here are the changes on my branch; please review them and merge them into `main`." It is the single most important collaboration artefact in modern software, and it is where a great deal of a team's real thinking is written down.

A good PR is written to be *reviewed*, not just merged. Give it a title that says what changes, a description that says why and how, and — for anything visual — a before/after screenshot or a short screen recording. That last part plays directly to your strengths: a designer's PR that shows the states, the empty case and the focus ring is easier to approve than a wall of diff. Link the issue or ticket it addresses, and call out anything you are unsure about so reviewers look there first.

If the work is not ready for real review but you want it visible — to show progress, or to ask an early question — open it as a **draft pull request**. A draft signals "not yet, but have a look," and cannot be merged until you mark it ready.

Once opened, reviewers read the changes line by line on GitHub, leave comments, request changes, or approve. You respond by pushing more commits to the same branch; the PR updates automatically, and the conversation continues against the new version. When it is approved — and, on most teams, when automated checks pass — someone merges it, and your work becomes part of `main`. If the project auto-deploys, it becomes part of the live product minutes later.

Your first PRs will get comments. That is the system working, not you failing. Code review is how teams hold a quality bar and, for you, it is the fastest way to absorb a codebase's conventions from people who know it well.

### Reviewing someone else's PR

Review is not a spectator sport you eventually graduate into; it is half the job, and you can start on day one. As a designer you are unusually well placed to catch the things engineers miss — spacing that fights the grid, a hover state with no focus equivalent, a colour that fails contrast, a loading state that was never designed.

On GitHub, open the PR's **Files changed** tab and read the diff. Green lines are added, red are removed. Leave a comment on a specific line by clicking the `+` beside it. Three habits make your reviews welcome rather than dreaded:

- **Distinguish blocking from optional.** Prefix genuine nitpicks with "nit:" so the author knows what must change versus what is a suggestion. A wall of equally-weighted comments is exhausting to triage.
- **Use suggestions for small fixes.** GitHub lets you propose an exact replacement in a `` ```suggestion `` block; the author can accept it with one click. For a typo or a one-line tweak, this is far kinder than describing the change in prose.
- **Say what is good, and ask rather than command.** "Could this handle the empty array?" invites a fix; "this is broken" invites defensiveness. Review is a conversation between colleagues, and the tone you set is the tone you get back.

When you are done, submit the review as **Comment** (thoughts, no verdict), **Approve** (good to merge), or **Request changes** (something must change first).

## How the merge actually happens

When a PR is approved, GitHub offers up to three ways to land it, and teams pick one as policy. You should recognise all three.

- **Merge commit** keeps every commit from your branch and adds one merge commit tying the histories together. Nothing is lost; history is complete but busier.
- **Squash and merge** flattens all your branch's commits into a single commit on `main`, using the PR title as its message. This is popular because it keeps `main`'s history one-clean-commit-per-feature, regardless of how many messy "wip" and "fix typo" commits you made along the way. It means your intermediate commits do not survive on `main` — usually a feature, not a loss.
- **Rebase and merge** replays your commits individually onto `main` with no merge commit, giving a strictly linear history.

You rarely choose this yourself — the repository is configured for one — but knowing which your team uses explains why `main`'s history looks the way it does, and whether your careful intermediate commits will survive.

After the merge, clean up. Delete the branch on GitHub (there is a button right after merging), then locally:

```bash
git checkout main
git pull
git branch -d add-unit-toggle
```

## Merge conflicts

Most merges are uneventful: Git combines the changes automatically. Occasionally you get a **merge conflict**, which happens when two branches changed *the same lines* of the same file and Git cannot know which version wins, so it stops and asks you.

A conflict is a question, not an error or a disaster. Git edits the file to show both candidates:

```
<<<<<<< HEAD
color: var(--color-action);
=======
color: var(--color-primary);
>>>>>>> add-unit-toggle
```

The part above `=======` is what is currently on the branch you are merging into (`HEAD`); the part below is the incoming change. You resolve it by editing the file to the correct final text — which might be one side, the other, or a blend of both — then deleting all three marker lines (`<<<<<<<`, `=======`, `>>>>>>>`). Then:

```bash
git add the-file-you-fixed.css
git commit          # completes a merge; for a rebase, use: git rebase --continue
```

That is all a conflict is: choose the right final text, remove the markers, mark it resolved. VS Code makes it easier still — it highlights each conflict and offers "Accept Current," "Accept Incoming," and "Accept Both" buttons above the block, though you should still read the result rather than clicking blindly. Do the resolve once, deliberately, on a conflict you created on purpose, and the fear leaves for good. And if you get halfway in and want out, `git merge --abort` (or `git rebase --abort`) returns you to exactly where you started.

## Undoing things without panic

Git's real gift is that almost nothing is unrecoverable, *if* you know which undo you want. The commands below look similar and do very different things; the difference is what they touch — your working files, the staging area, or history. Learn them as a set.

**Discard changes to a file you have not committed** — throw away edits and go back to the last commit:

```bash
git restore script.js
```

**Unstage a file you added by mistake** — keep the edits, just take them out of the next commit:

```bash
git restore --staged script.js
```

**Fix the commit you just made** — wrong message, or you forgot a file. Stage the missing file first, then:

```bash
git commit --amend
```

Amend replaces the previous commit with a new one, so only amend commits you have not pushed (it rewrites history, same rule as rebase).

**Undo commits but keep the work.** `git reset` moves your branch label backwards. The flag decides what happens to the changes:

```bash
git reset --soft HEAD~1    # undo last commit, keep changes staged
git reset HEAD~1           # (mixed, the default) undo commit, keep changes unstaged
git reset --hard HEAD~1    # undo commit AND discard the changes — destructive
```

`--soft` and mixed are safe and everyday; `--hard` throws work away, so treat it with the caution its name deserves.

**Undo a commit that is already public.** You cannot quietly rewrite shared history, so instead you make a *new* commit that reverses an old one:

```bash
git revert a1b2c3d
```

`revert` is the polite, collaboration-safe undo: history stays intact, and everyone can see that commit `a1b2c3d` was deliberately backed out. It is what you reach for when a merged change turns out to be wrong.

**Set work aside without committing.** You are mid-change and need to switch branches for an urgent fix:

```bash
git stash          # tuck away all uncommitted changes, clean the working copy
git stash pop      # bring them back when you return
```

**And the ultimate safety net:** `git reflog`. Git keeps a private log of everywhere `HEAD` has been — every commit, reset, rebase and checkout — for weeks. If you think you have lost a commit, you almost certainly have not; `git reflog` shows its hash, and `git checkout` or `git reset` can bring it back. Knowing the reflog exists is what lets you experiment fearlessly.

## Forks: contributing to code you do not own

Inside a company you are given write access and work on branches in the shared repo. In open source, and sometimes across teams, you cannot push to the repository directly. The pattern there is a **fork**: your own server-side copy of someone else's repo, under your account. You push branches to your fork, then open a pull request *from your fork into the original* (the "upstream"). The review and merge flow is identical; only the ownership differs. It is worth doing once — fixing a typo in the docs of a tool you use is a genuinely useful first open-source contribution — because it demystifies the model that most of the world's public code is built on.

## A worked example

A full cycle on your own weather-site repo, including staying current with `main` and cleaning up. Every command, in order.

```bash
# 1. Start from a current main
git checkout main
git pull

# 2. Branch for the task
git checkout -b add-last-city-memory

# 3. ... edit script.js to remember the last searched city in localStorage ...
git add script.js
git commit -m "Remember last searched city using localStorage"

# 4. A teammate merged something while you worked. Stay current:
git fetch
git rebase origin/main        # replay your commit on top of the latest main

# 5. Publish (first push of this branch)
git push -u origin add-last-city-memory
```

Then, on GitHub:

1. Click **Compare & pull request**.
2. Title it "Remember last searched city." In the description, explain the change, note anything you are unsure about, and paste a screenshot of it working.
3. A reviewer comments. Say they leave a `suggestion` fixing a variable name — accept it, or push your own commit addressing the feedback. The PR updates itself.
4. Once approved, click **Squash and merge**, then confirm, then **Delete branch**.
5. Back in the terminal, clean up:

```bash
git checkout main
git pull                              # bring the merged change down locally
git branch -d add-last-city-memory    # delete the finished local branch
```

You have run the exact loop a professional runs dozens of times a week: branch, commit, stay current, push, review, merge, clean up — and `main` was never broken along the way.

## Habits that make you easy to work with

The mechanics above are learnable in an afternoon. These habits are what separate a teammate people trust with the repo from one they quietly double-check.

- **One task per branch, one idea per commit.** Small, focused branches are reviewed fast and merged safely. A branch that does five unrelated things is a branch no one wants to review.
- **Write commit messages in the imperative**, as an instruction to the codebase: "Add unit toggle," "Fix contrast in dark mode." It reads oddly for one and makes sense across a hundred.
- **Pull before you start, not just before you push.** Most conflicts are prevented by branching off a current `main`.
- **Never force-push a shared branch**, and use `--force-with-lease` even on your own.
- **When in doubt, `git status`.** It is Git's most honest command; it tells you where you are and usually the exact command you want next.

## Common mistakes

**You committed to `main` by accident.** You forgot to branch. If you have not pushed, move the commits onto a new branch (`git branch new-work`, then `git reset --hard origin/main` on `main` to rewind it). The habit that prevents it entirely is running `git checkout -b <name>` as the first thing you do on any task.

**`push` is rejected because the branch is behind.** A teammate pushed to the same branch. `git pull` (or `git pull --rebase`) to bring their work in, resolve any conflict, then push again.

**`push` is rejected after you rebased.** Expected — you rewrote history. `git push --force-with-lease`, never a bare `--force`.

**A huge, unreviewable PR.** You did five unrelated things on one branch. Split the work; keep each branch and PR focused on one task.

**You rebased a branch a teammate had already branched from**, and now their history is a mess. This is the cardinal rebase sin: never rebase shared commits. If it happens, the fix is coordination, not more Git.

**Terrified of conflicts, so you avoid branching.** Conflicts are routine and small. Practising the resolve once, deliberately, is worth more than any amount of reading.

**You think you lost a commit after a reset or rebase.** You almost certainly did not. `git reflog`, find the hash, `git checkout` it.

## Resources

- **Written — [Atlassian Git Tutorial: Using Branches](https://www.atlassian.com/git/tutorials/using-branches)**. The clearest written explanation of branching and merging, with diagrams. Chosen because it teaches the model (what a branch *is*) before the commands, which is what makes the commands stick.
- **Written — [Oh Sh*t, Git!?!](https://ohshitgit.com/)**. A short, plain-language list of "I did a bad thing, how do I fix it" recipes covering exactly the undo commands above. Chosen because it is the reference you will actually reach for in a panic, and it teaches by real accident.
- **Video — [Git & GitHub Crash Course for Beginners (2026)](https://www.youtube.com/watch?v=mAFoROnOfHs)**. Covers real workflows — branching, merging, pull requests — not just `init` and `commit`. Chosen because it demonstrates the collaborative loop end to end, which is exactly the gap between Phase 0's Git and this skill.

## Exercise

Run a full collaborative cycle on your weather-site repo, deliberately practising the parts that scare people. You can play the "teammate" yourself by making changes directly on `main`.

Acceptance criteria — you are done when:

- [ ] You created a feature branch, made at least two focused commits on it, and pushed it to GitHub.
- [ ] Between your commits, you made a change on `main` (the "teammate"), then brought it into your branch with either `git merge main` or `git rebase main`, and can say which you chose and why.
- [ ] You deliberately created and then resolved at least one merge conflict, and can explain what each marker line meant.
- [ ] You opened a pull request with a descriptive title, a description explaining the change, and a screenshot.
- [ ] You practised at least two undo commands from the "Undoing things" section (for example, `git restore` and `git revert`) and can say what each one touched.
- [ ] You merged the PR, pulled `main` locally, and deleted the merged branch.
- [ ] At no point did broken or half-finished work sit on `main`.

## By now you should be able to

- [ ] Explain what a branch and `HEAD` actually are — movable pointers, not copies.
- [ ] Explain why teams work on branches instead of committing to `main`.
- [ ] Run the branch → commit → push → PR → merge → cleanup loop from memory.
- [ ] Keep a branch current with `main`, and say when you would merge versus rebase.
- [ ] Open a clear, reviewable pull request, including a draft one.
- [ ] Review someone else's PR with line comments, suggestions and a considered verdict.
- [ ] Resolve a merge conflict without fear.
- [ ] Choose the right undo — `restore`, `reset`, `revert`, `amend`, `stash` — and know which touches your files, your staging area, or history.
- [ ] Recover apparently-lost work with `git reflog`.
- [ ] Describe the fork-and-PR model for contributing to code you do not own.

## My notes

*Fill these in by hand as you go.*

- **Date learned:**
- **What clicked:**
- **Still unclear:**
