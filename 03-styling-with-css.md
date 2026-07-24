# Chapter 3: Styling with CSS

Your page works but looks like a legal document from 1996. In this chapter you write a second file that controls appearance, and you connect it to the first one. That connection is the single most important technical step in this chapter, so it gets its own section.

## What CSS is

**CSS** stands for Cascading Style Sheets. It is a separate language, with its own rules and its own file, whose only job is describing how things should look.

The reason appearance lives in a separate file from content is worth understanding, because it is a principle you will meet again and again in software: **separate what something is from how it looks**. Your HTML says "this is a heading". Your CSS says "headings are 32 pixels and dark blue". Change your mind about the colour and you edit one line in one file, and every heading on every page changes at once. If the colour had been written inside the HTML next to each heading, you would be hunting through the whole site.

### The shape of a CSS rule

Every rule has the same three parts:

```css
h1 {
  font-size: 32px;
  color: #1c2b33;
}
```

- **`h1`** is the **selector**. It answers "which elements does this apply to?" This one means every `h1` element on the page.
- The curly braces `{ }` hold the **declaration block**, the list of changes.
- Inside, each line is a **declaration**: a **property** (`font-size`), a colon, a **value** (`32px`), and a semicolon to end the line.

The semicolon is not optional and forgetting it is the most common CSS mistake in existence. If a rule mysteriously stops working halfway down, look for a missing semicolon on the line above the point where things stopped.

### Three kinds of selector

```css
h1        { }   /* every h1 element */
.search   { }   /* every element with class="search" */
#results  { }   /* the one element with id="results" */
```

A plain word targets a tag. A dot targets a class. A hash targets an id. That is why Chapter 2 bothered to put classes and ids on things: you were labelling elements in advance so you could point at them now.

The text between `/*` and `*/` is a **comment**. The browser ignores it entirely. Comments exist for humans reading the file later, and the human most likely to read your file later is you.

### Why "cascading"

Several rules can apply to the same element at once, and they combine. If two rules set the same property to different values, the more specific selector wins, and if they are equally specific, the one written later in the file wins. That layering is the "cascading" in the name. For a file this small it will not cause you trouble, but it explains a symptom you will eventually hit: a style that refuses to apply because something more specific is overriding it.

## Connecting the two files

Here is the part everything depends on. Your HTML file does not automatically know that `style.css` exists. Files in the same folder are not connected by proximity. You have to state the connection explicitly, inside the HTML, in the `head`.

Add this one line to `index.html`, inside `<head>`, just above the `<title>` line:

```html
<link rel="stylesheet" href="style.css">
```

Read it as an instruction to the browser:

- **`link`** means "there is another file that belongs with this page".
- **`rel="stylesheet"`** describes the relationship: that other file is a stylesheet. This tells the browser what to do with it. A link can relate other kinds of file, so the browser needs to be told which kind this is.
- **`href="style.css"`** is where the file is. `href` stands for hypertext reference, which is a long way of saying "address".

The address `style.css` with nothing in front of it means "a file called style.css sitting in the same folder as this HTML file". This is called a **relative path**, because it is described relative to where the current file is. If the file were inside a subfolder called `css`, you would write `href="css/style.css"`.

What happens next is worth picturing. When someone opens your page, the browser reads `index.html` from the top. When it reaches this `link` line it pauses, goes and fetches `style.css`, reads it, and then continues, applying those styles as it draws the page. Two separate files, two separate trips, one finished page.

## Writing the stylesheet

Open `style.css` and write this.

```css
body {
  font-family: system-ui, sans-serif;
  background-color: #f2f5f7;
  color: #1c2b33;
  margin: 0;
  padding: 32px 16px;
}

main {
  max-width: 640px;
  margin: 0 auto;
}

h1 {
  font-size: 32px;
  margin: 0 0 8px;
}

.search {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  align-items: center;
  margin: 24px 0;
}

.search input {
  flex: 1 1 200px;
  padding: 10px 12px;
  font-size: 16px;
  border: 1px solid #b9c6ce;
  border-radius: 6px;
  background-color: #ffffff;
}

.search button {
  padding: 10px 16px;
  font-size: 16px;
  border: none;
  border-radius: 6px;
  background-color: #0b6b8f;
  color: #ffffff;
  cursor: pointer;
}

.search button:hover {
  background-color: #095670;
}
```

Save both files and reload the browser. The page now has a soft background, comfortable spacing, and a real button.

### What each part is doing

**`font-family: system-ui, sans-serif;`**
A list of typefaces in order of preference. `system-ui` means "whatever the operating system's own interface font is", which on a Mac is San Francisco. If that is unavailable, fall back to any sans serif font. Listing fallbacks is standard, because you cannot know what is installed on a stranger's computer.

**`background-color: #f2f5f7;`**
That six character code is a **hex colour**. It is three pairs of digits giving the amount of red, green and blue, each from `00` (none) to `ff` (maximum). So `#ffffff` is white, `#000000` is black, and `#f2f5f7` is a very pale blue grey. You will get used to reading them faster than you expect.

**`margin: 0;` and `padding: 32px 16px;`**
This is the most useful concept in CSS layout. Every element is a box, and that box has:

- **padding**, the space *inside* the box, between the edge and the content;
- **border**, the line drawn on the edge itself;
- **margin**, the space *outside* the box, pushing other elements away.

Padding is inside, margin is outside. Almost every spacing problem you will ever have comes down to using one where you meant the other.

When two values are given, as in `32px 16px`, the first applies to top and bottom, the second to left and right. Browsers add a default margin to `body`, which is why the page content otherwise sits slightly away from the edge. Setting it to `0` takes control back.

**`max-width: 640px;` and `margin: 0 auto;`**
`max-width` means "grow to fill the space available, but never get wider than this". On a wide monitor a line of text stretching the full width is genuinely hard to read, because your eye loses its place returning to the start of the next line. `margin: 0 auto` then centres the block: zero margin top and bottom, and `auto` left and right, which tells the browser to split the leftover space equally on both sides.

Together these two lines give you a readable column that still works on a phone. That is responsive design in its simplest honest form.

**`display: flex;`**
By default, a `div` stacks its children vertically, one per line. `display: flex` switches it to a mode where children sit in a row, and gives you tools for arranging them. `gap: 8px` puts space between them without you having to add margins to each. `align-items: center` lines them up on their vertical centres so the label, box and button do not look ragged. `flex-wrap: wrap` allows them to drop onto a second line when there is not enough width, which is what saves this layout on a narrow phone.

**`flex: 1 1 200px;` on the input**
Roughly: this element would like to be 200 pixels wide, but it is allowed to grow to take up spare space and to shrink if space is tight. It is why the text box expands to fill the row while the button stays its natural size.

**`.search input`**
Two selectors separated by a space means "an input that is somewhere inside an element with class search". This is a **descendant selector**, and it lets you style things by where they are rather than labelling every single one.

**`border-radius: 6px;`**
Rounds the corners. Small values look considered, large values look playful. This is a taste decision, not a technical one.

**`cursor: pointer;`**
Changes the mouse pointer to the little hand when hovering the button. Browsers do this automatically for links but not for buttons, so you add it yourself. It is a small signal that says "this is clickable", and leaving it out makes a page feel subtly dead.

**`.search button:hover`**
The `:hover` part is a **pseudo class**, an extra condition on the selector. This rule means "a button inside `.search`, but only while the mouse is over it". Give people visible feedback when they point at something interactive. It costs one rule and it makes an interface feel responsive.

## Complete code at the end of this chapter

**`index.html`**

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link rel="stylesheet" href="style.css">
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

**`style.css`**

```css
body {
  font-family: system-ui, sans-serif;
  background-color: #f2f5f7;
  color: #1c2b33;
  margin: 0;
  padding: 32px 16px;
}

main {
  max-width: 640px;
  margin: 0 auto;
}

h1 {
  font-size: 32px;
  margin: 0 0 8px;
}

.search {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  align-items: center;
  margin: 24px 0;
}

.search input {
  flex: 1 1 200px;
  padding: 10px 12px;
  font-size: 16px;
  border: 1px solid #b9c6ce;
  border-radius: 6px;
  background-color: #ffffff;
}

.search button {
  padding: 10px 16px;
  font-size: 16px;
  border: none;
  border-radius: 6px;
  background-color: #0b6b8f;
  color: #ffffff;
  cursor: pointer;
}

.search button:hover {
  background-color: #095670;
}
```

`script.js` is still empty.

## Common mistakes

**Nothing changed at all after adding the CSS**
Work through these in order. Is the `link` line inside `<head>`? Is the filename spelled exactly `style.css`, matching the real file including case? Are the HTML file and the CSS file in the same folder? Did you save both files? Did you reload the browser? In practice it is almost always a spelling mismatch or an unsaved file.

**Some styles apply and then everything below stops working**
A missing semicolon or an unclosed brace. CSS does not report errors; it silently ignores what it cannot parse and carries on. Scroll up from the first rule that stopped working and check the punctuation on every line above it.

**`background: #f2f5f7` written without the `#`**
A hex colour needs the hash. Without it the value is meaningless and the declaration is discarded silently.

**The page looks correct on your Mac but enormous on your phone**
Your `<meta name="viewport">` line from Chapter 2 is missing.

**Everything is crammed against the left edge**
You styled `body` but forgot the `main` rule with `max-width` and `margin: 0 auto`.

**You changed a colour and it did not take effect**
Another rule later in the file, or with a more specific selector, is overriding it. Right click the element in your browser and choose Inspect. The panel that opens shows every rule affecting that element, with overridden ones crossed out. This tool will save you hours over the coming years; get familiar with it now.

## By now you should be able to

- [ ] Explain why appearance lives in a separate file from content.
- [ ] Write a CSS rule and name its three parts.
- [ ] Choose between a tag, class and id selector.
- [ ] Explain exactly what `<link rel="stylesheet" href="style.css">` does and why it is required.
- [ ] Describe the difference between padding and margin.
- [ ] Centre a column of content and cap its width.
- [ ] Put elements in a row using flex, with spacing between them.
- [ ] Open your browser's Inspect panel and see which rules apply to an element.

Next: [Chapter 4, Adding JavaScript](04-adding-javascript.md)
