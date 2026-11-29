#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Apply round-1 physics corrections to data/*.json (object-level replace)."""
import json, os

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")

def load(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return json.load(f)

def save(name, d):
    with open(os.path.join(DATA, name), "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
        f.write("\n")

def replace_in(obj, old, new):
    n = 0
    if isinstance(obj, str):
        if old in obj:
            n += obj.count(old)
            obj = obj.replace(old, new)
        return obj, n
    if isinstance(obj, list):
        out = []
        for v in obj:
            nv, k = replace_in(v, old, new); out.append(nv); n += k
        return out, n
    if isinstance(obj, dict):
        out = {}
        for key, v in obj.items():
            nv, k = replace_in(v, old, new); out[key] = nv; n += k
        return out, n
    return obj, 0

def rep(d, old, new, label):
    nd, n = replace_in(d, old, new)
    if n == 0:
        print("MISS", label)
        return d, 0
    print("OK  ", label, "x", n)
    return nd, n

changes = {
"b10.json": [
 ("可它的理论值比观测小了一百二十个数量级", "可它的理论值比观测大了约一百二十个数量级", "b10 dark energy sign"),
 ("中子与质子的比例冻结在约一比六；", "中子与质子的比例冻结在约一比六，随后自由中子衰变把比例降到约一比七；", "b10 BBN freeze ratio"),
 ("氦质量丰度近似 $Y_p\\approx2(n/p)/(1+n/p)\\approx0.25$", "冻结时 $n/p\\approx1/6$，自由中子衰变后降到约 $1/7$；氦质量丰度近似 $Y_p\\approx2(n/p)/(1+n/p)\\approx0.25$", "b10 BBN abundance"),
],
"b07.json": [
 ("获得质量 $m_A=gv$", "获得质量 $m_W=gv/2$（由 $(g^2v^2/2)A_\\mu A^\\mu$ 的系数读出）", "b07 Higgs mass"),
 ("$n_f=6$ 时 $\\beta_0=9>0$", "$n_f=6$ 时 $\\beta_0=7>0$", "b07 beta0"),
],
"b09.json": [
 ("$$\\Delta E_{\\rm fs}\\approx\\frac{\\alpha^2}{n^3}E_n\\left(\\frac{1}{j+1/2}-\\frac{3}{4n}\\right)", "$$\\Delta E_{\\rm fs}\\approx\\frac{\\alpha^2 E_n}{2n}\\left[\\frac{n}{j+1/2}-\\frac{3}{4}\\right]", "b09 fine structure"),
 ("$n\\tau_E\\ge\\frac{12k_BT}{E_{\\rm fus}}$", "$n\\tau_E\\ge\\frac{12k_BT}{E_{\\rm fus}\\langle\\sigma v\\rangle}$", "b09 Lawson math"),
 ("$$n\\tau_E\\ge\\frac{12k_BT}{E_{\\rm fus}}", "$$n\\tau_E\\ge\\frac{12k_BT}{E_{\\rm fus}\\langle\\sigma v\\rangle}", "b09 Lawson formula"),
 ("所以百伏级电子显微镜的分辨率能到原子尺度。", "所以百伏级电子的波长在亚纳米量级；要实现原子分辨，通常需要更高的加速电压和像差校正。", "b09 de Broglie"),
],
"b02.json": [
 ("同步辐射的功率随电子能量的四次方增长，所以同样的磁场，把电子加速到更高能量，辐射损失会陡增；这也是为什么下一代环形对撞机要造得那么大——弯得越缓，辐射越少。", "同步辐射的功率在固定磁场下随电子能量的平方增长，在固定弯转半径下随能量的四次方增长；所以把电子加速到更高能量，辐射损失会陡增。这也是为什么下一代环形对撞机要造得那么大——弯得越缓，辐射越少。", "b02 synchrotron"),
 ("加速器的辐射损失随 $\\gamma^4$ 增长", "固定弯转半径时，加速器的辐射损失随 $\\gamma^4$ 增长（固定磁场时为 $\\gamma^2$）", "b02 synchrotron how"),
],
"b05.json": [
 ("密度矩阵的演化由冯·诺依曼方程给出，封闭系统里它保持纯态。", "密度矩阵的演化由冯·诺依曼方程给出；封闭系统的幺正演化保持 $\\mathrm{Tr}\\,\\rho^2$ 不变，纯态保持纯，混合态保持混合。", "b05 density matrix"),
],
"b03.json": [
 ("取以 $2$ 为底时单位为 bit。", "取以 $2$ 为底时单位为 bit，取自然对数时单位为 nat。", "b03 entropy unit"),
 ("热力学熵与之相差一个常数 $S=k_BH$。", "热力学熵与自然对数熵相差 $S=k_BH$；若 $H$ 以 bit 计，则 $S=k_B\\ln2\\,H$。", "b03 entropy relation"),
 ("$$H=-\\sum_i p_i\\ln p_i,\\qquad S=k_BH,", "$$H=-\\sum_i p_i\\ln p_i\\ (\\text{nat}),\\qquad S=k_BH,", "b03 entropy formula"),
],
"b06.json": [
 ("约等于质子直径的千分之一", "约等于质子直径的四百分之一", "b06 GW scale"),
 ("真正独立的是六个演化方程。", "真正独立的是六个方程，其中四个是约束、两个是演化。", "b06 Einstein count"),
],
"b11.json": [
 ("伯努利还解释流量计和机翼升力，但要注意它只沿流线成立、且假设无粘。", "伯努利解释流量计与文丘里效应；机翼升力还要结合环量、攻角与下洗，不能只靠伯努利，而且它只沿流线成立、假设无粘。", "b11 Bernoulli lift"),
],
"b04.json": [
 ("热光服从玻色-爱因斯坦分布，$g^{(2)}(0)=2$", "单模热光服从玻色-爱因斯坦分布，$g^{(2)}(0)=2$（多模热光为 $1+1/M$）", "b04 thermal light"),
],
"links.json": [
 ("=8\\pi G\\,T_{\\mu\\nu}", "=\\frac{8\\pi G}{c^4}\\,T_{\\mu\\nu}", "links L10 c^4"),
],
"quiz.json": [
 ("为什么没有偶次谐波？", "为什么在中点弹拨时偶次谐波很弱？", "quiz Q5 premise"),
 ("但如果弦的中点被强制固定（比如弹拨位置），偶次模式在中点有节点，激发效率极低，所以听起来偶次谐波很弱。", "但在中点弹拨时，弹拨点恰为偶次模式的节点，耦合为零，偶次模式几乎不被激发，听起来就很弱。", "quiz Q5 answer"),
],
"deep.json": [
 ("目前存在约 5% 的「哈勃张力」", "目前存在约 5σ 的「哈勃张力」，两种主流测量给出的 H₀ 相差约 8%", "deep b06 Hubble tension"),
 ("但不同方法给出的值有约 5% 的差异（哈勃张力）", "但不同方法给出的值相差约 8%，显著性约 5σ（哈勃张力）", "deep b10 Hubble tension"),
 ("机翼升力、文丘里管、虹吸都靠这个原理。", "文丘里管、虹吸靠这个原理；机翼升力还需要环量与攻角。", "deep b11 lift"),
 ("包含 12 种费米子、4 种规范玻色子和希格斯粒子。", "包含 12 种费米子、4 类规范玻色子（光子、W/Z、8 种胶子，共 12 个场）和希格斯粒子。", "deep b07 gauge bosons"),
],
}

miss = 0
for name, pairs in changes.items():
    d = load(name)
    for old, new, label in pairs:
        d, n = rep(d, old, new, label)
        if n == 0: miss += 1
    save(name, d)
print("done; misses =", miss)
