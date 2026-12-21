# Data and methods

[Back to the seven notebooks](../README.md)

The first six Observable notebooks read their data from [jqwhite/public_data](https://github.com/jqwhite/public_data). The New Mexico notebook uses its own attachment. The previews here are static. The original notebooks contain the interactive graphics and their source code.

## Michigan

The [regional view](https://github.com/jqwhite/public_data/blob/main/visualization_2_source.json) uses Vega. It combines a [list of layers](https://github.com/jqwhite/public_data/blob/main/visualization_2_layers.json), [regional boundaries](https://github.com/jqwhite/public_data/blob/main/visualization_2_geocatalog.json), [county boundaries](https://github.com/jqwhite/public_data/blob/main/visualization_2_geocounties.json), and [vendor payments](https://github.com/jqwhite/public_data/blob/main/visualization_2_vendors.json). The preview sums payments by county using only the 4,630 rows in the county layer. Adding layers would count the same payments more than once. Vendor addresses tell us where recipients were based. They cannot tell us where the work took place.

The agency notebook uses Vega-Lite. The preview sums the payment amounts in all 361,710 [agency records](https://github.com/jqwhite/public_data/blob/main/visualization_1_data.json) by agency and contract status, then shows three of the 30 agencies on a common dollar scale. Each percentage refers to that agency’s own total. The records run from October 1, 2019, through December 8, 2020. The geographic and agency files cover different sets of payments. Neither preview estimates Michigan’s entire budget.

## DC and Marvel

The two Vega-Lite notebooks use different extracts. The [debuts file](https://github.com/jqwhite/public_data/blob/main/altair-data-fb3f5fa205f4481ca029c6794db6019c.json) contains 22,388 rows, one per character, spanning 1935–2013. The bars count rows by publisher and year. For Marvel’s 1993 cohort, the counts of one appearance and missing appearances both come from this file. A missing value says nothing about how often a character appeared.

The [attributes file](https://github.com/jqwhite/public_data/blob/main/altair-data-f4e908231f7d6da95ffee125e0b2f61b.json) contains 14,527 rows. The horizontal axis shows appearances on a logarithmic scale. Gender, alignment, and identity labels follow the source data.

## Bob Ross

The [palette file](https://github.com/jqwhite/public_data/blob/main/altair-data-724214a784ef45cf9a03eca5e57617a7.json) pairs each of 381 paintings with 18 paints. The original Vega-Lite notebook shows the recorded prevalence for each painting. The preview summarizes nine paints by season. A swatch shows the fraction of that season’s paintings with a positive prevalence for that paint. A value of 100% means the paint appears in every painting that season.

The [similarity file](https://github.com/jqwhite/public_data/blob/main/altair-data-92564b8f5512c97621de7fd999661410.json) supplies coordinates and element tags. The notebook keeps each painting in place as the selection changes. Counts use distinct image URLs because some titles recur. Both notebooks reference images from [jwilber’s Bob Ross collection](https://github.com/jwilber/Bob_Ross_Paintings).

## New Mexico

The D3 notebook adapts [Mike Bostock’s radial tree](https://observablehq.com/@mbostock/tree-of-life) to display a tree from [NCBI Virus](https://www.ncbi.nlm.nih.gov/labs/virus/). The image is the notebook’s [original Observable preview](https://static.observableusercontent.com/thumbnail/5ac0e9d3be4bb88bbbef1f9afccb41ebc249ceb35859d2ecde43deff7907abcc.jpg).

## Rebuild the previews

Clone [public_data](https://github.com/jqwhite/public_data) beside this repository. The [script](figures.py) uses Python 3.9 or later and the standard library. It reads the local data files and writes the three SVG figures in this directory. From the root of this repository, run the following commands. Skip the first if the data are already present.

```sh
git clone --depth 1 https://github.com/jqwhite/public_data.git ../public_data
python3 showcase/figures.py
```

Jamie White created the original course notebooks. ChatGPT prepared this guide and wrote the Python script for the new static previews.
