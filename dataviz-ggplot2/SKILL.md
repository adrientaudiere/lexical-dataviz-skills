---
name: dataviz-ggplot2
description: Draw a chart in R with ggplot2 starting from the worked example of that chart type on dataviz.adrientaudiere.com, one short script per type (bar chart, ridgeline plot, alluvial diagram, choropleth map…) with a shared sober theme, all under CC0. Use when the user asks for a ggplot2 chart of a named type, asks "how do I draw a <chart type> in R", "comment faire un diagramme en barres avec ggplot2", needs the R package that draws an unusual chart, or wants a figure in the style of the Lexique. R only.
---

# ggplot2 from the Lexique's examples
The [Lexique de la visualisation de données](https://dataviz.adrientaudiere.com/en/ggplot2-examples.html)
has one ggplot2 example per chart type: a short script on a public dataset, ending with
`theme_lex_viz()`. Start from the example instead of writing the chart from memory: the geom, the
package and the settings that matter for that type are already there. The examples are read live by
`scripts/lexviz.py` (in this skill's directory; Python 3.8+, standard library only).

## 1. Find the chart type
```bash
python3 scripts/lexviz.py search "ridgeline"          # FR or EN
python3 scripts/lexviz.py entry ridgeline-plot
```
The entry gives the id, the definition (check it is the chart the user means), the R packages that
draw it (`R:` line) and whether it has an example (`ggplot2 example:` line). No example for this
type: look at the entry it is a variant of (`Variant of:` line), or use the package named in `R:`.

## 2. Get the example and the theme
```bash
python3 scripts/lexviz.py example ridgeline-plot > example.R
curl -s https://dataviz.adrientaudiere.com/data/theme_lex_viz.R -o theme_lex_viz.R
```
```r
library(ggplot2)            # ggplot2 >= 4.0
source("theme_lex_viz.R")   # theme_lex_viz(), y_title_top(), lex_number, the palettes
source("example.R")         # builds the plot `p`, does not print it
p
```
Run the example unchanged first. If a package is missing, ask before installing it.

## 3. Adapt it to the user's data
Change the data and the mappings, keep the structure. The theme's choices, to keep unless the user
asks otherwise ([all of them, with reasons](https://dataviz.adrientaudiere.com/en/ggplot-theme.html)):
- The title says what the figure shows, not what it is; the data source goes in `caption`.
- Arrowed axes for numeric or ordered variables only, a light grid only on the axis that carries the
  values: `theme_lex_viz(grid = "x", arrows = "x")`.
- A scale that does not start at 0 takes the ")" mark: `break_not_zero = "y"`. Bars start at 0.
- Up to three categories: no legend, names written next to the data in their color (`lex_colors`).
  Four to eight: the `rattner` palette, safe for color vision deficiencies. More: color alone no
  longer works, use facets or direct labels.
- Gray by default. A color always encodes a variable.
- Quantities and ordered categories take the sequential palette `idest_seq`; values around a centre
  take `idest_div`.
- Numeric scales take `labels = lex_number` (thousands separated by a thin space), except years.
- The y-axis title reads horizontally: add `+ y_title_top()` after the theme.

Export with `ggsave()`, giving `width`, `height`, `units` and `dpi`, then **look at the image**.

## Rules
- The example code and the theme are CC0 1.0: reuse freely. The datasets are not covered: each
  example's caption names its source.
- Say which example the chart starts from, with the link to its entry.
- Keep the example's conventions for R code: native pipe `|>`, one ggplot2 component per line.
- The script cannot reach the site: read the example on the entry page
  (`https://dataviz.adrientaudiere.com/en/term/<id>.html`), or write the chart yourself and say so.
- For the design itself (is this the right chart, is it honest), this skill is not enough: pair it
  with a review skill such as `dataviz-guidelines`.
