---
name: dataviz-anatomy
description: Take an existing chart, map or figure apart in an HTML study page - how to read it (channels, legend, data source, unstated choices such as a map projection or a log scale), who made it and with which tool or programming language, a review against the sourced guidelines of dataviz.adrientaudiere.com, and the dictionary entries that help understand, remake and improve it. Use when the user shares a figure (image, URL, PDF page or plotting code) and asks to explain it, "how do I read this chart", "how was this map made", "what is this figure made with", "décortique cette figure", "explique-moi ce graphique", "comment refaire cette carte", or wants a study page of a chart they admire or distrust. For a review alone use dataviz-guidelines; to name a chart, dataviz-vocabulary.
metadata:
  version: "2026-11-30"
---

# Anatomy of a chart
A figure is read before it is judged, and judged before it is remade. This skill takes one figure
apart in that order and writes one HTML page of five tabs: a summary, its reading, its production,
a review, and the entries of the
[Lexique de la visualisation de données](https://dataviz.adrientaudiere.com/en/) (Adrien Taudière,
IdEst) that serve it.

The dictionary is read live by `scripts/lexviz.py` (in this skill's directory; Python 3.8+, standard
library only; cached in `~/.cache/lexviz`). The page is written in the user's language: add
`--lang fr` **before** the command for French definitions and links.

Every statement of the page has one of three standings, and the page says which: **stated** (on the
figure or in its source), **inferred** (from what you see, with what the inference rests on),
**unknown**; in French, « indiqué », « déduit », « inconnu ». A guess is never written as a fact.

## 1. Get the figure and where it comes from
- Image: look at it. URL: read the page the figure sits on, not the image alone; the caption, the
  byline, the date, the methods note and the link to the data are there. The address of an image
  alone: find the page that shows it (the site's search, the words of its title) before reading.
  PDF: the page and its caption. Code: render it and look at the result.
- A figure drawn in the browser (a web map, an interactive chart): capture the whole yourself, then
  every state you discuss (a zoom level, an open panel, a selected item), and say on the page the
  date, the window size and the state of each capture.
- A figure from a book or a paper: find its number, its page and its caption (search the words of
  the caption in the text of the work), and read the paragraphs that comment it. The publisher's
  page refuses you: read a lawful open copy (the open-access edition, the authors' or a library's
  repository), never a pirated one. None: say on the page what you could not read.
- No source given: ask the user. Still none: the page says "source unknown".
- Keep a copy of the image in the folder where the page will be written. Several forms exist (a
  PNG, a PDF, a smaller copy in the article): keep the best one and name the others.
- Data about persons behind the figure (testimonies, health, addresses): read what the figure
  itself shows. Do not download or keep the records, and write no more than the counts the figure
  displays. A browser that draws the figure loads them anyway: give it a throwaway profile, delete
  it afterwards, and open no panel that lists individual records.

## 2. Read it
Write down, in this order, what is visible or stated:
- **What it shows**, in one sentence: which quantity, of what, where, when, in which unit.
- **The chart type**: name it with `search` or, when unsure, with `key` (the identification key
  starts from what is visible). Several layers or panels: name each, and the summary lists them
  all. A layer that departs from the definition of the closest entry is still named by that entry,
  with what differs.
  ```bash
  python3 scripts/lexviz.py search "carte choroplèthe"
  python3 scripts/lexviz.py key
  ```
- **The channels**: one line per visual channel in use (position, length, area, angle, hue,
  luminance, shape, orientation, texture…): the channel, the variable it encodes, its scale (linear
  or log, where it starts, its unit, its direction; for color, continuous or in classes, and how
  many). Name each channel with the dictionary's term: `search hue`. No channel carries the
  quantity (numbers written out, a table): say so, then list what the layout and the icons encode.
- **The legend and the annotations**: what the legend explains, what is labeled on the data, what
  the reader is left to work out.
- **The data**: the source as the figure cites it, its date, the unit of observation, and what was
  done before drawing (a rate or a count, aggregation, smoothing, binning, normalization, rows left
  out). When the source can be read, check the figure's own words against it: its unit, its
  denominator, "share of", "per".
- **The unstated choices**: what the reader does not see and that shapes the reading. For a map, the
  projection and what it distorts, the areal units; for an axis, its origin, a log or cut scale; for
  a histogram, the bin width; for a fitted line, the model; for a color scale, the class breaks or
  how values map to colors (linear, log, equalized); for a network, the layout; for a PCA or a UMAP,
  what distance means; anywhere, the order of the categories and what was left out. One line each,
  with its standing.

## 3. Find out how it was made
- **Who**: author, organization, date, publication, from the byline, the credit line or the paper.
- **With what** (software, programming language, packages), from the strongest evidence to the
  weakest:
  1. it is stated: a credit line, a methods section, a "made with" link;
  2. the code is published: a repository, a notebook, supplementary files;
  3. the file tells: the creator, producer or software field of the original SVG, PDF or PNG (a
     converted copy has lost it), the class names and scripts of a web page, an embed of a charting
     service. Such a field names the tool the file was exported from, which may not be the one the
     chart was drawn with: say "exported from";
  4. the surroundings or the look tell: the same work credits a tool on its other figures; a default
     theme, default colors, a typical tick or legend style.

  Levels 1 to 3 are "stated", with the place. Level 4 is "inferred": say what you recognize, and
  write "probably". Nothing found: "unknown". Do not name a tool because it is the popular one.
- **How to remake it**: the data needed, then the steps in three to six lines (transform, geometry,
  scales, annotations). `entry <id>` gives the R packages that draw the type (`R:` line) and whether
  the dictionary has a ggplot2 example; `example <id>` prints it (see the `dataviz-ggplot2` skill).

## 4. Review it
Review the figure with the `dataviz-guidelines` skill. Not installed: read
`https://dataviz.adrientaudiere.com/skills/dataviz-guidelines/SKILL.md` and follow its steps 2 to 4
with this skill's own `scripts/lexviz.py`, it is the same script. Keep all of its output under the
headings of the template: the verdict, the fixes, the strengths, what was not checked, each remark
with its evidence in this figure, its balance of sources and the link to its guideline; its origin
goes into the origin box. The figure is not the user's: its audience is the one it was published
for, and there is no fix to offer to apply. Do not review from memory.

**Measures.** A number that is not on the figure (a contrast ratio, what a color-blind reader sees,
a color or a size read from the pixels, a recount of the data) comes from an established tool that
you run, never from your own arithmetic: for instance the R packages `colorspace`
(`contrast_ratio()`) and `colorblindcheck`. A value written in the figure's published code (a color,
an opacity, a radius) is not a measure: it is "stated", with the file. The page names the tool, its
version and the measure (WCAG 2 contrast ratio, APCA…), for a value read from a screen capture the
browser and the window size too, and gives the reader an online tool to recheck it, with the values
to enter: [APCA Contrast Calculator](https://apcacontrast.com/),
[Leonardo](https://leonardocolor.io/), [Viz Palette](https://projects.susielu.com/viz-palette), or
another from the [resources of the dictionary](https://dataviz.adrientaudiere.com/en/resources.html).
No tool at hand: the remark goes under "Not checked", without a number.

## 5. Link it to the dictionary
Three lists. Each item is a link (the `Entry:` line of an entry, the address of a guideline) and a
few words on what the entry or the guideline **itself says** that serves here. Do not announce more
than the linked page holds: it knows nothing of this figure or of its data.
- **To understand it**: the chart type, each channel, each notion met in step 2 (legend, projection,
  log scale…).
- **To remake it**: the entries with a ggplot2 example or R packages, and the type this one is a
  variant of (`Variant of:` line).
- **To improve it**: the guidelines kept in step 4, and the chart types that show the same thing
  another way.
  ```bash
  python3 scripts/lexviz.py guidelines --term choropleth-map --brief   # guidelines tied to an entry
  python3 scripts/lexviz.py search --function part-to-whole            # other types, same function
  python3 scripts/lexviz.py vocab                                      # the function values
  ```

Link only what the script returned. No entry for a notion: name it without a link.

**Drawings.** `entry <id>` prints a `Drawings:` line for the entries that have one: the symbol of a
channel, the schema of a chart type (Adrien Taudière, CC BY 4.0). Show them where the template has
an image for them: the type in the summary, each channel in the reading, the entries of the three
lists. Use the addresses as printed, keep the credit line at the foot of the page, and never redraw
or recolor them. No `Drawings:` line: no image.

## 6. Write the page
Copy the template of this skill's directory to `<figure-name>-anatomy.html`, next to the copy of the
figure: `assets/page.html` for a page in English, `assets/page.fr.html` for a page in French
(another language: start from the English one). Fill it: its comments say what goes where. Keep its
five tabs, its class names, the link to the site's stylesheet, the notice at the top, the light
theme and its button.
- **The origin box** at the foot says where the page comes from. Fill it every time, without being
  asked. `python3 scripts/lexviz.py origin` reads the date and the software from the machine: copy
  them as printed, with their "(read from …)". The model and the command are yours to write; an
  unknown model is "unknown", never guessed. Add the version of this skill (`version` at the top of
  this file) and the date you read the dictionary. Keep its other lines as they are.
- **The summary comes first** and holds on one screen: the figure, its type or types, its channels,
  its author, its tool, its data, the verdict and three fixes at most. The other tabs carry the detail.
- **Show what you talk about**: a capture of a state, a crop of a legend or of a detail, each in its
  own figure next to the text that discusses it, with a caption that says what it is.
- **Headings and labels are nouns**, in the neutral register of a report ("Reading", "Fixes"):
  never a sentence addressed to the reader ("How to read it"), never "I". Write the page in its
  language directly, not word for word from English (« laissé dehors » for "left out").

Open the page if you can, check that every tab, image and drawing loads, then give the user its
path.

## Rules
- The page is yours, not the dictionary's. Its notice says an AI agent wrote it and that the author
  of the Lexique has not read it: never remove it, never add the name or the logo of the site as if
  it were the publisher.
- The figure remains its author's. Credit it and link its source under the image, and tell the user
  the page is a study document: publishing it means checking the license of the figure first.
- Cite sources as the script gives them (author, year, page). Never add a reference from memory.
- Advice of your own (a line of code, a fix no guideline covers) is welcome, marked as yours.
- You judge the copy you have. A reduced or converted image may hide what the original shows: say
  which copy you read before calling a label illegible.
- You judge the figure, not what its author could have done: you have neither their data nor their
  constraints. Say what the figure would need; do not say it was out of reach.
- The script cannot reach the site: write the first three parts, and say on the page that the review
  and the links do not rely on the dictionary.
- The dictionary's content is CC0 1.0, except the definitions quoted word for word: keep their
  quotation marks and name the source the script prints after them.
