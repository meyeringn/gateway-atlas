# Accessibility Statement: Gateway Atlas

I'm a Disabled civic technologist, and I build Gateway Atlas with Disabled people as the primary user, not an afterthought. This page says what has been tested, what I know still needs work, and how to tell me about a barrier.

**Live tool:** https://meyeringn.github.io/gateway-atlas/

## Target

Gateway Atlas aims to meet the **Web Content Accessibility Guidelines (WCAG) 2.2, Level AA**.

## How it's tested

- **Automated, on every change:** before a change goes live, axe-core checks each page against WCAG 2.2 A and AA rules at phone (375px) and desktop (1280px) widths. Any failure is flagged on the pull request. [See the latest results](https://github.com/meyeringn/gateway-atlas/actions/workflows/accessibility.yml).
- **Automated:** scanned with axe-core against WCAG 2.1 A and AA rules before launch, with zero issues, and weekly from then on. [See the latest results](https://github.com/meyeringn/meyeringn.github.io/actions/workflows/accessibility-check.yml).
- **Reduced motion:** the tool's single animation turns off when your device asks for reduced motion.
- **Built in:** Atkinson Hyperlegible body text, keyboard-operable tabs with arrow-key support, and printable briefings.
- **Manual review:** not yet completed. Planned: keyboard-only use, NVDA and VoiceOver screen readers, and 200% zoom on a phone-width screen.

Automated tools catch only some barriers. Until the manual review is done, please treat this tool as tested by machine, not yet by people.

## Known issues

| Issue | Who it affects | Workaround | Status |
| --- | --- | --- | --- |
| Map labels are small on phone screens. | Low vision and phone users | The city tabs below the map open the same pages, and browser zoom works on the map. | Planned |
| The hand-lettered headings use a decorative typeface. | Some readers with dyslexia or low vision | All body text uses Atkinson Hyperlegible, a typeface designed for legibility; headings are short. | By design |
| The watercolor map is decorative. | Blind users | Each city on the map is a link with a full spoken label, and all map content is repeated in the journal tabs. | By design |

## Report a barrier

If something in Gateway Atlas doesn't work for you, I want to know.

- [Open an issue](https://github.com/meyeringn/gateway-atlas/issues/new?title=Accessibility%20barrier) (requires a free GitHub account), or
- Email meyeringn@gmail.com with "Accessibility" in the subject line.

Please describe what you were trying to do, what happened, and what device, browser, or assistive technology you use. I aim to reply within 5 business days.

**Last updated:** November 2026
