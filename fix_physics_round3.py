#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Round-3 physics corrections (object-level, so JSON escaping stays intact)."""
import json, os

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, "data")

def walk(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, dict):
        for v in o.values():
            yield from walk(v)
    elif isinstance(o, list):
        for v in o:
            yield from walk(v)

def patch(fn, pairs):
    path = os.path.join(DATA, fn)
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    hit = miss = 0
    def rec(o):
        nonlocal hit, miss
        if isinstance(o, str):
            for a, b in pairs:
                if a in o:
                    hit += 1
                    return o.replace(a, b)
            return o
        if isinstance(o, list):
            return [rec(v) for v in o]
        if isinstance(o, dict):
            return {k: rec(v) for k, v in o.items()}
        return o
    d = rec(d)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
    print(fn, "hit", hit, "miss", miss)

patch("b09.json", [(
    r"精细结构的能级移动约 $10^{-4}\,\mathrm{eV}$，超精细约 $10^{-6}\,\mathrm{eV}$，所以它们对应更长的波长和更精密的测量。",
    r"氢的 2p 精细分裂约 $10^{-5}\,\mathrm{eV}$；钠双线间距约 $2\times10^{-3}\,\mathrm{eV}$。超精细分裂约 $10^{-6}\,\mathrm{eV}$，对应微波波段，所以它们要用更精密的谱学测量。",
)])

patch("deep.json", [(
    "精细结构来自相对论修正和自旋-轨道耦合，能级移动约 10⁻⁴ eV。钠的双线（589.0 和 589.6 纳米）就是精细结构。超精细结构来自核自旋与电子磁矩的相互作用，能级移动约 10⁻⁶ eV，对应微波频率。",
    "精细结构来自相对论修正和自旋-轨道耦合。氢的 2p 精细分裂约 10⁻⁵ eV；钠双线（589.0 和 589.6 纳米）的间距约 2×10⁻³ eV。超精细结构来自核自旋与电子磁矩的相互作用，能级移动约 10⁻⁶ eV，对应微波频率。",
)])
