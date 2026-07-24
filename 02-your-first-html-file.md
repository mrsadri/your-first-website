# Chapter 2: Your first HTML file

In this chapter you write the content of your page and see it in a browser. By the end you will have something that looks plain and works properly, which is the right order to do things in.

## What HTML is

**HTML** stands for HyperText Markup Language. Ignore the name. What matters is the last two words: it is a **markup language**, which means it is a way of taking ordinary text and marking up which parts are what.

Imagine printing an article and going over it with a highlighter, writing in the margin: this line is the title, this block is a paragraph, this word is important, this is a picture. HTML is that, written in a form a browser can read.

You mark things up using **tags**. A tag is a word inside angle brackets. Most content sits between an opening tag and a closing tag, and the closing one has a slash:

```html
<h1>Seven Day Weather</h1>
```

This says: the text "Seven Day Weather" is a heading of level one, meaning the most important heading on the page. `h1` is the tag name, `<h1>` opens it, `</h1>` closes it, and the whole thing together is called an **element**.

The browser reads that and decides how to draw it. Left to itself it will make an `h1` big and bold, because that is a sensible default for a top level heading. In Chapter 3 you will override those defaults with your own design.

Some elements have no content and therefore no closing tag, because there is nothing to wrap around. An image or a text input is a thing, not a container. These are written as a single tag:

```html
<input type="text">
```

### Attributes

Tags can carry extra information, written inside the opening tag as `name="value"` pairs. These are called **attributes**.

```html
<input type="text" placeholder="Berlin">
```

Here `type` tells the browser what kind of input this is, and `placeholder` is the faint grey hint text shown while the box is empty. Attributes are how you configure an element.

Two attributes matter enormously later on:

- **`id`** gives an element a unique name, like a name tag. Only one element on the page may have any given id. In Chapter 4, JavaScript will use ids to find specific elements and change them.
- **`class`** labels an element as belonging to a group. Many elements can share a class. In Chapter 3, CSS will use classes to style all members of a group at once.

The rule of thumb: an `id` is "this specific one", a `class` is "one of these kinds".

### Nesting

Elements go inside other elements, and this is where structure comes from:

```html
<div class="search">
  <input type="text">
  <button>Show forecast</button>
</div>
```

A `div` is a plain box with no meaning of its own. Its whole purpose is grouping. Here it groups the input and the button so that later you can position them together as one unit.

The critical rule of nesting is that elements must close in the reverse order that they opened, like a set of brackets. `<a><b></b></a>` is correct. `<a><b></a></b>` is not, and browsers will try to guess what you meant, usually badly.

This is why **indentation** matters. Indentation has no effect whatsoever on how the page looks. It exists entirely so that you, the human, can see at a glance what is inside what. Every level of nesting gets two more spaces. Do it from the beginning and structural mistakes become visible instead of invisible.

## The skeleton every page has

Open `index.html` in VS Code and type this. Do not paste it. Type it.

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Seven Day Weather</title>
  </head>
  <body>
  </body>
</html>
```

Line by line, because every one of these is doing a job:

**`<!DOCTYPE html>`**
Tells the browser "this page uses modern HTML". It is a leftover from an era when several incompatible versions existed. It is not really a tag and it has no closing partner. It just has to be the first line, always.

**`<html lang="en">`**
The container for the entire page. The `lang` attribute states what language the content is in. This is not decoration: screen readers use it to choose the correct pronunciation, and browsers use it to offer translation.

**`<head>`**
Information *about* the page, not content *of* the page. Nothing inside `head` is drawn on screen.

**`<meta charset="UTF-8">`**
Declares the character encoding, which is the system for turning stored bytes back into letters. UTF-8 covers essentially every writing system in the world plus symbols and emoji. Leave this out and accented characters and non Latin scripts turn into garbage. Always include it.

**`<meta name="viewport" content="width=device-width, initial-scale=1.0">`**
Tells phones to treat the screen at its real width instead of pretending to be a desktop monitor and zooming out. Without this line your page is unreadably tiny on a phone. It is the single most important line for mobile.

**`<title>`**
The text shown in the browser tab and used as the default name when someone bookmarks the page. It also appears as the clickable line in search results.

**`<body>`**
Everything that is actually visible. From here on, almost all your work happens between these two tags.

## Filling in the body

Now the real content. Replace the empty `<body>` section with this:

```html
  <body>
    <main>
      <h1>Seven Day Weather</h1>
      <p>Type a city and see the temperatures for the week ahead.</p>

      <div class="search">
        <label for="city-input">City</label>
        <input id="city-input" type="text" placeholder="Berlin">
        <button id="search-button" type="button">Show forecast</button>
      </div>

      <p id="status"></p>

      <div id="results"></div>
    </main>
  </body>
```

What each piece is for:

**`<main>`**
Marks the main content of the page, as opposed to a header, sidebar or footer. You have none of those, so this is mostly a container to hold everything, but using the meaningful tag rather than a plain `div` is a good habit. It tells screen readers where the content starts, and it gives you something to set a maximum width on in Chapter 3.

**`<h1>` and `<p>`**
The title and a short line explaining what the page does. `p` is paragraph.

**`<div class="search">`**
The group holding the search controls. It has a `class` rather than an `id` because in Chapter 3 CSS will style it, and CSS conventionally works with classes.

**`<label for="city-input">`**
A label attached to the input. The `for` attribute contains the `id` of the input it belongs to. This connection is real and useful: clicking the label puts the cursor in the input, and a screen reader announces "City" when the user reaches the box. Never use a floating piece of text as a label. Use a real `label` with a real `for`.

**`<input id="city-input" type="text" placeholder="Berlin">`**
The box the visitor types into. It has an `id` because JavaScript will need to reach in and read whatever was typed. `placeholder` shows an example, which is more helpful than instructions.

**`<button id="search-button" type="button">Show forecast</button>`**
The button. Its text says what will happen when it is pressed, which is how button labels should always be written. `type="button"` says this is an ordinary button; without it, a button inside a form tries to submit that form and reload the page, which is a classic beginner surprise.

**`<p id="status"></p>`**
Deliberately empty. This is where messages like "Loading" or "City not found" will go in Chapter 6. You are reserving a place for them now.

**`<div id="results"></div>`**
Also deliberately empty. This is where the forecast will be inserted in Chapter 5. This is a very common pattern: HTML defines a container, JavaScript fills it later.

## Look at it

You can open the page directly from the Terminal. Make sure you are in your project folder, then:

```bash
open index.html
```

Your default browser opens with your page in it.

Look at the address bar. It says something like `file:///Users/yourname/weather-site/index.html`. That `file://` means the browser is reading a file directly off your disk, not from the internet. Your page is a real web page right now, it simply is not published yet. Chapters 7 and 8 fix that.

It looks bare. Times New Roman, black on white, a plain box and a grey button. That is exactly right for the end of this chapter, because you have written no appearance instructions at all. Everything you see is the browser's built in default. Chapter 3 is where you take control.

> **A useful habit:** keep the browser tab and VS Code open side by side. Whenever you change the file, save with `Command + S` and reload the browser with `Command + R`. Edit, save, reload. That loop is what building a website actually feels like.

## Complete code at the end of this chapter

**`index.html`**

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Seven Day Weather</title>
  </head>
  <body>
    <main>
      <h1>Seven Day Weather</h1>
      <p>Type a city and see the temperatures for the week ahead.</p>

      <div class="search">
        <label for="city-input">City</label>
        <input id="city-input" type="text" placeholder="Berlin">
        <button id="search-button" type="button">Show forecast</button>
      </div>

      <p id="status"></p>

      <div id="results"></div>
    </main>
  </body>
</html>
```

`style.css` and `script.js` are still empty.

## Common mistakes

**The page is blank in the browser**
You are probably looking at the wrong file, or you did not save. Check the browser's address bar ends in `/index.html`, then press `Command + S` in VS Code and reload.

**Half the page turns into visible text instead of being drawn**
You forgot to close a tag, or you missed the `>` at the end of one. The browser then treats everything after it as content. In VS Code, look for the place where the colours stop looking like the rest of the file. That is where the mistake is.

**Your text appears but not the button or input**
Check that they are inside `<body>` and not accidentally inside `<head>`. Nothing in `head` is ever drawn.

**You typed `<h1>Title<h1>` and everything below is enormous**
The closing tag needs the slash: `</h1>`. Without it you opened a second heading rather than closing the first, and the rest of the page inherited it.

**Pressing the button reloads the page and clears everything**
You left out `type="button"`, and the button is inside something the browser treats as a form. Add the attribute.

**Nothing you change in the file shows up in the browser**
Two possible causes. You did not save the file, or you are viewing a different copy of it. Confirm the path in the address bar matches the file open in VS Code.

**Accented characters or non English text show as strange symbols**
Your `<meta charset="UTF-8">` line is missing or misspelled.

## By now you should be able to

- [ ] Explain what a tag, an element, and an attribute are.
- [ ] Say what the difference is between `id` and `class`, and when to use each.
- [ ] Explain why `<head>` content is invisible.
- [ ] Write a correctly nested, correctly indented HTML structure.
- [ ] Open your own HTML file in a browser and know why the address starts with `file://`.
- [ ] Recognise that empty containers are placeholders for content that arrives later.

Next: [Chapter 3, Styling with CSS](03-styling-with-css.md)
