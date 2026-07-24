# Chapter 8: Publishing with GitHub Pages

Your files are on GitHub, but GitHub is showing them as code, not running them as a website. If you click `index.html` there you see the markup, not the page.

This chapter turns that repository into a live website with a public address. It takes about two minutes of clicking and then a few minutes of waiting.

## What publishing actually means

Recall the idea from Chapter 1: a website is just files, and a server is a computer that hands files to anyone who asks.

**GitHub Pages** is a free service that takes the files in your repository and serves them as a website. Nothing about your files changes. The same `index.html` that opens from your desktop opens from a public address, for anyone.

This works because your site is **static**: three files that never change on their own. A static site needs nothing from the server except delivery. This is why publishing is trivial and free, and why enormous numbers of real sites, including documentation, blogs and portfolios, are built exactly this way.

Your weather data is dynamic, in the sense that it changes daily. But that work happens in the visitor's browser, which calls the weather API directly. GitHub only has to hand over three files and let your JavaScript do the rest. That architecture, a static front end talking to an API, is genuinely modern and is how a great many professional applications are built.

## Switching it on

1. Go to your repository on GitHub.
2. Click **Settings**, in the row of tabs across the top of the repository. This is the repository's settings, not your account settings.
3. In the left sidebar, click **Pages**.
4. Under **Build and deployment**, find **Source** and make sure it is set to **Deploy from a branch**.
5. Under **Branch**, choose **main** from the first dropdown, and leave the folder as **/ (root)**. Root means the top level of the repository, which is where your `index.html` sits.
6. Click **Save**.

The page reloads and tells you that your site is being built. This is the moment it goes from stored files to a served website.

## Waiting, and finding your address

The first publish takes a minute or two. Later updates are usually faster.

Watch it happen if you like: click the **Actions** tab of your repository. You will see a workflow running, with a yellow dot while it works and a green tick when it succeeds. GitHub is running an automated job that copies your files onto its servers. That is all a **deployment** is.

When it finishes, return to Settings, Pages, and you will see a banner with your address. It follows a fixed pattern:

```
https://YOUR-USERNAME.github.io/weather-site/
```

Your username, then `.github.io`, then the repository name. Click it.

Your site loads. Type a city, press the button, and watch real weather arrive on a real website with a real address. Send it to someone. It works on their phone, on the other side of the world, with nothing running on your laptop.

That address is permanent. As long as the repository exists and Pages is on, it works.

> **One special case worth knowing.** If you ever name a repository exactly `YOUR-USERNAME.github.io`, it is published at `https://YOUR-USERNAME.github.io/` with no folder on the end. Each account gets one of these, and it is the usual home for a personal site or portfolio.

## Updating your live site

There is no separate publish step. Publishing is a consequence of pushing.

Try it. Open `index.html`, change the heading text, then run the cycle from Chapter 7:

```bash
git add .
git commit -m "Reword the page heading"
git push
```

Refresh your live address after a minute and the change is there.

That is the whole workflow of professional web development in miniature: edit locally, check it locally, commit, push, and the live site follows. Everything else you will ever learn about deployment is elaboration on this loop.

If the change does not appear, wait another minute and then reload the page bypassing the cache with `Command + Shift + R`. Browsers hold on to copies of files to save time, and a stale copy is by far the most common reason an update seems to have vanished.

## A few things worth knowing about your live site

**It is served over https.** Notice the padlock in the address bar. GitHub provides encryption automatically. This is not optional politeness: your page calls the weather API over `https`, and a browser will block a secure request made from an insecure page. Had your site been served over plain `http`, the weather would silently fail to load.

**Everything in the repository is public.** Not just what is displayed, but every file and the entire commit history. Anyone can read your JavaScript. This is normal and fine for this project, and it is the reason Chapter 5 chose an API that needs no key: there is nowhere in a front end project to hide a secret.

**Case sensitivity is real now.** Your Mac does not usually care whether you write `Style.css` or `style.css`. The server does. A link that worked locally can break once published purely because of a capital letter. If something loads on your machine and not on the live site, check the spelling and case of every filename.

**Paths must be relative.** Your `href="style.css"` and `src="script.js"` work because they are relative to the page. If you had written `/style.css` with a leading slash, it would mean "from the very top of the domain", which is `YOUR-USERNAME.github.io`, not your project folder, and it would break. This catches people out constantly.

## Checking it properly

Do not just glance at the home page. Do the full check:

- Open the live address in a browser you have never used for this project, or in a private window. This proves you are seeing the published version and not a cached local copy.
- Open it on your phone. Your `viewport` line from Chapter 2 and the `flex-wrap` and grid rules from Chapters 3 and 5 should make it usable on a small screen.
- Search a city with a space in the name, like New York, to confirm your encoding works.
- Search nonsense to confirm the error state appears on the live site too.
- Open the Console on the live site and confirm there are no red errors.

## Complete code at the end of this chapter

Not a line of your code changed in this chapter. Your project is exactly as it was at the end of Chapter 6, plus the `.gitignore` from Chapter 7:

```
weather-site/
├── .git/
├── .gitignore
├── index.html
├── script.js
└── style.css
```

The difference is that it now also exists at a public address.

## Common mistakes

**Your address shows a 404 page**
The most common cause by far is that your main file is not named exactly `index.html`, all lowercase, or that it is inside a subfolder while Pages is set to serve from the root. The second most common cause is impatience: the first build takes a couple of minutes.

**The page appears but is completely unstyled**
Your CSS is not being found. Check the filename case, confirm `style.css` is in the same folder as `index.html` in the repository, and make sure the `href` has no leading slash. Open the Console and look at the Network tab: a red 404 line for `style.css` tells you immediately.

**The page appears and looks right, but the button does nothing**
Same problem, for `script.js`. Check the Console for a 404 or a path error.

**Your changes are not showing up**
Three suspects in order. Did the push actually work? Check the repository on GitHub and confirm your commit is there. Has the deployment finished? Check the Actions tab. Are you looking at a cached copy? Reload with `Command + Shift + R`.

**`Mixed Content: The page at 'https://...' was loaded over HTTPS, but requested an insecure resource`**
You have written `http://` somewhere in an address. Change it to `https://`.

**The site works on your laptop but the weather never loads on the live version**
Open the Console on the live site. If the error mentions CORS, you have changed the API address. If it mentions mixed content, see above.

**Settings, Pages does not offer your branch**
You have not pushed anything yet, so there is no branch to publish. Push first.

**You want to take the site down**
Settings, Pages, set Source to None. The repository stays, the site stops being served.

## By now you should be able to

- [ ] Explain what a static site is and why it can be hosted for free.
- [ ] Switch on GitHub Pages for a repository and choose the right branch and folder.
- [ ] Predict what your published address will be.
- [ ] Update a live site by pushing a commit, with no separate publish step.
- [ ] Explain why `index.html` must be named exactly that.
- [ ] Say why filename case and relative paths matter more on a server than on your Mac.
- [ ] Explain why https matters for a page that calls an API.
- [ ] Recognise that everything in a public repository, including code and history, is visible.
- [ ] Test a published site properly, including on a phone and in a private window.

Next: [Chapter 9, Where to go next](09-where-to-go-next.md)
