# Gateway Atlas

Watercolor atlas of Philadelphia's eleven sister cities, built for the World Affairs Council of Philadelphia. Static site on GitHub Pages from `main`.

## Build (important)
- `index.html` is generated. Edit `src/template.html`, then run `python3 src/build.py` from the repo root to rebuild `index.html`. Commit both files. Editing `index.html` directly gets overwritten on the next build.
- Map shapes come from `src/geo/*.json` (Natural Earth, pre-projected). Don't regenerate them without a reason.

## Check your work
- `node --test tests/*.test.js`: every city, place and fact has a real source, and `index.html` matches the template. Run after every change.
- `python3 tests/smoke.py`: opens every city and the briefing builder in a browser at 375px and 1280px, and fails on any console error. Needs `pip install playwright && python -m playwright install chromium`.
- To look yourself, serve with `python3 -m http.server 8000`, open http://localhost:8000, click through every city tab and the briefing builder, and check the console for errors ("Refused to load" means the CSP blocked something).
- Look at 375px and 1280px widths.

## Rules
- Every fact (population, consulate, date, access detail) needs a linked source. Update "Data last verified" in the README and page when you re-check.
- Access facts for Disabled delegates (SEPTA elevators, step-free entrances) must come from the venue's or SEPTA's own page.
- SEPTA really serves some pages from `https://wwww.septa.org/` (four w's). Don't "fix" those links.
- Use identity-first language: "Disabled delegates", "Disabled leaders". Never "people with disabilities".
- The Content-Security-Policy meta tag (in `src/template.html`) allows only Google Fonts and GoatCounter. Adding an outside host means updating it.
- Keep the watercolor look: reuse the existing palette and fonts.
