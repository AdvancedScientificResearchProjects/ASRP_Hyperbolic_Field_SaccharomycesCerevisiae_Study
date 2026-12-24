**English | [Русский](PHONE_CHECK.ru.md)**

[← Hyperbolic Field Saccharomyces Cerevisiae Study](../README.md) · [Guide index](README.md)

<div align="center">

# Checking on a phone

</div>

How the pages behave on a narrow screen, and a short list for a person with a phone in hand (about 10 minutes). An automated check draws the pages in a browser 390 px wide; it does not replace a real phone or the GitHub app.

## What was done for phones

- **Figures.** Every generated figure has a portrait twin `NAME-mobile.en.svg` / `NAME-mobile.ru.svg`, drawn by `tools/build_visuals.py` (through `tools/mobile_visuals.py`) from the same numbers and labels. Pages show it through `<picture>` on screens up to 600 px wide; wider screens keep the original figure. Text on the twins is at least 12 px on a 390 px screen.
- **Figure descriptions.** Under each figure a folded "Figure description" block holds the figure's text equivalent (the SVG's own description).
- **Tables.** Tables that ran off the right edge became two-column tables (the other cells stacked, each with its column name) or lists. No text was removed.
- **Tools.** `python3 tools/mobile_pictures.py --check` fails when a page does not offer a twin or a description is stale; `python3 tools/mobile_audit.py` reports scrolling tables, small text in pictures and wide code blocks at 390 px (needs `markdown-it-py`, `playwright` and Chrome).

## Where to look

1. The phone's browser, github.com.
2. The GitHub app.

In each, the light and the dark theme.

## What to open

1. The root `README.md`: the longest page, nine figures.
2. `guide/RESULTS.md`: the density figure and the former five-column comparison table.
3. `guide/EVIDENCE.md`: the claimed-versus-shown figure and the former wide table, now a list.
4. `guide/STUDY.md`: the programme map, the timeline (the longest portrait figure) and the earlier milestone plan.
5. Any of them in Russian (`*.ru.md`).

## What to look at

- **Figures.** The portrait variant opens, not a shrunken desktop one. Small text reads without zooming. Nothing is cut off at the edges.
- **Tables.** None runs off the right edge of the screen.
- **Folded blocks.** The "Figure description" line opens on a tap.
- **Links.** The language switch on line 1 and the back link on line 3 of every guide page lead where they should.
- **Themes.** On the light theme the dark figures look tidy; on the dark theme they do not merge with the page.

## Known in advance

- Six code blocks still scroll sideways: the folder tree on [Navigation and structure](NAVIGATION.md) and one block each on [Data and methods](DATA.md) and [Hypotheses and design](DESIGN.md) (both languages). Code is kept verbatim.
- The bar chart taken from the density report (`chart_counts_100x.png` on [Results so far](RESULTS.md)) comes from the report's own pipeline and has no phone variant.
- Find-in-page does not find text inside a folded block until it is opened.
- The desktop figures keep their 13 px minimum text, which is about 9 px when GitHub shows them 830 px wide.

## How to report a problem

A screenshot and three facts: the page, the way of viewing (browser or app), the theme.
