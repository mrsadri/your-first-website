# Chapter 7: Git and GitHub

Your project is finished and exists in exactly one place: a folder on your laptop. If the laptop is lost, so is the project. Nobody else can see it. And if you break something tomorrow while experimenting, there is no way back to today's working version.

This chapter solves all three problems with one tool.

## Git and GitHub are two different things

This confuses everyone at the start, so get it straight now.

**Git** is a program on your computer that records the history of a folder. Every time you tell it to, it takes a snapshot of every file and stores it, with a note from you saying what changed. You can look at any past snapshot, compare two of them, or go back to one. Git works entirely offline and has nothing to do with the internet.

**GitHub** is a website that stores copies of Git projects online. It is one of several such sites, and Git works perfectly well without it. You are using it because it is free, because it is where most of the world's open source code lives, and because it will publish your site for you in Chapter 8.

The relationship: Git is the thing that records history. GitHub is a place to keep a copy of that history where other computers can reach it.

### The words you need

- A **repository**, almost always shortened to **repo**, is a folder that Git is tracking. Your `weather-site` folder is about to become one.
- A **commit** is one snapshot, with a message describing it. This is the fundamental unit of Git. History is a chain of commits.
- **Staging** is choosing which changes go into the next commit. Git deliberately separates "I changed this file" from "I want this change in the next snapshot", so you can commit two unrelated fixes as two separate, clearly labelled commits.
- The **remote** is the copy that lives elsewhere, on GitHub. Its default name is `origin`.
- **Pushing** is sending your commits from your machine to the remote. **Pulling** is bringing changes the other way.
- A **branch** is one line of history. You will use one, called `main`.

## Installing and configuring Git

Check whether you already have it. Macs often do:

```bash
git --version
```

If you see a version number, you are set. If macOS offers to install developer tools, accept, wait for it to finish, and run the command again.

Now tell Git who you are. Every commit is stamped with a name and an email address, so Git refuses to work until it knows them:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

`--global` means these apply to every project on this machine, not just this one. Use the same email you will use for your GitHub account, so that your commits are linked to your profile there.

Set the default branch name too, which avoids a warning later:

```bash
git config --global init.defaultBranch main
```

Check that it all took:

```bash
git config --global --list
```

## Turning your folder into a repository

Make sure you are in your project folder:

```bash
cd ~/weather-site
pwd
```

Then:

```bash
git init
```

Git replies that it initialised an empty repository. What actually happened is that it created a hidden folder called `.git` inside your project, where it will keep the entire history. The dot at the start of the name is what makes it hidden. You will never need to open it, and you should never edit anything inside it, but it is worth knowing that your project's whole history lives in that one folder. Copy the project folder and you copy its history with it.

Ask Git how things stand:

```bash
git status
```

It reports that you are on branch `main`, that there are no commits yet, and that it can see three untracked files. **Untracked** means Git has noticed them but is not yet recording them.

`git status` is the most useful command in Git. Run it constantly. Whenever you are unsure what state you are in, run it, and it will tell you plainly, usually including the exact command you probably want next.

### Ignoring files you do not want

macOS scatters invisible `.DS_Store` files into folders to remember icon positions. These have nothing to do with your project and should not be in its history. Tell Git to ignore them by creating a file that lists what to skip:

```bash
touch .gitignore
```

Open it in VS Code and put this inside:

```
.DS_Store
```

A `.gitignore` file lists patterns of files Git should pretend it cannot see. On real projects it grows to include secret keys, log files and anything generated automatically. Getting into the habit now is worth it, mostly because of that word "secret": the single most common security accident in software is committing a password or key into a repository and then publishing it.

## Your first commit

Two steps, always in this order: stage, then commit.

**Stage everything:**

```bash
git add .
```

Remember that `.` means "the folder I am in". So this stages every changed file. Run `git status` again and the files are now listed in green as changes to be committed.

**Commit:**

```bash
git commit -m "Add weather site with forecast, loading and error states"
```

`-m` introduces the message. Git prints a summary: the branch, a short code identifying the commit, and how many files changed.

That short code is the commit's unique identifier, a **hash**. It is how you refer to a specific point in history later.

### On commit messages

Write the message for the person who reads it in six months, which is you. A good message says what changed and, when it is not obvious, why.

`"Fix bug"` is useless. `"Handle empty geocoding results so unknown cities show a message"` is a note from a colleague who cared.

The usual convention is to write in the imperative, as an instruction: "Add", "Fix", "Remove". It reads oddly for one sentence and makes sense once you are scrolling through a hundred of them.

See your history:

```bash
git log --oneline
```

One commit so far. That is the entire idea of Git, and everything else is elaboration on it: work, stage, commit, repeat.

## Creating a GitHub account

1. Go to `https://github.com` and choose Sign up.
2. Use the same email address you gave to `git config`.
3. Choose a username with some care. It appears in the address of everything you publish, including the site you are about to put online. `sarah-builds-things` will look better in five years than `xXcoderXx`.
4. Verify your email address. Some features, including publishing a site, will not work until you do.
5. Switch on two factor authentication when offered. GitHub requires it for most accounts anyway, and an account with your work in it is worth protecting.

### Creating the repository on GitHub

1. Click the `+` in the top right, then **New repository**.
2. **Repository name:** `weather-site`. Matching your folder name is not required, but it saves confusion.
3. **Description:** one line, such as "A simple seven day weather site built with plain HTML, CSS and JavaScript".
4. **Public.** It must be public for free publishing in Chapter 8, and there is nothing private in it.
5. **Do not** tick "Add a README file", and leave the `.gitignore` and licence dropdowns alone. Those options create a first commit on GitHub's side, which then conflicts with the commit you already made locally. You want an empty repository to push into.
6. Create repository.

You land on a page of setup instructions. The part you need is the section headed "push an existing repository from the command line". Keep the page open.

## Authentication: the Personal Access Token

Here is the step that stops more beginners than any other.

When you push to GitHub over `https`, Git asks for a username and a password. Your GitHub account password will be rejected. GitHub stopped accepting account passwords for this in 2021, because a password unlocks everything you own, while what a program needs is permission to do one specific job.

The replacement is a **Personal Access Token**, or PAT. It is a long generated string that acts as a password but with two important differences: you choose exactly what it is allowed to do, and you can destroy it at any time without touching your account.

### Creating one

1. Click your profile picture, top right, then **Settings**.
2. Scroll to the very bottom of the left sidebar and click **Developer settings**.
3. Click **Personal access tokens**, then **Tokens (classic)**.
4. Click **Generate new token**, then **Generate new token (classic)**. Confirm your password if asked.
5. **Note:** something you will recognise later, such as `macbook-git-push`. If you ever need to revoke access from one machine, this name is how you know which token to destroy.
6. **Expiration:** 90 days is a sensible choice. An indefinite token that leaks stays dangerous forever.
7. **Scopes:** tick **repo**. That is the whole first group and it covers everything you need for pushing. Tick nothing else. A token should be able to do its job and nothing more, which is a principle called least privilege and it applies far beyond GitHub.
8. Click **Generate token** at the bottom.

**The token now appears once.** GitHub will never show it to you again. If you navigate away without copying it, you cannot recover it, and you will have to delete it and generate a new one. Copy it now and paste it somewhere safe for the next few minutes. Your password manager is the right place. A note on your desktop is not.

A token is a password. Never put one in your code, never paste one into a chat or an issue, and never commit one to a repository. Automated systems scan public repositories for leaked tokens continuously, and a leaked one is typically found and abused within minutes.

### Storing it so you only type it once

macOS has a secure store for passwords, the Keychain, and Git can use it:

```bash
git config --global credential.helper osxkeychain
```

You will now be asked for the token exactly once. After that Git retrieves it from the Keychain automatically.

## Connecting and pushing

Tell Git where the remote copy lives. Use the address from your GitHub page, which is your username and repository name:

```bash
git remote add origin https://github.com/YOUR-USERNAME/weather-site.git
```

Read it as: add a remote, name it `origin`, and here is its address. Check it worked:

```bash
git remote -v
```

You should see your address listed twice, once for fetching and once for pushing.

Make sure your branch is called `main`:

```bash
git branch -M main
```

Now push:

```bash
git push -u origin main
```

Git asks for credentials.

- **Username:** your GitHub username.
- **Password:** paste the **token**, not your account password. Nothing appears as you paste. The Terminal deliberately shows nothing while you type a password, not even dots. Paste it and press Return.

Git uploads your files and prints a summary. Reload your repository page on GitHub and your three files are there, along with your commit message.

Your work now exists in two places. That is the point.

### About `-u origin main`

The `-u` sets up a permanent link between your local `main` branch and the one on GitHub. You only need it the first time. From now on, `git push` on its own is enough, because Git knows where this branch belongs.

## The everyday cycle

This is the loop you will use forever:

```bash
git status                     # see what changed
git add .                      # stage the changes
git commit -m "Describe it"    # snapshot them
git push                       # send them to GitHub
```

Try it now, so it is not new when it matters. Open `index.html`, change the paragraph under the heading, save, then run those four commands. Refresh GitHub and your change is there, with two commits in the history.

Commit often. A commit is cheap and small commits are far easier to understand and undo than one enormous one at the end of a week.

## The alternative: SSH keys

You now have a working setup, so this section is optional. Read it so you recognise what people are talking about, and come back to it when you get tired of tokens expiring.

**SSH** is a different way of proving who you are, using a **key pair** instead of a password. You generate two matching files. The **private key** stays on your computer and must never leave it. The **public key** you give to GitHub freely. Anything signed by the private key can be verified with the public one, so GitHub can confirm it is you without either side ever transmitting a secret.

The advantages: nothing expires, nothing needs pasting, and no token can be copied out of your Keychain.

The trade off: more setup, and the private key file is tied to that one machine, so each computer you work on needs its own key.

### Setting it up

Generate a key pair:

```bash
ssh-keygen -t ed25519 -C "you@example.com"
```

`ed25519` is the current recommended type. The comment at the end is just a label so you can tell keys apart later. Press Return to accept the default location, then choose a passphrase, or press Return twice for none. A passphrase protects the key if someone gets your laptop; the Keychain can remember it for you.

Start the agent that holds keys in memory, and add yours to it:

```bash
eval "$(ssh-agent -s)"
ssh-add --apple-use-keychain ~/.ssh/id_ed25519
```

Copy the **public** key to your clipboard:

```bash
pbcopy < ~/.ssh/id_ed25519.pub
```

Note the `.pub` on the end. That is the public half, the one that is safe to share. The file without `.pub` is the private key and must never be copied anywhere.

On GitHub: Settings, then **SSH and GPG keys**, then **New SSH key**. Give it a title naming the machine, paste, and save.

Test it:

```bash
ssh -T git@github.com
```

Accept the fingerprint prompt the first time. You should get a message greeting you by username and noting that GitHub does not provide shell access. That message is a success, despite how it reads.

### Switching an existing repository over

The remote address is different for SSH:

```bash
git remote set-url origin git@github.com:YOUR-USERNAME/weather-site.git
git remote -v
```

Note the shape: `git@github.com:` with a colon, not `https://` with slashes. Push again and you will not be asked for anything.

## Complete code at the end of this chapter

Your three project files are unchanged. You added one:

**`.gitignore`**

```
.DS_Store
```

And your project folder now looks like this:

```
weather-site/
├── .git/          (hidden, Git's history)
├── .gitignore
├── index.html
├── script.js
└── style.css
```

## Common mistakes

**`fatal: not a git repository (or any of the parent directories): .git`**
You are not in the project folder, or you never ran `git init`. Run `pwd` to check where you are.

**`Author identity unknown. Please tell me who you are.`**
The `git config` name and email commands were not run.

**`remote: Support for password authentication was removed on August 13, 2021.`**
You typed your account password instead of the token. Push again and paste the token at the password prompt.

**`remote: Invalid username or token. Password authentication is not supported.`**
Either the token is wrong, or it has expired, or it lacks the `repo` scope. Tokens cannot be viewed after creation, so generate a new one rather than trying to recover it.

**Git keeps using an old, wrong token and never asks again**
The Keychain saved it. Open the Keychain Access app, search for `github.com`, delete the entry, and push again to be prompted afresh.

**`error: remote origin already exists.`**
You ran `git remote add origin` twice. Use `git remote set-url origin THE-ADDRESS` to change it instead.

**`Updates were rejected because the remote contains work that you do not have locally.`**
You ticked "Add a README" when creating the repository, so GitHub has a commit you do not. The clean fix for a fresh project is `git pull origin main --allow-unrelated-histories`, then push again.

**`src refspec main does not match any`**
You have made no commits yet, so there is no `main` branch to push. Run `git add .` and `git commit -m "..."` first.

**`fatal: 'origin' does not appear to be a git repository`**
The remote address has a typo, or the repository name on GitHub does not match. Check with `git remote -v` against the address on your GitHub page.

**Nothing appears while typing your token at the password prompt**
That is intended. Terminal password prompts show nothing at all. Paste and press Return.

**`.DS_Store` shows up on GitHub anyway**
You committed it before creating `.gitignore`. Ignoring a file does not remove one already tracked. Run `git rm --cached .DS_Store`, then commit again.

**`Permission denied (publickey)` when using SSH**
The key was not added to the agent, or the public key was not added to GitHub, or you copied the private key by mistake. Only the `.pub` file goes to GitHub.

## By now you should be able to

- [ ] Explain the difference between Git and GitHub in one sentence.
- [ ] Define repository, commit, staging, remote, push and branch.
- [ ] Configure Git with your name and email, and say why it needs them.
- [ ] Turn a folder into a repository and read `git status`.
- [ ] Use `.gitignore` and explain why it matters for secrets.
- [ ] Stage, commit with a meaningful message, and view history.
- [ ] Create a GitHub account and an empty public repository.
- [ ] Explain what a Personal Access Token is and why an account password is not accepted.
- [ ] Create a token with the narrowest useful scope, and store it in the Keychain.
- [ ] Connect a local repository to a remote and push to it.
- [ ] Run the everyday cycle of status, add, commit, push without looking it up.
- [ ] Explain how SSH keys differ from tokens, and when you might prefer them.

Next: [Chapter 8, Publishing with GitHub Pages](08-publishing-with-github-pages.md)
