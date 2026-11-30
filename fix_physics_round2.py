#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Round-2 physics corrections, object-level replacement to keep JSON valid."""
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
            nv, k = replace_in(v, old, new)
            out.append(nv)
            n += k
        return out, n
    if isinstance(obj, dict):
        out = {}
        for key, v in obj.items():
            nv, k = replace_in(v, old, new)
            out[key] = nv
            n += k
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
"b07.json": [
 (r"（由 $(g^2v^2/2)A_\mu A^\mu$ 的系数读出）",
  r"（由 $(g^2v^2/4)W^+_\mu W^{-\mu}$ 的系数读出）", "b07 Higgs coefficient"),
 (r"\alpha_s=\alpha_s^{(0)}/[1+\alpha_s^{(0)}\beta_0\ln(Q^2/\Lambda^2)]",
  r"\alpha_s(Q^2)=\alpha_s(\mu^2)/[1+\frac{\beta_0}{4\pi}\alpha_s(\mu^2)\ln(Q^2/\mu^2)]", "b07 alpha_s 4pi"),
 ("破缺能标高于当前对撞机",
  "超伙伴质量下限高于当前对撞机能量", "b07 SUSY scale"),
],
"b09.json": [
 (r"$$\Delta E_{\rm fs}\approx\frac{\alpha^2 E_n}{2n}\left[\frac{n}{j+1/2}-\frac{3}{4}\right],\qquad \nu_{21}\approx1420.405\,\mathrm{MHz}$$",
  r"$$\Delta E_{\rm fs}\approx\frac{\alpha^2 E_n}{n}\left[\frac{1}{j+1/2}-\frac{3}{4n}\right],\qquad \nu_{21}\approx1420.405\,\mathrm{MHz}$$", "b09 fine structure"),
 ("西西弗斯冷却到纳开尔文", "西西弗斯冷却到微开尔文", "b09 Sisyphus temperature"),
],
"b11.json": [
 ("喷雾器、飞机机翼的升力、文丘里流量计都靠这条账",
  "喷雾器、文丘里流量计靠这条账；机翼升力还要靠环量与攻角", "b11 Bernoulli plain"),
],
"b06.json": [
 ("这个方程有十个分量，但比安基恒等式又给出四个约束，真正独立的是六个方程，其中四个是约束、两个是演化。",
  "这个方程有十个分量，但比安基恒等式给出四个微分约束，真正独立的是六个方程；在 3+1 分解下，它们表现为四个约束方程和十二个一阶演化方程。", "b06 Einstein count"),
 ("不同观测给出的 $H_0$ 有轻微分歧，这就是「哈勃张力」。",
  "不同观测给出的 $H_0$ 相差约 8%、显著性约 5σ，这就是「哈勃张力」。", "b06 Hubble tension"),
],
"b02.json": [
 ("高斯定理在引力里同构，把 $\\rho$ 换成质量密度就得到牛顿引力的场方程，这条线一直通到广义相对论。",
  "把电荷换成质量、$1/\\epsilon_0$ 换成 $-4\\pi G$，高斯定理就变成 $\\oint \\mathbf g\\cdot d\\mathbf A=-4\\pi GM$，即牛顿引力的高斯定理；这条线一直通到广义相对论。", "b02 gravity Gauss"),
],
"b04.json": [
 ("$n_2/s'-n_1/s=(n_2-n_1)/R$",
  "$n_2/s'+n_1/s=(n_2-n_1)/R$（$R$ 以凸面朝向入射光为正）", "b04 refraction sign"),
],
"b12.json": [
 ("聚类系数 $C=\\frac{2E}{N(N-1)}$ 衡量“朋友的朋友也是朋友”的程度。",
  "聚类系数衡量“朋友的朋友也是朋友”的程度：局部聚类系数 $C_i=2E_i/[k_i(k_i-1)]$，全局聚类系数是 $3\\times\\text{三角形数}/\\text{连通三元组数}$。", "b12 clustering math"),
 ("$$P(k)\\sim k^{-\\gamma},\\qquad C=\\frac{2E}{N(N-1)}$$",
  "$$P(k)\\sim k^{-\\gamma},\\qquad C_i=\\frac{2E_i}{k_i(k_i-1)}$$", "b12 clustering formula"),
],
"b03.json": [
 ("适用：与热浴平衡的经典或可分辨粒子。",
  "适用：与热浴平衡、量子简并可忽略的经典极限。", "b03 Boltzmann scope"),
 ("单个分子每秒撞墙几十亿次",
  "单个分子每秒与其他分子碰撞几十亿次", "b03 collision rate"),
],
"b08.json": [
 ("每个能级的简并度为 $eB/h$",
  "单位面积简并度为 $eB/h$，总面积 $A$ 时每个能级的总简并度为 $eBA/h$", "b08 Landau degeneracy"),
 ("由贝里曲率与贝里联络的积分决定",
  "由时间反演极化或 Wilson loop 的 $Z_2$ 不变量决定", "b08 Z2 invariant"),
],
"b05.json": [
 ("经电压 $V$ 加速的电子波长约为 $1.23/\\sqrt{V}$ 纳米（$V$ 以伏特计），所以百伏级电子的波长在亚纳米量级；要实现原子分辨，通常需要更高的加速电压和像差校正。",
  "经电压 $V$ 加速的电子波长约为 $1.23/\\sqrt{V}$ 纳米（$V$ 以伏特计）：$100$ V 时约 $0.12$ nm，$100$ kV 时约 $3.9$ pm。要实现原子分辨，通常需要更高的加速电压和像差校正。", "b05 de Broglie voltage"),
],
"b14.json": [
 ("更激进的压缩态或 NOON 态能把精度推到 $1/N$，这叫海森堡极限。",
  "更激进的压缩态在特定参数下可接近 $1/N$；NOON 态配合特定测量也能达到 $1/N$，这叫海森堡极限。", "b14 Heisenberg limit"),
 ("纠缠或压缩态可到 $\\Delta\\theta\\propto1/N$（海森堡极限）",
  "压缩态在特定参数下、或 NOON 态配合特定测量，可接近 $\\Delta\\theta\\propto1/N$（海森堡极限）", "b14 Heisenberg math"),
],
"deep.json": [
 ("包含 12 种费米子、4 类规范玻色子（光子、W/Z、8 种胶子，共 12 个场）和希格斯粒子。",
  "包含 12 种费米子、12 种规范玻色子（光子、W±、Z、8 种胶子）和希格斯粒子。", "deep b07 gauge bosons"),
 ("它预言了 W、Z、顶夸克、希格斯粒子的质量，实验都找到了。",
  "它给出 W、Z 质量与耦合的关系；顶夸克与希格斯质量由实验测定后纳入参数，这些粒子都已被实验找到。", "deep b07 mass prediction"),
],
}

miss = 0
for name, pairs in changes.items():
    d = load(name)
    for old, new, label in pairs:
        d, n = rep(d, old, new, label)
        if n == 0:
            miss += 1
    save(name, d)
print("done; misses =", miss)
