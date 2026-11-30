---
name: dataviz-vocabulary
description: Find the right name of a chart type or dataviz notion in English and in French, identify a chart you are looking at, or choose a chart type for a question, with the sourced bilingual dictionary at dataviz.adrientaudiere.com. Use when writing, translating or reviewing text about charts ("how do you say ridgeline plot in French", "comment dit-on boxplot en français", "what is this chart called", "quel graphique pour montrer une répartition"), when a chart name is ambiguous, and before naming a chart type in a report, a caption or a code comment. Triggers - chart name, nom de graphique, type de graphique, traduction, terminology, glossary, lexique, vocabulaire, dataviz.
---

# Dataviz vocabulary
Agents name charts from memory: "barplot" for a histogram, a literal translation where French has an
attested term. This skill replaces memory with a dictionary, the
[Lexique de la visualisation de données](https://dataviz.adrientaudiere.com/en/) (Adrien Taudière,
IdEst): one entry per concept, a recommended term in each language, the variants it understands, and
the sources behind each choice.

Everything is read live from the site by one script, `scripts/lexviz.py` (in this skill's directory;
Python 3.8+, standard library only, 24 h cache). Add `--lang fr` **before** the command for French
labels, definitions and links.

## Name a chart or a notion
```bash
python3 scripts/lexviz.py search "camembert"          # FR or EN, accents and case ignored
python3 scripts/lexviz.py entry pie-chart             # the full entry, by id
```
Reading an entry:
- **EN** and **FR** in bold are the recommended terms: use these. "Also understood" lists variants
  that readers will meet but the dictionary does not recommend.
- "editor's choice, not attested in a source" on the French term means no book or site of the corpus
  uses it: say so when the user needs an established term, and offer the attested synonyms.
- The **Note** often says which name to avoid and why. Read it before answering.
- One entry is one concept. If the search returns several entries, the terms are not synonyms:
  explain the difference from their definitions instead of picking one silently.

## Identify a chart you are looking at
```bash
python3 scripts/lexviz.py key
```
The identification key works like the key of a flora. Start at couplet 1, pick the lead that matches
what is **visible** in the chart (not what the author meant), follow "go to" until a lead ends with
"one of:". Then compare the remaining candidates with `entry <id> <id>…` and their pictures on the
site. If no lead fits, say so; do not force a name.

## Choose a chart type
Work out what the reader must see, then filter. `vocab` lists the values with their counts.
```bash
python3 scripts/lexviz.py vocab
python3 scripts/lexviz.py search --function part-to-whole --limit 30
python3 scripts/lexviz.py search --question q-largest
python3 scripts/lexviz.py search --family bars
```
Propose two or three types, not one, each with its definition and what separates it from the others.
The site's [Choose a chart](https://dataviz.adrientaudiere.com/en/choose.html) page adds a third way
in, by the shape of the data, which the script does not cover: link to it.

## Rules
- Give the term in both languages when the user works in French or translates, and link the entry
  (`Entry:` line) so the reader can check the sources.
- Never invent a term or a translation. No entry found: say the dictionary has none, then give your
  own suggestion, marked as yours.
- The script cannot reach the site: read the entry page directly
  (`https://dataviz.adrientaudiere.com/en/term/<id>.html`), or say the dictionary was not consulted.
- Content is CC0 1.0, except the definitions quoted word for word (in quotation marks, followed by
  `[quoted from …]` with their source and license): keep their quotation marks and name that source.
