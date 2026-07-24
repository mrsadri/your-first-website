# Chapter 1: Setting up your computer

Before you can build anything, you need two tools and one folder. This chapter gets you all three. Nothing here is difficult, but read the explanations rather than skipping to the instructions, because the ideas in this chapter are the ground everything else stands on.

## What a website actually is

Start with the most important idea in this whole tutorial, because it is the one that surprises people most:

**A website is just files.**

Not a program you install. Not something that lives inside a special box. A website is a small set of ordinary files sitting in an ordinary folder. Your browser reads those files and draws a page based on what they say.

A normal small website has three kinds of file:

- An **HTML** file, which holds the content and the structure: this is a heading, this is a paragraph, this is a button.
- A **CSS** file, which holds the appearance: this heading is large and dark blue, this button has rounded corners.
- A **JavaScript** file, which holds the behaviour: when someone clicks this button, do this.

That is the whole model. Structure, appearance, behaviour. You are going to write one of each.

When a website is "on the internet", it means those exact same files have been copied onto a computer that is always switched on and connected, so that anyone in the world can ask that computer for them. That computer is called a **server**, which is just a name for a computer whose job is handing files to other computers when they ask. In Chapter 8 you will put your files on a free server and get an address for them.

## What a code editor is

Code is plain text. That means, in principle, you could write a website in TextEdit. In practice nobody does, because a **code editor** is a text editor that understands what you are typing. It colours your code so mistakes stand out, closes brackets for you, and shows you your project folder down the side.

You are going to use **Visual Studio Code**, usually called VS Code. It is free, made by Microsoft, and it is what a very large share of professional developers use every day.

### Installing VS Code

1. Go to `https://code.visualstudio.com` in your browser.
2. Click the big download button. The site detects that you are on a Mac and offers you the Mac version.
3. When the download finishes, you will have a file in your Downloads folder. Double click it if it does not unzip itself. You will get an application called **Visual Studio Code**.
4. Drag that application into your **Applications** folder. This matters: if you leave it in Downloads, macOS will treat it as an untrusted download every time you open it.
5. Open it. The first time, macOS may ask whether you are sure you want to open an application downloaded from the internet. Click Open.

You will see a welcome screen. Ignore it entirely for now. Close any tabs it opened.

## What the Terminal is

Here is the part that makes people nervous, so let us take it slowly.

You are used to telling your computer what to do by pointing at things: you double click a folder to open it, you drag a file to move it. That is the graphical way, and it is a layer built on top of something older and more direct.

The **Terminal** is the other way. It is a window where you type an instruction as a line of text, press Return, and the computer carries it out and tells you what happened. That is all. It is not for experts, it is not dangerous by nature, and it is not doing anything mysterious. When you type a command that means "make a folder called weather-site", it makes a folder called weather-site, exactly as if you had right clicked and chosen New Folder.

There are two reasons you cannot skip it:

1. Some tools have no buttons at all. Git, the tool you will use in Chapter 7 to save and publish your work, is one of them.
2. Typing instructions is precise and repeatable. When you get stuck and ask someone for help, "run this command" is unambiguous in a way that "click the thing in the corner" never is.

### Opening the Terminal

Press `Command + Space` to open Spotlight, type `terminal`, and press Return.

A window opens with some text and then a line ending in a `%` or a `$` sign, with a blinking cursor. That line is called the **prompt**. It is the Terminal saying "I am ready, tell me something".

It will look roughly like this:

```
yourname@MacBook-Pro ~ %
```

That means: you are logged in as `yourname`, on a machine called `MacBook-Pro`, and you are currently "in" the folder shown as `~`.

### The one concept you need: where you are

The Terminal is always **inside one folder**, and every command you type applies to that folder. This trips up every beginner exactly once, and then never again. Think of it as standing in a room. If you say "list what is here", you get the contents of the room you are standing in, not the whole house.

The `~` symbol is shorthand for your **home folder**, the one with your name on it that contains Documents, Downloads, Desktop and so on.

### Four commands, and that is genuinely all for now

Type each of these, press Return after each one, and watch what happens.

**1. Where am I?**

```bash
pwd
```

`pwd` stands for "print working directory". "Directory" is the older word for folder, and you will see it constantly. It prints the full path of the folder you are currently in, something like `/Users/yourname`.

**2. What is in here?**

```bash
ls
```

`ls` is short for "list". It prints the names of the files and folders in your current folder. You should recognise them: Desktop, Documents, Downloads, Pictures.

**3. Go somewhere else**

```bash
cd Desktop
```

`cd` stands for "change directory". This moves you into the Desktop folder. Notice that your prompt changes to show `~/Desktop`. Run `ls` again and you will see the things sitting on your desktop.

To go back up one level, to the folder that contains the one you are in:

```bash
cd ..
```

Two dots means "the folder above this one". One dot, `.`, means "the folder I am in right now". You will see both again.

**4. Make a folder**

```bash
mkdir practice
```

`mkdir` is "make directory". Run `ls` and you will see `practice` in the list. Open Finder and look: the folder is really there. Nothing magic happened. You told the computer to make a folder in plain words instead of clicking.

You can delete that practice folder from Finder in the normal way.

> **A note on typing in the Terminal:** your mouse mostly does not work there. Use the left and right arrow keys to move along a line. Press the up arrow to bring back the previous command, which saves an enormous amount of typing. Press `Tab` while typing a file or folder name and the Terminal will finish the name for you if it can, which also prevents spelling mistakes.

## Creating the project

Now make the real folder, the one you will work in for the rest of this tutorial.

Go to your home folder, make a folder for the project, and move into it:

```bash
cd ~
mkdir weather-site
cd weather-site
```

Check where you are:

```bash
pwd
```

You should see something ending in `/weather-site`.

Now create the three empty files:

```bash
touch index.html style.css script.js
```

`touch` creates an empty file if it does not exist. You listed three names separated by spaces, so it made three files at once. Confirm:

```bash
ls
```

You should see:

```
index.html	script.js	style.css
```

### Why those three names

- `index.html` is a special name. When a server is asked for a folder rather than a specific file, it hands over the file called `index.html` by default. If you name your page anything else, your published site in Chapter 8 will not appear. Use exactly this name, all lowercase.
- `style.css` and `script.js` could be called anything, but these are the conventional names for a small project, and conventions are worth following when you have no reason not to.

File extensions matter enormously. The `.html`, `.css` and `.js` at the end of each name is how everything else knows what kind of file it is dealing with.

## Opening the project in VS Code

From inside your project folder, type:

```bash
code .
```

Remember that `.` means "the folder I am in right now". So this says: open VS Code, and open this folder in it.

**If that command does not work** and you get `command not found: code`, the shortcut has not been installed yet. Fix it once and it works forever:

1. Open VS Code.
2. Press `Command + Shift + P`. A search box appears at the top. This is the Command Palette, VS Code's way of running any of its features by name.
3. Type `shell command` and choose **Shell Command: Install 'code' command in PATH**.
4. Close and reopen your Terminal window, then try `code .` again.

Alternatively, just open VS Code, choose File, Open Folder, and pick your `weather-site` folder.

Either way, you should now see VS Code with a sidebar on the left listing your three files. Click `index.html`. It opens, and it is empty. That is correct. You are about to fill it.

## Complete code at the end of this chapter

There is none yet, deliberately. What you have is a structure:

```
weather-site/
├── index.html   (empty)
├── style.css    (empty)
└── script.js    (empty)
```

## Common mistakes

**`zsh: command not found: mkdir` or similar for a command you just typed**
You have a typo, or an extra character. Commands are case sensitive and space sensitive. `Mkdir` is not `mkdir`, and `cd~` is not `cd ~`.

**`cd: no such file or directory: weather-site`**
You are not in the folder you think you are in. Run `pwd` to see where you actually are, then `ls` to see what is available to move into. The most common cause is having already moved into `weather-site` and then trying to move into it again from the inside.

**You created the folder but Finder does not show it**
You almost certainly made it somewhere other than where you were looking. Run `pwd` in the Terminal to see the true location, then use Finder's Go, Go to Folder menu and paste that path in.

**Your files are named `index.html.txt`**
This happens if you create files in TextEdit rather than with `touch` or VS Code. macOS hides extensions by default, so the file looks correctly named while actually being a text file. In Finder, open Settings, Advanced, and switch on "Show all filename extensions". Then rename the file properly. Nothing in this tutorial will work with the wrong extension.

**`code .` opens an empty VS Code window**
You ran it from the wrong folder, or you typed `code` without the dot. Check with `pwd` first, then run it again.

**The Terminal shows a `>` on a new line and will not run anything**
You have an unclosed quote mark somewhere. The Terminal is waiting for you to finish the sentence. Press `Control + C` to cancel and start the line again.

## By now you should be able to

- [ ] Explain, in one sentence, what a website is made of.
- [ ] Open VS Code and the Terminal.
- [ ] Say what folder your Terminal is currently in, and prove it with `pwd`.
- [ ] Move between folders with `cd`, and list their contents with `ls`.
- [ ] Create a folder with `mkdir` and empty files with `touch`.
- [ ] Open a project folder in VS Code and see your files in the sidebar.

Next: [Chapter 2, Your first HTML file](02-your-first-html-file.md)
