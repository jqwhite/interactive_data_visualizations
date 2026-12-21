# Interactive data visualization

I designed these seven notebooks for the University of Michigan’s Master of Applied Data Science program. Open them on Observable to explore the data yourself.

## Michigan spending in 2020

**How do you click on a district that’s too small to see?** I linked the statewide map to a close-up of Detroit, a list of regions, and a bar chart. Pick a district by name and it lights up on the map.

[![Payments by vendor county across Michigan, alongside three agencies’ expenditures. Corrections spent 82% on contract and Health and Human Services spent 90% on contract.](showcase/michigan.svg)](https://observablehq.com/@jqwhite/2020-michigan-state-budget-expenditures-by-geographic-reg)

- [**Spending by region**](https://observablehq.com/@jqwhite/2020-michigan-state-budget-expenditures-by-geographic-reg) — Click one county, then Shift-click a second to compare payments to vendors based there. Switch to state House districts and click a name in the list to start a new comparison.
- [**Spending by date and agency**](https://observablehq.com/@jqwhite/2020-michigan-state-budget-expenditures-by-agency) — Click the bar for Corrections, then Shift-click Health and Human Services. Their totals are nearly identical. How much did each spend off contract?

## Who gets a second appearance?

Marvel introduced 554 characters in 1993, its busiest year in this dataset. Of those, 145 have just one recorded appearance. Another 26 have no appearance count at all.

[![New characters by year from 1935 to 2013. DC peaks at 303 in 2006 and Marvel at 554 in 1993.](showcase/comics.svg)](https://observablehq.com/@jqwhite/new-comic-book-characters-introduced-per-year)

- [**Character debuts at DC and Marvel**](https://observablehq.com/@jqwhite/new-comic-book-characters-introduced-per-year) — DC introduced 209 characters in 1993. How many years separate the two publishers’ biggest peaks?
- [**Gender, identity, and appearances**](https://observablehq.com/@jqwhite/gender-and-comic-book-character-attributes) — Who made more appearances, Batman or Spider-Man? Hover over the rightmost point in each plot to find out.

## What happened to Bob Ross’s burnt umber?

It turns up in 12 of the 13 season-six paintings in this collection. Then it vanishes. Dark sienna makes its first appearance in season seven.

[![Nine paints over 31 seasons of The Joy of Painting. Burnt umber appears in seasons two through six and dark sienna in seasons seven through 31.](showcase/palette.svg)](https://observablehq.com/@jqwhite/bob-rosss-palette-by-show-season)

- [**The palette, season by season**](https://observablehq.com/@jqwhite/bob-rosss-palette-by-show-season) — Switch from season 06 to 07 and hover over the swatches beside each painting.
- [**Paintings grouped by similarity**](https://observablehq.com/@jqwhite/similarity-of-bob-ross-paintings-by-element) — Change *Highlight* from *At least one tree* to *At least two trees*. Of the 342 paintings with a tree, 319 give it a friend.

## One more tree, this time in New Mexico

<a href="https://observablehq.com/d/221666117d92144d"><img align="right" width="36%" src="showcase/new-mexico.jpg" alt="Detail of the radial tree with sampling dates around its edge"></a>

I adapted [Mike Bostock’s *Tree of Life*](https://observablehq.com/@mbostock/tree-of-life) to display a phylogenetic tree of SARS-CoV-2 samples sequenced in New Mexico in 2020. The data came from NCBI Virus.

[**Explore the New Mexico tree**](https://observablehq.com/d/221666117d92144d) — Hover over a date to trace the path to the root. Toggle *Show branch length* and watch which parts of the drawing change.

<br clear="both">

---

[Data, methods, and preview code](showcase/README.md) · [Source datasets](https://github.com/jqwhite/public_data) · [More of my work on GitHub](https://github.com/jqwhite)
