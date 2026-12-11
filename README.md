# Gateway Atlas

[![Accessibility check](https://github.com/meyeringn/gateway-atlas/actions/workflows/accessibility.yml/badge.svg)](https://github.com/meyeringn/gateway-atlas/actions/workflows/accessibility.yml) [![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/meyeringn/gateway-atlas/badge)](https://scorecard.dev/viewer/?uri=github.com/meyeringn/gateway-atlas) [![License](https://img.shields.io/github/license/meyeringn/gateway-atlas)](LICENSE) [![Latest release](https://img.shields.io/github/v/release/meyeringn/gateway-atlas?label=release)](https://github.com/meyeringn/gateway-atlas/releases/latest)

**Philadelphia's eleven sister cities, painted.** A free, watercolor-style atlas of the bonds between Philadelphia and its sister cities: the history of each one, the Philadelphians and places that carry it today, and an accessibility plan for welcoming every delegate.

🌐 **Live atlas:** https://meyeringn.github.io/gateway-atlas/

**Data last verified:** November 2026

---

## Why it exists

Every international delegation that comes to Philadelphia gets briefed by someone: a host, a speaker, a citizen diplomat, a teacher. That briefing usually starts from scratch. Gateway Atlas gathers what a host needs in one place, with every fact linked to its source.

It also treats access as part of hospitality. Delegations include Disabled leaders, and a host who knows that Shofuso is not wheelchair accessible, or that Jefferson Station has elevators, can plan a day that works for everyone.

## What's inside

- **A painted map** of all eleven sister cities, with a detail map of Europe and the Mediterranean
- **A journal page for each city:** the story of the bond, consulates, metro-area population figures, places to visit, and questions for students
- **A deep page for Incheon, South Korea:** a sourced timeline from 1890 to the fall 2026 delegation
- **Welcoming every delegate:** SEPTA accessibility facts, accessible stations near the places in the atlas, and a printable host's checklist
- **A briefing builder** that turns any city page into a one-page, printable briefing for hosts or students

## Who it's for

- Hosts and program staff preparing for delegations
- Speakers and citizen diplomats meeting visitors
- Students in youth diplomacy and global scholars programs
- Anyone curious about Philadelphia's ties to the world

## Sources and accuracy

Every fact on every page links to its source, and every source was checked on November 1, 2026. Population figures are for the Philadelphia-Camden-Wilmington metro area, from the U.S. Census Bureau's American Community Survey five-year estimates, as compiled by Stacker. Where sources disagree (for example, on the year of the Tel Aviv-Yafo and Incheon ties), the page says so.

Corrections are welcome: [open an issue](https://github.com/meyeringn/gateway-atlas/issues) or email meyeringn@gmail.com.

## Accessibility

The atlas is built to WCAG 2.2 AA. The map is decorative and fully duplicated by keyboard-accessible tabs; the routes' drawing animation turns off for anyone who prefers reduced motion. See the [accessibility statement](ACCESSIBILITY.md).

## Tech

One self-contained `index.html` with plain HTML, CSS, JavaScript, and SVG filters for the watercolor effect. No framework, no account, no tracking of anything you type. Page visits are counted anonymously with GoatCounter.

The map uses [Natural Earth](https://www.naturalearthdata.com/) land outlines (public domain), pre-projected into `src/geo/`. To change content, edit `src/template.html` and run `python3 src/build.py`.

## Independence

Gateway Atlas is an independent project by [Nico Meyering](https://github.com/meyeringn). It is not affiliated with or endorsed by the World Affairs Council of Philadelphia, the City of Philadelphia, or any government or consulate named in it.

## License

[MIT](LICENSE).
