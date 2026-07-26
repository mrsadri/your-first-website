#!/usr/bin/env python3
"""Authoring-time page shell generator for Becoming a Design Engineer.

Why this exists instead of a runtime `fetch()` include: every page must
still open by double-clicking the file (see ARCHITECTURE.md). A client-side
include that fetches sidebar.html would be blocked by CORS under the
file:// origin in Chrome and Firefox, silently breaking navigation for
anyone not running a local server. So the "authored once" shell (head,
sidebar, header, footer) lives ONLY in this script, and this script stamps
it into every plain .html file that actually ships. There is still no
runtime dependency, no bundler, and no server-side build step: you run
this by hand after editing a page's content or the nav data below, and the
committed .html files are what GitHub Pages serves, unchanged.

Usage:
    python3 scripts/build_site.py            # rewrite every registered page
    python3 scripts/build_site.py --check     # report diffs, change nothing

Adding a page: write its <main id="content">...</main> markup (or copy an
existing page's), add one line to PAGES below, then run this script.
"""

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# ---------------------------------------------------------------------------
# Navigation data — the single source of truth for the sidebar. Edit here,
# never in a page file.
# ---------------------------------------------------------------------------

SITE_LINKS = [
    ("index.html", "Home", "home"),
    ("about.html", "About", "about"),
    ("curriculum.html", "Curriculum", "curriculum"),
]

CHAPTERS = [
    ("phase-0.html", "Overview", "phase-0"),
    ("01-setting-up-your-computer.html", "1.", "Setting up your computer", "ch-01"),
    ("02-your-first-html-file.html", "2.", "Your first HTML file", "ch-02"),
    ("03-styling-with-css.html", "3.", "Styling with CSS", "ch-03"),
    ("04-adding-javascript.html", "4.", "Adding JavaScript", "ch-04"),
    ("05-talking-to-an-api.html", "5.", "Talking to an API", "ch-05"),
    ("06-loading-and-error-states.html", "6.", "Loading and error states", "ch-06"),
    ("07-git-and-github.html", "7.", "Git and GitHub", "ch-07"),
    ("08-publishing-with-github-pages.html", "8.", "Publishing with GitHub Pages", "ch-08"),
    ("09-where-to-go-next.html", "9.", "Where to go next", "ch-09"),
]

PHASES = [
    {
        "num": 1,
        "title": "Phase 1 · Front-end foundations",
        "skills": [
            ("skills/01-modern-javascript.html", "1.", "Modern JavaScript (ES6+)", "skill-01"),
            ("skills/02-modern-css-layout.html", "2.", "Modern CSS: Flexbox, Grid and responsive layout", "skill-02"),
            ("skills/03-css-variables-and-tokens.html", "3.", "CSS custom properties and design tokens", "skill-03"),
            ("skills/04-accessibility-and-wcag.html", "4.", "Accessibility and WCAG in practice", "skill-04"),
        ],
    },
    {
        "num": 2,
        "title": "Phase 2 · Working like an engineer",
        "skills": [
            ("skills/05-git-and-github-for-teams.html", "5.", "Git and GitHub for teams", "skill-05"),
            ("skills/06-command-line-node-npm.html", "6.", "The command line, Node and npm", "skill-06"),
            ("skills/07-typescript-fundamentals.html", "7.", "TypeScript fundamentals", "skill-07"),
        ],
    },
    {
        "num": 3,
        "title": "Phase 3 · Building with React",
        "skills": [
            ("skills/08-react-fundamentals.html", "8.", "Thinking in components, and React fundamentals", "skill-08"),
            ("skills/09-react-state-and-hooks.html", "9.", "State and interactivity with hooks", "skill-09"),
            ("skills/10-fetching-data-in-react.html", "10.", "Fetching data in React", "skill-10"),
            ("skills/11-react-with-typescript.html", "11.", "React with TypeScript", "skill-11"),
        ],
    },
    {
        "num": 4,
        "title": "Phase 4 · Design systems & craft",
        "skills": [
            ("skills/12-design-tokens-figma-to-code.html", "12.", "Design tokens end to end: Figma Variables to code", "skill-12"),
            ("skills/13-component-library-storybook.html", "13.", "Component libraries with Storybook", "skill-13"),
            ("skills/14-motion-and-microinteractions.html", "14.", "Motion and micro-interactions", "skill-14"),
            ("skills/15-testing-components.html", "15.", "Testing components and accessibility", "skill-15"),
        ],
    },
    {
        "num": 5,
        "title": "Phase 5 · Shipping",
        "skills": [
            ("skills/16-nextjs-and-vercel.html", "16.", "Next.js and deploying on Vercel", "skill-16"),
            ("skills/17-performance-web-vitals.html", "17.", "Performance and Core Web Vitals", "skill-17"),
            ("skills/18-ai-assisted-prototyping.html", "18.", "AI-assisted prototyping and coding", "skill-18"),
        ],
    },
]

MORE_LINKS = [
    ("journal/index.html", "Journal", "journal-index", False),
    ("jobs.html", "Job listings", "jobs", True),
]

# filepath -> current_key, for every page this script rewrites.
PAGES = {
    "index.html": "home",
    "about.html": "about",
    "curriculum.html": "curriculum",
    "phase-0.html": "phase-0",
    "jobs.html": "jobs",
    "404.html": None,
    "journal/index.html": "journal-index",
    "journal/2026-W31-first-react-component.html": "journal-index",
}
for _file, _num, _label, _key in CHAPTERS[1:]:
    PAGES[_file] = _key
for _phase in PHASES:
    for _file, _num, _label, _key in _phase["skills"]:
        PAGES[_file] = _key


def esc_attr(text):
    return text.replace('"', "&quot;")


def render_chapter_link(prefix, href, label, key, current_key, number=None):
    is_current = key == current_key
    attrs = f' href="{prefix}{href}"'
    if is_current:
        attrs += ' aria-current="page"'
    inner = f'<span class="chapter-number">{number}</span> {label}' if number else label
    return f"        <li><a{attrs}>{inner}</a></li>\n"


def render_phase0_block(prefix, current_key):
    is_current_group = current_key in {c[3] for c in CHAPTERS[1:]}
    if not is_current_group:
        return f'          <li><a href="{prefix}phase-0.html" class="nav-phase-link">Phase 0 · The on-ramp</a></li>\n'
    lines = [
        '          <li class="nav-phase-group">\n',
        '            <details class="nav-phase-details" open data-current-phase>\n',
        '              <summary class="nav-phase-summary">Phase 0 · The on-ramp</summary>\n',
        '              <ol class="chapter-list chapter-list-nested">\n',
    ]
    href, label, key = CHAPTERS[0]
    lines.append(render_chapter_link(prefix, href, label, key, current_key))
    for href, num, label, key in CHAPTERS[1:]:
        lines.append(render_chapter_link(prefix, href, label, key, current_key, num))
    lines.append("              </ol>\n            </details>\n          </li>\n")
    return "".join(lines)


def render_phase_block(prefix, phase, current_key):
    keys = {s[3] for s in phase["skills"]}
    is_current = current_key in keys
    open_attr = " open data-current-phase" if is_current else ""
    lines = [
        '          <li class="nav-phase-group">\n',
        f'            <details class="nav-phase-details"{open_attr}>\n',
        f'              <summary class="nav-phase-summary">{phase["title"]}</summary>\n',
        '              <ol class="chapter-list chapter-list-nested">\n',
        f'        <li><a href="{prefix}curriculum.html#phase-{phase["num"]}">Why this phase</a></li>\n',
    ]
    for href, num, label, key in phase["skills"]:
        lines.append(render_chapter_link(prefix, href, label, key, current_key, num))
    lines.append("              </ol>\n            </details>\n          </li>\n")
    return "".join(lines)


def render_sidebar(prefix, current_key):
    out = []
    out.append(f'      <a class="site-title" href="{prefix}index.html">Becoming a Design Engineer</a>\n')
    out.append('      <nav aria-label="Site">\n')
    out.append('        <p class="nav-section" id="nav-site">Site</p>\n')
    out.append('        <ol class="chapter-list" aria-labelledby="nav-site">\n')
    for href, label, key in SITE_LINKS:
        cur = ' aria-current="page"' if key == current_key else ""
        out.append(f'        <li><a href="{prefix}{href}"{cur}>{label}</a></li>\n')
    out.append("        </ol>\n")
    out.append('        <p class="nav-section" id="nav-learn">Learn</p>\n')
    out.append('        <ol class="chapter-list chapter-list-phases" aria-labelledby="nav-learn">\n')
    out.append(render_phase0_block(prefix, current_key))
    for phase in PHASES:
        out.append(render_phase_block(prefix, phase, current_key))
    out.append("        </ol>\n")
    out.append('        <p class="nav-section" id="nav-more">More</p>\n')
    out.append('        <ol class="chapter-list" aria-labelledby="nav-more">\n')
    for href, label, key, planned in MORE_LINKS:
        cur = ' aria-current="page"' if key == current_key else ""
        cls = ' class="nav-link-planned"' if planned else ""
        badge = ' <span class="nav-badge">planned</span>' if planned else ""
        out.append(f'        <li><a href="{prefix}{href}"{cls}{cur}>{label}{badge}</a></li>\n')
    out.append("        </ol>\n")
    out.append("      </nav>\n")
    return "".join(out)


SHELL = """<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <script>(function(){{try{{var t=localStorage.getItem("bde-theme");if(t==="dark"||t==="light"){{document.documentElement.setAttribute("data-theme",t);}}}}catch(e){{}}}})();</script>
    <link rel="stylesheet" href="{prefix}assets/style.css">
    <title>{title}</title>
  </head>
  <body>
    <a class="skip-link" href="#content">Skip to content</a>
    <header class="site-header">
      <button type="button" id="theme-toggle" class="theme-toggle" aria-pressed="false">Dark mode</button>
    </header>
    <div class="layout">
      <details class="sidebar" open>
        <summary class="sidebar-summary">Menu</summary>
{sidebar}      </details>
      <main id="content">{content}</main>
    </div>
    <script src="{prefix}assets/copy.js"></script>
    <script src="{prefix}assets/theme.js"></script>
    <script src="{prefix}assets/nav.js"></script>
  </body>
</html>
"""

TITLE_RE = re.compile(r"<title>(.*?)</title>", re.DOTALL)
MAIN_RE = re.compile(r'<main id="content">(.*?)</main>', re.DOTALL)


def build_page(relpath, current_key, check_only):
    path = ROOT / relpath
    source = path.read_text(encoding="utf-8")

    title_match = TITLE_RE.search(source)
    main_match = MAIN_RE.search(source)
    if not title_match or not main_match:
        print(f"SKIP (no <title> or <main id=\"content\">): {relpath}")
        return False

    title = title_match.group(1)
    content = main_match.group(1)

    depth = len(Path(relpath).parts) - 1
    prefix = "../" * depth

    sidebar = render_sidebar(prefix, current_key)
    new_html = SHELL.format(prefix=prefix, title=title, sidebar=sidebar, content=content)

    if new_html == source:
        return False

    if check_only:
        print(f"WOULD CHANGE: {relpath}")
        return True

    path.write_text(new_html, encoding="utf-8")
    print(f"wrote {relpath}")
    return True


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="report changes without writing")
    args = parser.parse_args()

    changed = 0
    for relpath, current_key in PAGES.items():
        if build_page(relpath, current_key, args.check):
            changed += 1

    print(f"\n{changed} of {len(PAGES)} page(s) {'need changes' if args.check else 'updated'}.")
    if args.check and changed:
        sys.exit(1)


if __name__ == "__main__":
    main()
