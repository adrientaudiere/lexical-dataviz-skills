# Lexical dataviz skills

Four agent skills, in the `SKILL.md` format, that read the
[Lexique de la visualisation de données](https://dataviz.adrientaudiere.com/en-only/),
a French-English vocabulary of data visualization in which every term is tied
to its sources.

| Skill | Use |
| --- | --- |
| [`dataviz-vocabulary`](dataviz-vocabulary/) | name or choose a chart |
| [`dataviz-guidelines`](dataviz-guidelines/) | review a chart against the guidelines |
| [`dataviz-ggplot2`](dataviz-ggplot2/) | draw a chart with ggplot2 |
| [`dataviz-anatomy`](dataviz-anatomy/) | take an existing chart apart in an HTML page |

## Installation

Copy the folder of a skill into the skills directory of your agent. Each skill
reads the vocabulary online, from the site, when it runs: it needs Python 3.8
or later (standard library only) and network access.

## Source

This repository is a read-only mirror. The skills are written with the
vocabulary and copied here by a script after each build of the site, so a
change made here would be overwritten: pull requests are not merged. To report
a problem or suggest a change, open an issue.

## License and author

CC0 1.0, like the texts and data of the vocabulary. Definitions quoted word for
word keep the license of their source, which each skill prints after them.

Written by Adrien Taudière, [IdEst](https://adrientaudiere.com/), who also
makes figures, data analyses and training courses to order.
