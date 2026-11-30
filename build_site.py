#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the Physics Atlas single-page site from data/*.json."""
import json, os, html, re, hashlib

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, "data")
SRC = os.path.join(ROOT, "src")

def esc(s):
    return html.escape(str(s), quote=False)

def load_json(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return json.load(f)

def load_branches():
    out = []
    for i in range(1, 15):
        out.append(load_json("b%02d.json" % i))
    return out

META = load_json("meta.json")
BRANCHES = load_branches()
LINKS = load_json("links.json")["links"]
QUIZ = load_json("quiz.json")["groups"]
GLOSSARY = load_json("glossary.json")["terms"]
SIMS = load_json("sims.json")["sims"]
SIM_TITLE = {s["id"]: s["title"] for s in SIMS}
BOOKS = load_json("books.json")["books"]
BOOK_BY_ID = {b["id"]: b for b in BOOKS}
BR_BY_ID = {b["id"]: b for b in BRANCHES}
DEEP = load_json("deep.json")["essays"] if os.path.exists(os.path.join(DATA, "deep.json")) else []
DEEP_BY_ID = {e["id"]: e for e in DEEP}

def book_title(b):
    hit = BOOK_BY_ID.get(b.get("id", ""))
    if hit:
        return hit["short"]
    return b.get("t", "")

def node_id(bi, ni):
    return "%sn%02d" % (BRANCHES[bi - 1]["id"], ni)

def tags_html(node):
    out = []
    if node.get("sim"):
        sid = node["sim"]
        out.append('<span class="simtag" data-sim="%s" role="button" tabindex="0" aria-label="跳到仿真：%s">▶ 可玩仿真</span>'
                   % (esc(sid), esc(SIM_TITLE.get(sid, sid))))
    return "".join(out)

def books_html(bs):
    out = []
    for b in bs:
        bid = b.get("id", "")
        out.append('<span class="book"><span class="bt">%s</span><span class="bp">%s</span>'
                   '<button class="bid" type="button" data-copy="%s" title="复制 KB id">%s</button></span>'
                   % (esc(book_title(b)), esc(b.get("p", "")), esc(bid), esc(bid)))
    return '<div class="books"><span class="blabel">本机藏书</span>%s</div>' % "".join(out)

def node_card(bi, ni, node):
    nid = node_id(bi, ni)
    deep = node.get("deep", "")
    text = " ".join([node["name"], node.get("alias", ""), node["plain"], node["math"], node["formula"],
                     node["how"], deep, " ".join(book_title(b) for b in node["books"])]).lower()
    deep_html = ('<div class="deepbox"><div class="lab">再深一层</div><p>%s</p></div>' % esc(deep)) if deep else ""
    return """
<article class="node" id="%(id)s" data-text="%(text)s">
  <div class="node-top">
    <div><h3>%(name)s</h3><div class="alias">%(alias)s</div></div>
    <div class="tags">%(tags)s</div>
  </div>
  <p class="plain">%(plain)s</p>
  <div class="mathbox">
    <div class="lab">物理上</div>
    <p class="math">%(math)s</p>
    <div class="formula">%(formula)s</div>
  </div>
  <div class="usebox"><span class="lab inline">怎么用</span><p>%(how)s</p></div>
  %(deep)s
  %(books)s
</article>""" % dict(id=nid, text=esc(text), name=esc(node["name"]), alias=esc(node.get("alias", "")),
                      tags=tags_html(node), plain=esc(node["plain"]), math=esc(node["math"]),
                      formula=esc(node["formula"]), how=esc(node["how"]), deep=deep_html,
                      books=books_html(node["books"]))

def essay_html(br):
    e = DEEP_BY_ID.get(br["id"])
    if not e:
        return ""
    secs = []
    for s in e["sections"]:
        ps = "".join("<p>%s</p>" % esc(p) for p in s["p"])
        secs.append('<div class="esec"><h4>%s</h4>%s</div>' % (esc(s["h"]), ps))
    ids = [b["id"] for b in BRANCHES]
    i = ids.index(br["id"])
    nav = ['<div class="essay-nav"><a href="#deep">← 返回十四篇深读</a>']
    if i > 0:
        p = BRANCHES[i - 1]
        nav.append('<a href="#deep-%s" data-goto="deep-%s">上一篇：%s</a>' % (p["id"], p["id"], esc(p["title"])))
    if i < len(BRANCHES) - 1:
        n = BRANCHES[i + 1]
        nav.append('<a href="#deep-%s" data-goto="deep-%s">下一篇：%s</a>' % (n["id"], n["id"], esc(n["title"])))
    nav.append("</div>")
    return """
<section class="essay" id="deep-%(id)s">
  <div class="essay-head">
    <div class="lab">深读 · %(title)s</div>
    <h3>%(etitle)s</h3>
    <p class="essay-lede">%(lede)s</p>
  </div>
  <div class="essay-body">%(secs)s</div>
  <p class="essay-close">%(closing)s</p>
  %(nav)s
</section>""" % dict(id=br["id"], title=esc(br["title"]), etitle=esc(e["title"]),
                    lede=esc(e["lede"]), secs="".join(secs), closing=esc(e["closing"]), nav="".join(nav))

def branch_section(bi, br):
    nodes = "".join(node_card(bi, ni, n) for ni, n in enumerate(br["nodes"], 1))
    return """
<section class="branch" id="%(id)s">
  <div class="br-head">
    <div class="br-num">%(num)s</div>
    <div class="br-title"><h2>%(title)s</h2><p class="sub">%(sub)s</p></div>
    <div class="br-count">%(count)d 个知识点</div>
  </div>
  <p class="intro">%(intro)s</p>
  <div class="nodes">%(nodes)s</div>
</section>""" % dict(id=br["id"], num=br["num"], title=esc(br["title"]), sub=esc(br["subtitle"]),
                    count=len(br["nodes"]), intro=esc(br["intro"]), nodes=nodes)

def hero_subtitle():
    s = META["subtitle"]
    if "，" in s:
        a, b = s.split("，", 1)
        if "、" in a:
            a1, a2 = a.split("、", 1)
            return esc(a1) + "、<br class=\"mbr\">" + esc(a2) + "，<br>" + esc(b)
        return esc(a) + "，<br>" + esc(b)
    return esc(s)

def overview():
    stats = "".join('<div class="stat"><b>%s</b><span>%s</span></div>' % (esc(s["n"]), esc(s["label"])) for s in META["stats"])
    ladder = []
    for r in META["ladder"]:
        links = "".join('<a href="#%s" data-goto="%s">%s</a>' % (bid, bid, esc(BR_BY_ID[bid]["title"])) for bid in r["branches"])
        ladder.append("""
<div class="rung">
  <div class="rn">%(no)s</div>
  <h3>%(title)s</h3>
  <div class="en">%(en)s</div>
  <p>%(text)s</p>
  <div class="rlinks">%(links)s</div>
</div>""" % dict(no=esc(r["no"]), title=esc(r["title"]), en=esc(r["en"]), text=esc(r["text"]), links=links))
    howto = "".join("""
<div class="how"><div class="hn">0%d</div><h3>%s</h3><p>%s</p></div>""" % (i + 1, esc(h["t"]), esc(h["d"])) for i, h in enumerate(META["howto"]))
    routes = "".join("""
<div class="route"><div class="route-name">%s</div><div class="route-goal">%s</div><p>%s</p></div>""" % (esc(r["name"]), esc(r["goal"]), esc(r["text"])) for r in META["routes"])
    bcards = []
    for br in BRANCHES:
        bcards.append("""
<a class="bcard" href="#%s" data-goto="%s">
  <div class="bnum">%s</div>
  <div><h3>%s</h3><div class="ben">%s</div><p>%s</p></div>
  <div class="bmeta">%d 节点</div>
</a>""" % (br["id"], br["id"], esc(br["num"]), esc(br["title"]), esc(br["subtitle"].split("·")[0].strip()), esc(br["intro"][:78] + "…"), len(br["nodes"])))
    closing = "".join("<p>%s</p>" % esc(p) for p in META["closing"])
    return """
<div class="view on" id="view-top">
  <div class="wrap">
    <header class="hero">
      <div class="kicker">%(kicker)s · 2026</div>
      <h1>%(title)s<br><span class="thin">%(h1sub)s</span></h1>
      <p class="lede">%(lede)s</p>
      <div class="stats">%(stats)s</div>
      <p class="note"><b>怎么用：</b>先看六级阶梯，找到你关心的尺度；再进分支读知识点；每个知识点都配了直觉、方程、适用边界和本机书目。带 <span class="simtag">▶ 可玩仿真</span> 标记的节点可以直接跳到交互演示。</p>
    </header>

    <section class="ladder">
      <div class="sec-title">物理学的六级阶梯</div>
      <div class="ladder-flow">%(ladder)s</div>
    </section>

    <section class="howto">%(howto)s</section>

    <section class="ladder">
      <div class="sec-title">三条阅读路线</div>
      <div class="routes">%(routes)s</div>
    </section>

    <section class="ladder">
      <div class="sec-title">十四个分支</div>
      <div class="bcards">%(bcards)s</div>
    </section>

    <section class="closing">%(closing)s</section>
  </div>
</div>""" % dict(kicker=esc(META["title_en"]), title=esc(META["title"]), subtitle=esc(META["subtitle"]),
                 h1sub=hero_subtitle(),
                 lede=esc(META["lede"]), stats=stats, ladder="".join(ladder), howto=howto,
                 routes=routes, bcards="".join(bcards), closing=closing)

def branches_view():
    secs = "".join(branch_section(i, br) for i, br in enumerate(BRANCHES, 1))
    return """
<div class="view" id="view-branches">
  <div class="wrap">
    <header class="hero" style="padding-bottom:8px">
      <div class="kicker">十四分支 · 161 个知识点</div>
      <h1 style="font-size:clamp(30px,4vw,44px)">从一个画面走到一条方程</h1>
      <p class="lede">每个知识点四层：先给直觉画面，再给数学表述和关键公式，然后说清它怎么用、和别的分支怎么接，最后指回本机书架。搜索框只过滤知识点卡片（标题、正文、公式与所引书目）；术语和深读请用对应页签。</p>
      <div id="searchStatus" role="status" aria-live="polite"></div>
    </header>
    %s
  </div>
</div>""" % secs

def deep_view():
    cards = []
    for br in BRANCHES:
        e = DEEP_BY_ID.get(br["id"])
        if not e:
            continue
        cards.append("""
<a class="dcard" href="#deep-%(id)s" data-goto="deep-%(id)s">
  <div class="dnum">%(num)s</div>
  <div class="dmain"><h3>%(title)s</h3><p>%(lede)s</p></div>
  <div class="dmeta">%(chars)d 字</div>
</a>""" % dict(id=br["id"], num=br["num"], title=esc(e["title"]), lede=esc(e["lede"]),
               chars=sum(len(p) for s in e["sections"] for p in s["p"])))
    essays = "".join(essay_html(br) for br in BRANCHES)
    return """
<div class="view" id="view-deep">
  <div class="wrap">
    <header class="hero" style="padding-bottom:8px">
      <div class="kicker">十四篇深读 · 每篇 1100–3200 字</div>
      <h1 style="font-size:clamp(30px,4vw,44px)">把一条分支，从头读到尾</h1>
      <p class="lede">知识点卡片给的是「点」，深读给的是「线」：一个分支的来龙去脉、关键推导、实验证据和它跟别的分支怎么接。每篇都可以独立读，不需要先看完卡片。</p>
    </header>
    <div class="dcards">%s</div>
    <div class="essays">%s</div>
  </div>
</div>""" % ("".join(cards), essays)

def sims_view():
    secs = []
    for s in SIMS:
        secs.append("""
<section class="sim" id="sim-%(id)s">
  <div class="sim-head"><h3>%(title)s</h3><span class="sim-tag">%(tag)s</span><span class="sim-en">%(en)s</span></div>
  <p class="sim-desc">%(desc)s</p>
  <div class="sim-body">
    <div class="cvwrap"><canvas id="cv-%(id)s" width="720" height="420" role="img" aria-label="%(title)s 交互仿真画布">您的浏览器不支持 Canvas，请升级浏览器。</canvas></div>
    <div class="cvhint">手机上可左右滑动查看完整画布</div>
    <div class="sim-side">
      <div class="ctrl-host" id="ctrl-%(id)s"></div>
      <div class="sim-btns"><button class="sbtn" data-act="reset" data-sim="%(id)s" aria-label="重置%(title)s">重置</button><button class="sbtn" data-act="pause" data-sim="%(id)s" aria-label="暂停或继续%(title)s" aria-pressed="false">暂停</button></div>
      <div class="readout" id="out-%(id)s" aria-live="polite"></div>
    </div>
  </div>
  <div class="sim-note">%(note)s<div class="sim-hint">%(hint)s</div></div>
</section>""" % dict(id=s["id"], title=esc(s["title"]), tag=esc(s["tag"]), en=esc(s["en"]),
                     desc=esc(s["desc"]), note=esc(s["note"]), hint=esc(s["hint"])))
    return """
<div class="view" id="view-sims">
  <div class="wrap">
    <header class="hero" style="padding-bottom:8px">
      <div class="kicker">十个交互仿真</div>
      <h1 style="font-size:clamp(30px,4vw,44px)">改一个参数，看物理怎么变</h1>
      <p class="lede">每个仿真只保留最关键的 2–4 个参数。拖动滑块，观察轨迹、波形、条纹和读数；公式在下方，读一段、玩一下，直觉会来得快很多。</p>
    </header>
    <div class="sims-grid">%s</div>
  </div>
</div>""" % "".join(secs)

def links_view():
    cards = []
    for l in LINKS:
        brs = "".join('<a href="#%s" data-goto="%s">%s</a>' % (bid, bid, esc(BR_BY_ID[bid]["title"])) for bid in l["branches"])
        cards.append("""
<div class="link-card">
  <div class="link-id">%(id)s</div>
  <h3>%(title)s</h3>
  <div class="link-en">%(en)s</div>
  <div class="link-formula">%(formula)s</div>
  <p>%(text)s</p>
  <div class="link-brs">涉及分支：%(brs)s</div>
</div>""" % dict(id=esc(l["id"]), title=esc(l["title"]), en=esc(l["en"]), formula=esc(l["formula"]),
                 text=esc(l["text"]), brs=brs))
    return """
<div class="view" id="view-links">
  <div class="wrap">
    <header class="hero" style="padding-bottom:8px">
      <div class="kicker">十二个交叉点</div>
      <h1 style="font-size:clamp(30px,4vw,44px)">同一个原理，在四个分支里出现</h1>
      <p class="lede">物理学的分支不是孤岛。最小作用量、对称性、统计、标度、拓扑这些「横切」概念，把力学、场论、凝聚态、宇宙学串在一起。读懂一个交叉点，等于同时读懂四五个分支的同一件事。</p>
    </header>
    <div class="links-grid">%s</div>
  </div>
</div>""" % "".join(cards)

def quiz_view():
    groups = []
    qn = 0
    for g in QUIZ:
        items = []
        for it in g["items"]:
            qn += 1
            items.append("""
<div class="quiz-item">
  <div class="quiz-q"><span class="qno">Q%02d</span>%s</div>
  <details><summary>看答案</summary><div class="quiz-a">%s</div></details>
</div>""" % (qn, esc(it["q"]), esc(it["a"])))
        groups.append("""
<div class="quiz-group"><div class="quiz-head"><h3>%s</h3></div>%s</div>""" % (esc(g["title"]), "".join(items)))
    return """
<div class="view" id="view-quiz">
  <div class="wrap">
    <header class="hero" style="padding-bottom:8px">
      <div class="kicker">三十六道自测</div>
      <h1 style="font-size:clamp(30px,4vw,44px)">先想三十秒，再看答案</h1>
      <p class="lede">题目按分支分组，答案折叠在下面。做错的题回到对应知识点，通常是因为某个近似条件被忽略了——物理题错，十有八九错在「把近似当成了普遍真理」。</p>
    </header>
    <div class="quiz-grid">%s</div>
  </div>
</div>""" % "".join(groups)

def glossary_view():
    items = "".join('<div class="gloss"><dt>%s</dt><dd>%s</dd></div>' % (esc(t["dt"]), esc(t["dd"])) for t in GLOSSARY)
    return """
<div class="view" id="view-glossary">
  <div class="wrap">
    <header class="hero" style="padding-bottom:8px">
      <div class="kicker">%d 条术语</div>
      <h1 style="font-size:clamp(30px,4vw,44px)">物理学的常用词</h1>
      <p class="lede">按物理脉络排列，每条一句人话定义。读到不熟的词，回来查一下；术语不是装饰，它决定了你能不能看懂下一段的方程。</p>
    </header>
    <div class="gloss-tools"><input id="glossSearch" type="search" placeholder="过滤术语…" aria-label="过滤术语" autocomplete="off"><span id="glossCount" role="status" aria-live="polite"></span></div>
    <dl class="gloss-grid">%s</dl>
  </div>
</div>""" % (len(GLOSSARY), items)

def books_view():
    groups = {}
    for b in BOOKS:
        key = b["tags"][0] if b.get("tags") else "综合"
        groups.setdefault(key, []).append(b)
    order = [br["title"] for br in BRANCHES] + ["综合"]
    secs = []
    for key in sorted(groups, key=lambda k: (order.index(k) if k in order else 99, k)):
        rows = []
        for b in sorted(groups[key], key=lambda x: -(x.get("pages") or 0)):
            rows.append("<tr><td class='t'>%s<button class=\"bid bid-m\" type=\"button\" data-copy=\"%s\" title=\"复制 KB id\">%s</button></td><td class='a'>%s</td><td class='p'>%d 页</td><td class='i'><button class=\"bid\" type=\"button\" data-copy=\"%s\" title=\"复制 KB id\">%s</button></td></tr>"
                        % (esc(b["short"]), esc(b["id"]), esc(b["id"]), esc(b.get("author", "")), b.get("pages") or 0, esc(b["id"]), esc(b["id"])))
        secs.append("""
<div class="book-group"><h3>%s</h3>
<table class="book-table"><thead><tr><th>书目</th><th>作者/编者</th><th>页数</th><th>KB id</th></tr></thead><tbody>%s</tbody></table>
</div>""" % (esc(key), "".join(rows)))
    return """
<div class="view" id="view-books">
  <div class="wrap">
    <header class="hero" style="padding-bottom:8px">
      <div class="kicker">本机书架</div>
      <h1 style="font-size:clamp(30px,4vw,44px)">%d 本书，按分支排好</h1>
      <p class="lede">从本机 <code>~/study-books</code> 备份卷的 361 本物理书、146 本量子书、61 本物理数学书中，挑出 %d 本与本站十四个分支直接相关的书。知识点里的「本机藏书」只引用这张表；KB id 是全文索引里的编号，点一下即可复制回查。</p>
    </header>
    %s
  </div>
</div>""" % (len(BOOKS), len(BOOKS), "".join(secs))

def sidebar():
    out = ['<div class="side-block"><div class="side-title">总览</div>'
           '<a class="side-link" data-view="top" href="#top">这张地图怎么用</a>'
           '<a class="side-link" data-view="deep" href="#deep">十四篇深读</a>'
           '<a class="side-link" data-view="links" href="#links">十二个交叉点</a>'
           '<a class="side-link" data-view="sims" href="#sims">十个仿真</a></div>']
    out.append('<div class="side-block"><div class="side-title">14 个分支</div>')
    for br in BRANCHES:
        out.append('<a class="side-link br-link" href="#%s" data-goto="%s"><span class="sn">%s</span><span class="st">%s</span></a>'
                   % (br["id"], br["id"], br["num"], esc(br["title"])))
    out.append('</div>')
    out.append('<div class="side-block"><div class="side-title">工具页</div>'
               '<a class="side-link" data-view="quiz" href="#quiz">三十六道自测</a>'
               '<a class="side-link" data-view="glossary" href="#glossary">术语表</a>'
               '<a class="side-link" data-view="books" href="#books">本机书目</a></div>')
    return "".join(out)

def mobile_toc():
    links = "".join('<a class="side-link" href="#%s" data-goto="%s"><span class="sn">%s</span><span class="st">%s</span></a>'
                    % (br["id"], br["id"], br["num"], esc(br["title"])) for br in BRANCHES)
    return ('<button id="mobileToc" type="button" aria-label="打开分支目录" aria-expanded="false" aria-controls="tocDrawer">目录</button>'
            '<div id="tocDrawer" class="toc-drawer" role="dialog" aria-modal="true" aria-label="十四个分支" aria-hidden="true">'
            '<div class="toc-head"><span>十四个分支</span><button id="tocClose" type="button" aria-label="关闭目录">×</button></div>'
            '<div class="toc-body">%s</div></div>'
            '<div id="tocMask" class="toc-mask" aria-hidden="true"></div>') % links

def build():
    css = open(os.path.join(SRC, "site.css"), encoding="utf-8").read()
    site_js = open(os.path.join(SRC, "site.js"), encoding="utf-8").read()
    sims_js = open(os.path.join(SRC, "sims.js"), encoding="utf-8").read()
    site_v = hashlib.md5(site_js.encode("utf-8")).hexdigest()[:8]
    sims_v = hashlib.md5(sims_js.encode("utf-8")).hexdigest()[:8]
    html_out = """<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s · %(subtitle)s</title>
<meta name="description" content="%(lede)s">
<meta name="author" content="%(author)s">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="14 个分支、161 个知识点、10 个交互仿真，从最小作用量到量子引力。">
<meta property="og:type" content="website">
<link rel="stylesheet" href="assets/katex/katex.min.css">
<style>%(css)s</style>
</head>
<body data-view="top">
<a class="skip" href="#view-top">跳到正文</a>
<div id="boot" role="status"><b>物理学地图</b><span>正在装载 161 个知识点与 14 篇深读…</span></div>
<div class="progress" id="progress"></div>
<header class="topbar">
  <div class="brand">物理<em>地图</em></div>
  <nav class="tabs" role="tablist" aria-label="站点视图">
    <button class="tab on" role="tab" aria-selected="true" aria-controls="view-top" data-view="top">总览</button>
    <button class="tab" role="tab" aria-selected="false" aria-controls="view-branches" data-view="branches">分支</button>
    <button class="tab" role="tab" aria-selected="false" aria-controls="view-deep" data-view="deep">深读</button>
    <button class="tab" role="tab" aria-selected="false" aria-controls="view-sims" data-view="sims">仿真</button>
    <button class="tab" role="tab" aria-selected="false" aria-controls="view-links" data-view="links">联系</button>
    <button class="tab" role="tab" aria-selected="false" aria-controls="view-quiz" data-view="quiz">自测</button>
    <button class="tab" role="tab" aria-selected="false" aria-controls="view-glossary" data-view="glossary">术语</button>
    <button class="tab" role="tab" aria-selected="false" aria-controls="view-books" data-view="books">书目</button>
  </nav>
  <div class="searchbox"><input id="search" type="search" placeholder="搜索知识点…" aria-label="搜索知识点" autocomplete="off"><button id="searchClear" type="button" aria-label="清除搜索" title="清除搜索">×</button></div>
</header>
<aside class="sidebar">%(sidebar)s</aside>
%(mobiletoc)s
<main>
%(overview)s
%(branches)s
%(deep)s
%(sims)s
%(links)s
%(quiz)s
%(glossary)s
%(books)s
</main>
<footer><div class="wrap"><b>%(title)s</b> · 14 个分支 / 161 个知识点 / 10 个仿真 · 82 本精选书目来自本机 study-books 备份卷 · 张建邦 2026</div></footer>
<script src="assets/katex/katex.min.js" defer></script>
<script src="assets/katex/contrib/auto-render.min.js" defer></script>
<script src="src/site.js?v=%(sitev)s" defer></script>
<script src="src/sims.js?v=%(simsv)s" defer></script>
</body>
</html>""" % dict(title=esc(META["title"]), subtitle=esc(META["subtitle"]), lede=esc(META["lede"]),
                   author=esc(META["author"]), css=css, sidebar=sidebar(), overview=overview(),
                   branches=branches_view(), deep=deep_view(), sims=sims_view(), links=links_view(), quiz=quiz_view(),
                   glossary=glossary_view(), books=books_view(), sitev=site_v, simsv=sims_v, mobiletoc=mobile_toc())
    out = os.path.join(ROOT, "index.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(html_out)
    print("wrote %s (%d bytes)" % (out, len(html_out.encode("utf-8"))))
    n_nodes = sum(len(b["nodes"]) for b in BRANCHES)
    print("branches=%d nodes=%d sims=%d links=%d quiz=%d glossary=%d books=%d"
          % (len(BRANCHES), n_nodes, len(SIMS), len(LINKS), sum(len(g["items"]) for g in QUIZ), len(GLOSSARY), len(BOOKS)))

if __name__ == "__main__":
    build()
