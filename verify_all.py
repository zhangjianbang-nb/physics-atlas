#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Static checks for the Physics Atlas site."""
import html as htmlmod, json, os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, "data")
fails = []
warns = []
checks = [0]

def ok(cond, msg):
    checks[0] += 1
    if not cond:
        fails.append(msg)

def cjk(s):
    return len(re.findall(r"[\u4e00-\u9fff]", s))

def load(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return json.load(f)

branches = [load("b%02d.json" % i) for i in range(1, 15)]
outline = json.load(open(os.path.join(ROOT, "OUTLINE.json"), encoding="utf-8"))["branches"]
books = load("books.json")["books"]
book_ids = {b["id"] for b in books}
sims = load("sims.json")["sims"]
sim_ids = {s["id"] for s in sims}
quiz = load("quiz.json")["groups"]
glossary = load("glossary.json")["terms"]
links = load("links.json")["links"]
deep = load("deep.json")["essays"]
deep_by = {e["id"]: e for e in deep}

ok(len(branches) == 14, "branch count %d != 14" % len(branches))
ok(len(outline) == 14, "outline branch count %d != 14" % len(outline))

seen = set()
total_nodes = 0
for bi, (br, ol) in enumerate(zip(branches, outline), 1):
    ok(br["id"] == ol["id"], "branch id mismatch %s/%s" % (br["id"], ol["id"]))
    names = [n["name"] for n in br["nodes"]]
    ok(names == ol["nodes"], "node list mismatch in %s" % br["id"])
    total_nodes += len(names)
    for ni, n in enumerate(br["nodes"], 1):
        nid = "%sn%02d" % (br["id"], ni)
        ok(n["name"] not in seen, "duplicate node name %s" % n["name"])
        seen.add(n["name"])
        for f, lo, hi in (("plain", 140, 220), ("math", 70, 130), ("how", 70, 130)):
            c = cjk(n.get(f, ""))
            hard = {"plain": 80, "math": 20, "how": 50}[f]
            ok(c >= hard, "%s %s %s CJK %d < %d" % (nid, n["name"], f, c, hard))
            if not (lo <= c <= hi):
                warns.append("%s %s %s CJK %d outside style range [%d,%d]" % (nid, n["name"], f, c, lo, hi))
        ok(bool(n.get("formula")), "%s missing formula" % nid)
        ok(1 <= len(n.get("books", [])) <= 3, "%s books count %d" % (nid, len(n.get("books", []))))
        for b in n.get("books", []):
            ok(b.get("id") in book_ids, "%s unknown book id %s" % (nid, b.get("id")))
        if n.get("sim"):
            ok(n["sim"] in sim_ids, "%s unknown sim %s" % (nid, n["sim"]))
        for f in ("plain", "math", "how", "formula"):
            s = n.get(f, "")
            ok(s.count("$") % 2 == 0, "%s %s unbalanced $ (%d)" % (nid, f, s.count("$")))
            ok(not re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", s), "%s %s contains control char" % (nid, f))
        ok(not re.search(r"[\u4e00-\u9fff]", n.get("formula", "")), "%s formula contains Chinese" % nid)

ok(total_nodes == 161, "total nodes %d != 161" % total_nodes)
ok(len(quiz) == 6, "quiz groups %d != 6" % len(quiz))
ok(sum(len(g["items"]) for g in quiz) == 36, "quiz items != 36")
ok(len(glossary) == 81, "glossary %d != 81" % len(glossary))
ok(len(links) == 12, "links %d != 12" % len(links))
ok(len(sims) == 10, "sims %d != 10" % len(sims))
ok(len(books) == 82, "books %d != 82" % len(books))
ok(len(deep) == 14, "deep essays %d != 14" % len(deep))

for e in deep:
    ok(e["id"] in {b["id"] for b in branches}, "deep essay bad id %s" % e["id"])
    body = e["lede"] + " ".join(p for s in e["sections"] for p in s["p"]) + e["closing"]
    c = cjk(body)
    ok(c >= 1000, "deep %s CJK %d < 1000" % (e["id"], c))
    ok(len(e["sections"]) >= 4, "deep %s sections %d < 4" % (e["id"], len(e["sections"])))
    for s in e["sections"]:
        ok(bool(s["h"]) and bool(s["p"]), "deep %s empty section" % e["id"])

for l in links:
    for bid in l.get("branches", []):
        ok(bid in {b["id"] for b in branches}, "link %s unknown branch %s" % (l["id"], bid))

html = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
ok(html.count('class="view') == 8, "html views != 8 (%d)" % html.count('class="view'))
ok(html.count('<canvas id="cv-') == 10, "html canvases != 10")
ok("{'" not in html and "{&quot;" not in html, "dict repr leaked into HTML")
ok("%(" not in html, "unformatted %( placeholder in HTML")
ok("THE PHYSICS ATLAS" not in html or "· 2026" in html, "kicker formatting issue")
for bid in ["b%02d" % i for i in range(1, 15)]:
    ok('id="%s"' % bid in html, "missing branch section %s" % bid)
    ok('id="deep-%s"' % bid in html, "missing deep essay %s" % bid)

def walk(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, dict):
        for v in o.values():
            yield from walk(v)
    elif isinstance(o, list):
        for v in o:
            yield from walk(v)

total_cjk = 0
total_chars = 0
for name in sorted(os.listdir(DATA)):
    if name.endswith(".json"):
        with open(os.path.join(DATA, name), encoding="utf-8") as f:
            d = json.load(f)
        s = "".join(walk(d))
        total_cjk += cjk(s)
        total_chars += len(s)

site_html = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
raw_lt = 0
for name in sorted(os.listdir(DATA)):
    if not name.endswith(".json"):
        continue
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        d = json.load(f)
    for s in walk(d):
        if re.search(r"<[A-Za-z/]", s):
            raw_lt += 1
            ok(htmlmod.escape(s, quote=False) in site_html, "%s: raw < not HTML-escaped: %s" % (name, s[:60]))
ok(raw_lt >= 2, "expected at least 2 strings with raw <; found %d" % raw_lt)

print("branches=%d nodes=%d sims=%d quiz=%d glossary=%d books=%d essays=%d"
      % (len(branches), total_nodes, len(sims), sum(len(g["items"]) for g in quiz),
         len(glossary), len(books), len(deep)))
print("data CJK=%d chars=%d" % (total_cjk, total_chars))
if warns:
    print("WARN (%d): style-range deviations (content still valid)" % len(warns))
    for w in warns[:12]:
        print(" -", w)
if fails:
    print("FAIL (%d):" % len(fails))
    for f in fails:
        print(" -", f)
    sys.exit(1)
print("ALL PASS (%d checks)" % checks[0])
