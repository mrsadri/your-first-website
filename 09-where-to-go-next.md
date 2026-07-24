# Chapter 9: Where to go next

You started with an empty folder and a slight fear of the Terminal. You now have a website on the internet that fetches live data from a weather service and behaves sensibly when things go wrong.

This chapter is about what you actually learned, what to do with the project next, and where to go from here.

## What you now know

Not "what you did". What you know, which is different and much more portable.

**How the web is put together.** Structure in HTML, appearance in CSS, behaviour in JavaScript. Three files, three concerns, connected by two lines in the head and body of a page. This model does not change as projects grow. Large applications are built from the same three ingredients with more machinery around them.

**How to make a browser do something.** Find an element, listen for an event, run a function, change the page. Every interactive thing you have ever used is that pattern repeated.

**How programs talk to each other.** A request goes out to an address with parameters, a response comes back with a status code and JSON, and you read values out of the structure. That is the same regardless of whether you are asking for weather, payments or maps. You also learned why asynchronous code exists, which is one of the genuinely hard ideas in programming, and you learned it by needing it rather than by reading about it.

**That the failure cases are the work.** The happy path took a few lines. Empty, loading and error states took as many again. That ratio is normal, and noticing it puts you ahead of a lot of people who have been writing code for longer.

**How to keep and share work.** Commit history, a remote copy, and a public address, updated by pushing. That is how software is shipped, from a weekend project to an enormous team.

## Make it yours

The best next step is not a new tutorial. It is changing this project, on your own, without instructions. You will get stuck, and getting unstuck is the skill.

In rough order of difficulty:

**Show what the weather actually is.** You are only showing temperatures. Open-Meteo can also return `weather_code` in the `daily` list, a number meaning clear, cloudy, rain, snow and so on. Add it to the `daily=` parameter, then write a function that turns the number into a word or an emoji. Documentation for the codes is on the Open-Meteo site.

**Add a unit switch.** Add `&temperature_unit=fahrenheit` to the forecast address and offer a toggle. Think about what should happen to results already on screen when the unit changes.

**Remember the last city.** Look up `localStorage`. Save the city on a successful search and load it automatically next time the page opens. This is your first taste of state that survives a reload.

**Handle ambiguous places.** There is more than one Springfield. Ask for `count=5` in the lookup and, when several come back, show them and let the visitor choose. This is a real product decision as much as a coding one.

**Rebuild the results without `innerHTML`.** As Chapter 5 warned, building HTML from text is not the safe way. Learn `document.createElement`, `textContent` and `append`, and rewrite `renderForecast` to build elements instead of strings. Do this one. It is the difference between code that works and code you would let someone else rely on.

**Add a proper loading skeleton.** Instead of a text message, show seven grey placeholder cards in the shape of the results. Watch how much faster the app feels even though nothing about the speed changed.

## What to learn next

A rough order, with reasons rather than just names.

**Finish JavaScript properly.** You met variables, functions, conditions, loops, events, promises and error handling by using them. Now learn them deliberately: arrays and their methods like `map` and `filter`, objects, and modern syntax such as template literals and destructuring, which would have made several parts of your code much shorter. The Mozilla Developer Network at `developer.mozilla.org` is the reference professionals actually use, and it is free.

**Learn CSS layout properly.** You used flexbox and grid at a beginner level. They repay real study, along with responsive design and CSS custom properties, which let you define colours once and reuse them by name.

**Learn to read documentation.** You followed instructions here. Next time, get a new API working from its own documentation with nobody explaining it. That single skill is worth more than any framework.

**Learn accessibility.** You have already touched it: real labels, `lang`, respecting reduced motion. Go further into keyboard navigation, focus, colour contrast, and how screen readers announce changing content. Your status messages, for example, are invisible to a screen reader user because nothing tells it they changed. Look up `aria-live`.

**Then, and only then, look at frameworks.** React, Vue, Svelte and others exist to manage complexity that this project does not have. They are worth learning when you feel the pain they solve, which usually arrives when you are managing many pieces of changing data at once. Learning them before the fundamentals means you will not be able to tell whether a problem is yours or the framework's.

**Learn a bit more Git.** Branching, merging, and `git revert` when you need to undo something. Branching in particular changes how you work: you can try an idea without endangering the version that works.

## When you get stuck

You will, constantly, and the difference between people who keep going and people who stop is mostly method rather than talent.

1. **Read the error message.** All of it, slowly. Beginners look away from errors. Errors are the most helpful thing on the screen, and they usually name the file and the line.
2. **Check the Console and the Network tab.** Between them they answer most questions: did my code run, did the request go out, what came back.
3. **Print things.** `console.log` before and after the suspicious line. Confirm what a value actually is instead of what you assume it is.
4. **Cut it down.** Comment out parts until it works, then add them back one at a time. The last thing you added is the problem.
5. **Search the exact error text**, with anything specific to you removed. Someone has hit it before.
6. **Explain the problem out loud** to a person, a pet or a rubber duck. Describing it in complete sentences finds the answer surprisingly often, because it forces you to state your assumptions.
7. **Then ask.** When you do, include what you expected, what happened, the exact error, and what you have already tried. You will get a better answer, faster.

## One last thing

The gap between "I have never coded" and "I have published a website that calls an API and handles its own errors" is the widest gap in this whole field, and you have crossed it.

Everything after this is variation. Bigger projects, better tools, more people, but the same loop: make something small, see what breaks, understand why, fix it, save your work, ship it.

Go and change something in your weather site. That is the next chapter, and you are writing it.

## By now you should be able to

- [ ] Describe what you built without reciting steps, in terms of the ideas involved.
- [ ] Choose a next feature and start it without a tutorial telling you how.
- [ ] Find and read official documentation for something you have not used before.
- [ ] Work through a bug methodically instead of guessing.
- [ ] Ask a good question when you are stuck.
- [ ] Explain why frameworks exist, and why you do not need one yet.

Back to the [table of contents](README.md).
