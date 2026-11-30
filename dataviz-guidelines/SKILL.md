---
name: dataviz-guidelines
description: Review a finished chart, plot, map or dashboard against the guidelines of dataviz.adrientaudiere.com, each one weighed by the published sources that support it and those that qualify or contradict it. Use when the user asks to review, critique, audit or improve a chart, asks "is this chart misleading", "what is wrong with my figure", "relis ma figure", "que vaut ce graphique", wants a check before publishing, or asks whether a dataviz rule (pie charts, zero baseline, dual axes, rainbow palettes) really holds. Works on an image, on plotting code, or both.
---

# Dataviz guidelines
Chart reviews often state rules as if they were settled. Some are backed by every author who wrote
about them, others are disputed. The
[Guidelines](https://dataviz.adrientaudiere.com/en/guidelines.html) page of the Lexique de la
visualisation de données records, for each guideline, the sources that **support** it and those
that **qualify or contradict** it, with the page and a one-sentence summary of each passage.

This skill reviews a chart against them and reports the balance with each remark. Everything is read
live by `scripts/lexviz.py` (in this skill's directory; Python 3.8+, standard library only). Add
`--lang fr` **before** the command to work in French.

## 1. Get the chart and describe it
- Image: look at it. Code you can run: render it and look at the result, many problems only show
  once drawn. Code you cannot run: say which guidelines need the rendered chart.
- Write down what is there before judging: the chart type, what each visual channel encodes
  (position, length, color, size…), the number of series and points, the message its title carries.
  Unknown audience or purpose: ask, several guidelines depend on them.

## 2. Read every guideline
```bash
python3 scripts/lexviz.py guidelines --brief
```
One line per guideline, grouped by theme, with its balance: `[12 support / 3 qualify]`. Go through
all of them. Keep the ids of those the chart breaks, and of those it follows well.

## 3. Read the sources of the guidelines you keep
```bash
python3 scripts/lexviz.py guidelines <id> <id> …
```
Each passage says what a source wrote. Read the "qualifies" lines: they often give the case where
the guideline does not apply. If the chart is in that case, it is not a problem: drop the remark.

## 4. Write the review
```markdown
**Verdict:** <the one thing to fix first>.

## Fixes
### <Guideline, as stated on the site>
**Observation:** <the evidence in this chart: which axis, which bars, which colors, which value>
**Fix:** <what to change here, with code if the user shared code>
**Sources:** <n> support, <n> qualify. <one sentence on what the qualifying sources say, if any>
[Guideline and its sources](<url of the guideline>)

## Strengths
- <two or three guidelines the chart follows, with what shows it>

## Not checked
- <guideline>: <what would be needed: the data, the audience, the rendered chart>

## Origin
<the four lines of `python3 scripts/lexviz.py origin`, completed>
```
- Order by consequence: what can make the reader draw a wrong conclusion first, then what makes the
  chart hard to read, then polish.
- A guideline with many qualifying sources is a debate, not a fault: present it as a choice to make,
  with the arguments of both sides.
- "Observation" names the element and quotes the value or the label. No generic advice.
- "Origin" closes every review, without being asked. `origin` reads the date and the software from
  the machine: copy them as printed, with their "(read from …)". The model and the command are
  yours to write; an unknown model is "unknown", never guessed.

## Rules
- Flag only what a guideline of the list covers. Something serious outside the list: one line at the
  end, marked as your own remark.
- An empty "qualify" side is not agreement: not every source was read in full. Do not write "all
  authors agree".
- Cite sources as the script gives them (author, year, page). Never add a reference from memory.
- The script cannot reach the site: read the Guidelines page directly, or say the review does not
  rely on it.
- End by offering to apply the fixes; then render the chart again and check the remarks are gone.
