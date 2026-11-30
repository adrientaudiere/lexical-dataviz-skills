#!/usr/bin/env python3
"""Query the data visualization vocabulary (https://dataviz.adrientaudiere.com/).

Reads the JSON files the site publishes for agents (data/lexique.json,
data/recommandations.json, data/cle.json) and prints Markdown. Python 3.8+,
standard library only. Files are cached for 24 h in ~/.cache/lexviz; a stale
copy is used when the site cannot be reached. LEXVIZ_BASE points the script
at another copy of the site (a URL or a local folder).

  lexviz.py search camembert              names, variants and synonyms, FR or EN
  lexviz.py search --function part-to-whole --family bars
  lexviz.py entry pie-chart               one entry in full
  lexviz.py key                           the identification key
  lexviz.py guidelines --brief            every guideline, one line each
  lexviz.py guidelines position-avant-angle   chosen guidelines with their sources
  lexviz.py example bar-chart             R code of the ggplot2 example
  lexviz.py --lang fr entry box-plot      labels, definitions and links in French
  lexviz.py vocab                         families, functions, questions, themes, tags
  lexviz.py origin                        date and software of a report, read from the machine
"""
import argparse
import json
import os
import sys
import time
import unicodedata
import urllib.request
from collections import Counter
from pathlib import Path

BASE = os.environ.get("LEXVIZ_BASE", "https://dataviz.adrientaudiere.com/").rstrip("/") + "/"
CACHE = Path.home() / ".cache" / "lexviz" / "".join(c if c.isalnum() else "_" for c in BASE)


def fetch(path):
    """Text of a site file: local folder, else fresh cache, else network, else stale cache."""
    if "://" not in BASE:
        return Path(BASE, path).read_text(encoding="utf-8")
    cached = CACHE / path.replace("/", "_")
    if cached.exists() and time.time() - cached.stat().st_mtime < 86400:
        return cached.read_text(encoding="utf-8")
    try:
        req = urllib.request.Request(BASE + path, headers={"User-Agent": "lexviz-skill"})
        text = urllib.request.urlopen(req, timeout=30).read().decode("utf-8")
    except OSError as err:
        if cached.exists():
            print(f"(site unreachable, using the cached copy: {err})", file=sys.stderr)
            return cached.read_text(encoding="utf-8")
        sys.exit(f"Cannot read {BASE + path}: {err}\nRead the page on the site instead; do not invent an answer.")
    CACHE.mkdir(parents=True, exist_ok=True)
    cached.write_text(text, encoding="utf-8")
    return text


def norm(s):
    """Lower case, no accents, hyphens as spaces: 'Boîte à moustaches' -> 'boite a moustaches'."""
    s = unicodedata.normalize("NFD", s.casefold())
    return " ".join("".join(c for c in s if unicodedata.category(c) != "Mn").replace("-", " ").split())


def score(entry, query):
    """0 exact name, 1 name contains the query, 2 every word in a name, 3 every word in a definition; None otherwise."""
    names = [norm(n) for n in [entry["en"], entry["fr"], entry["id"], *entry["en_alt"], *entry["fr_alt"], *entry["synonyms"]]]
    words = query.split()
    if query in names:
        return 0
    if any(query in n for n in names):
        return 1
    if all(w in " ".join(names) for w in words):
        return 2
    if all(w in norm(entry["definition_en"] + " " + entry["definition_fr"]) for w in words):
        return 3
    return None


def label(lex, slug, lang):
    return lex["labels"].get(slug, {}).get(lang, slug)


def page(data, lang):
    return data.get("url_fr", data["url"]) if lang == "fr" else data["url"]


def show_entry(lex, e, lang, full=True):
    also = lambda xs: f" (also understood: {'; '.join(xs)})" if xs else ""
    out = [f"### {e['en']} / {e['fr']}  (`{e['id']}`)",
           f"- EN: **{e['en']}**{also(e['en_alt'])}",
           f"- FR: **{e['fr']}**{'' if e['fr_attested'] else ', editor’s choice, not attested in a source'}{also(e['fr_alt'])}"]
    if e["synonyms"]:
        out.append(f"- Attested synonyms: {'; '.join(e['synonyms'])}")
    cls = [label(lex, e[k], lang) for k in ("category", "family", "subfamily") if e[k]]
    out.append(f"- Class: {' > '.join(cls)}" + (f"; shows: {', '.join(label(lex, f, lang) for f in e['functions'])}" if e["functions"] else ""))
    quoted = e["quoted_" + lang]
    out.append(f"- Definition: {e['definition_' + lang]}"
               + (f" [quoted from {quoted['source']}; not CC0: {quoted['license']}]" if quoted else ""))
    if full:
        if e["note_" + lang]:
            out.append(f"- Note: {e['note_' + lang]}")
        if e["questions"]:
            out.append("- Answers: " + " ".join(label(lex, q, lang) for q in e["questions"]))
        if e["variant_of"]:
            out.append(f"- Variant of: {', '.join(e['variant_of'])}")
        if e["r_packages"]:
            out.append(f"- R: {', '.join(e['r_packages'])}")
        if e["ggplot_code"]:
            out.append(f"- ggplot2 example: {' '.join(e['ggplot_code'])}")
        if e.get("drawings_" + lang):  # absent from a copy of the site older than 26/11/2026
            out.append(f"- Drawings (CC BY 4.0, Adrien Taudière): {' '.join(e['drawings_' + lang])}")
    out.append(f"- Entry: {e['url_' + lang]}")
    return "\n".join(out)


def cmd_search(a):
    lex = json.loads(fetch("data/lexique.json"))
    query = norm(" ".join(a.words))
    hits = []
    for e in lex["entries"]:
        if a.family and e["family"] != a.family or a.function and a.function not in e["functions"] \
                or a.question and a.question not in e["questions"]:
            continue
        s = score(e, query) if query else 0
        if s is not None:
            hits.append((s, e))
    hits.sort(key=lambda h: h[0])
    if not hits:
        sys.exit("No entry found. Try fewer words, the other language, or `vocab` for the filter values.")
    print(f"{len(hits)} entries, {min(len(hits), a.limit)} shown.\n")
    print("\n\n".join(show_entry(lex, e, a.lang, full=False) for _, e in hits[:a.limit]))


def cmd_entry(a):
    lex = json.loads(fetch("data/lexique.json"))
    by_id = {e["id"]: e for e in lex["entries"]}
    missing = [i for i in a.ids if i not in by_id]
    if missing:
        sys.exit(f"Unknown id: {', '.join(missing)}. Find ids with `search`.")
    print("\n\n".join(show_entry(lex, by_id[i], a.lang) for i in a.ids))


def cmd_key(a):
    key = json.loads(fetch("data/cle.json"))
    print(f"Identification key ({page(key, a.lang)}). Start at couplet 1; pick the lead that matches what you see.\n")
    for c in key["couplets"]:
        print(f"{c['couplet']}. {c['character_' + a.lang]}")
        for lead in c["leads"]:
            to = f"go to {lead['goto']}" if lead["goto"] else "one of: " + ", ".join(lead["types"])
            print(f"   {c['couplet']}{lead['lead']}. {lead['text_' + a.lang]} -> {to}")


def cmd_guidelines(a):
    data = json.loads(fetch("data/recommandations.json"))
    recs = data["guidelines"]
    known = {r["id"] for r in recs}
    missing = [i for i in a.ids if i not in known]
    if missing:
        sys.exit(f"Unknown guideline: {', '.join(missing)}. List them with `guidelines --brief`.")
    recs = [r for r in recs if (not a.ids or r["id"] in a.ids) and (not a.theme or r["theme"] == a.theme)
            and (not a.tag or a.tag in r["tags"]) and (not a.term or a.term in r["terms"])]
    print(f"{len(recs)} guidelines ({page(data, a.lang)}). Sources that support / sources that qualify or contradict.\n")
    theme = None
    for r in recs:
        if r["theme"] != theme:
            theme = r["theme"]
            print(f"\n## {data['themes'][theme][a.lang]}  (`{theme}`)\n")
        balance = f"{len(r['support'])} support / {len(r['nuance'])} qualify"
        if a.brief:
            print(f"- `{r['id']}` {r[a.lang]} [{balance}]")
            continue
        print(f"### {r[a.lang]}  (`{r['id']}`)\n{balance}. {r['url_' + a.lang]}")
        if r["note_" + a.lang]:
            print(f"Note: {r['note_' + a.lang]}")
        for side, verb in (("support", "supports"), ("nuance", "qualifies")):
            for s in r[side]:
                print(f"- {verb}: {s['source']}{', ' + s['locus'] if s['locus'] else ''}: {s['gloss_' + a.lang]}")
        if r["terms"]:
            print(f"Entries: {', '.join(r['terms'])}")
        print()


def cmd_example(a):
    lex = json.loads(fetch("data/lexique.json"))
    e = next((e for e in lex["entries"] if e["id"] == a.id), None)
    if e is None or not e["ggplot_code"]:
        with_code = sorted(x["id"] for x in lex["entries"] if x["ggplot_code"])
        sys.exit(f"No ggplot2 example for `{a.id}`. Entries with one: {', '.join(with_code)}")
    print(f"# {e[a.lang]} ({e['url_' + a.lang]}). CC0 1.0.")
    print(f"# theme_lex_viz(), lex_number() and the palettes come from {BASE}data/theme_lex_viz.R: source it first.")
    for url in e["ggplot_code"]:
        print("\n" + fetch(url[url.index("data/ggplot/"):]).rstrip())


def cmd_vocab(a):
    lex = json.loads(fetch("data/lexique.json"))
    recs = json.loads(fetch("data/recommandations.json"))
    counts = {"family": Counter(e["family"] for e in lex["entries"] if e["family"]),
              "function": Counter(f for e in lex["entries"] for f in e["functions"]),
              "question": Counter(q for e in lex["entries"] for q in e["questions"])}
    for name, c in counts.items():
        print(f"\n## --{name}\n")
        for slug, n in c.most_common():
            print(f"- `{slug}` {label(lex, slug, a.lang)} ({n})")
    for name, field in (("theme", "themes"), ("tag", "tags")):
        print(f"\n## guidelines --{name}\n")
        for slug, lab in recs[field].items():
            print(f"- `{slug}` {lab[a.lang]}")


def cmd_origin(a):
    """Origin lines of a report. Date and software are read from the machine; the model never is:
    no convention exposes it across agent software, so the agent declares it (developer, 2026-11-30)."""
    # AI_AGENT is the variable shared between tools (@vercel/detect-agent); the others are a tool's own.
    own = {"CLAUDECODE": "Claude Code", "CURSOR_TRACE_ID": "Cursor", "CODEX_THREAD_ID": "Codex"}
    var = next((v for v in ("AI_AGENT", *own) if os.environ.get(v)), None)
    software = (f"{own.get(var) or os.environ[var]} (read from the {var} environment variable)" if var
                else "<the program you run in, and its version> (declared by the agent)")
    print(f"- Date: {time.strftime('%Y-%m-%d')} (read from the system clock)")
    print(f"- Software: {software}")
    print('- Model: <your model, name and version, or "unknown"> (declared by the agent)')
    print('- Command: "<the user\'s slash command or request, word for word, personal details left out>" (copied by the agent)')


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--lang", choices=["en", "fr"], default="en", help="language of labels, definitions and links")
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search")
    s.add_argument("words", nargs="*")
    s.add_argument("--family")
    s.add_argument("--function")
    s.add_argument("--question")
    s.add_argument("--limit", type=int, default=8)
    s.set_defaults(run=cmd_search)
    s = sub.add_parser("entry")
    s.add_argument("ids", nargs="+")
    s.set_defaults(run=cmd_entry)
    sub.add_parser("key").set_defaults(run=cmd_key)
    s = sub.add_parser("guidelines")
    s.add_argument("ids", nargs="*")
    s.add_argument("--brief", action="store_true")
    s.add_argument("--theme")
    s.add_argument("--tag")
    s.add_argument("--term")
    s.set_defaults(run=cmd_guidelines)
    s = sub.add_parser("example")
    s.add_argument("id")
    s.set_defaults(run=cmd_example)
    sub.add_parser("vocab").set_defaults(run=cmd_vocab)
    sub.add_parser("origin").set_defaults(run=cmd_origin)
    a = p.parse_args(argv)
    a.run(a)


if __name__ == "__main__":
    main()
