#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Round-3 final physics corrections, object-level replacements."""
import json, os

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, "data")

def patch(fn, pairs):
    path = os.path.join(DATA, fn)
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    hit = 0
    def rec(o):
        nonlocal hit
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
    print(fn, "hit", hit, "expected", len(pairs))

patch("b07.json", [
    (r"$$\mathcal{L}\supset\left|\left(\partial_\mu-igA_\mu\right)\phi\right|^2\;\longrightarrow\;\frac{g^2v^2}{2}A_\mu A^\mu$$",
     r"$$\mathcal{L}\supset\left|D_\mu\phi\right|^2\;\longrightarrow\;\frac{g^2v^2}{4}W^+_\mu W^{-\mu}+\frac{(g^2+g'^2)v^2}{8}Z_\mu Z^\mu$$"),
    ("超伙伴质量下限高于当前对撞机能量。",
     "超伙伴质量下限已被推到 TeV 量级，但 LHC 尚未直接找到它们。"),
    (r"中，$\Lambda$ 是标度参数。", r"中，$\mu$ 是重整化标度。"),
])

patch("b02.json", [
    (r"$D_{1n}-D_{2n}=\sigma_f$", r"$D_{2n}-D_{1n}=\sigma_f$"),
    (r"D_{1n}-D_{2n}=\sigma_f", r"D_{2n}-D_{1n}=\sigma_f"),
    (r"$H_{1t}-H_{2t}=K_f$", r"$H_{2t}-H_{1t}=K_f$"),
    (r"H_{1t}-H_{2t}=K_f", r"H_{2t}-H_{1t}=K_f"),
])

patch("b09.json", [
    ("Q 支只在有平行跃迁时出现。",
     r"Q 支只在垂直跃迁（$\Delta\Lambda=\pm1$）时出现；平行跃迁（$\Delta\Lambda=0$）只有 P 支和 R 支。"),
])

patch("b06.json", [
    ("这个方程有十个分量，但比安基恒等式给出四个微分约束，真正独立的是六个方程；在 3+1 分解下，它们表现为四个约束方程和十二个一阶演化方程。",
     "这个方程有十个分量，但比安基恒等式给出四个微分约束，真正独立的是六个方程。若做 3+1 分解，度规的六个空间分量与六个外曲率分量给出四个约束方程和十二个一阶演化方程；这是把二阶演化改写成一阶系统的计数，不要与「六个独立方程」相加。"),
])

patch("b10.json", [
    ("两者目前有轻微张力。", "两者目前有约 5σ、8% 量级的显著张力。"),
])

patch("b14.json", [
    ("把 N 个探测粒子制备成纠缠态，让它们一起去感受待测场，噪声按 $1/\\sqrt N$ 下降；更激进的压缩态在特定参数下可接近 $1/N$；NOON 态配合特定测量也能达到 $1/N$，这叫海森堡极限。",
     "把 N 个探测粒子制备成纠缠态，让它们一起去感受待测场：独立粒子只有 $1/\\sqrt N$ 的标准量子极限，纠缠或压缩态在特定参数下可接近 $1/N$ 的海森堡极限；NOON 态配合特定测量也能达到 $1/N$。"),
])

patch("deep.json", [
    ("斯托克斯参数用四个实数描述偏振态：总强度、线偏振度、圆偏振度、偏振角。",
     "斯托克斯参数用四个实数 $I,Q,U,V$ 描述偏振态：$I$ 是总强度，$Q,U$ 描述线偏振的两个分量，$V$ 描述圆偏振；偏振度和偏振角由它们组合导出。"),
    ("但玻尔兹曼分布只适用于经典可分辨粒子；量子粒子必须用费米-狄拉克或玻色-爱因斯坦分布。",
     "玻尔兹曼分布在量子简并可忽略时也适用于全同粒子；当热波长与粒子间距可比时，必须改用费米-狄拉克或玻色-爱因斯坦分布。"),
    ("相对论情况下，辐射会集中在运动方向前方，形成「前灯效应」，辐射功率也随 γ⁴ 增长。",
     "相对论情况下，辐射会集中在运动方向前方，形成「前灯效应」；固定弯转半径时辐射功率随 γ⁴ 增长，固定磁场时则随 γ² 增长。"),
])

patch("b12.json", [
    (r"矩阵乘积态把系数写成 $\psi_{s_1\dots s_N}=\mathrm{Tr}(A^{s_1}\cdots A^{s_N})$，每个 $A^{s_i}$ 是 $\chi\times\chi$ 矩阵，$\chi$ 是键维。",
     r"矩阵乘积态把系数写成开边界形式 $\psi_{s_1\dots s_N}=L^{s_1}A^{s_2}\cdots A^{s_{N-1}}R^{s_N}$（周期边界则取 $\mathrm{Tr}(A^{s_1}\cdots A^{s_N})$），每个 $A^{s_i}$ 是 $\chi\times\chi$ 矩阵，$\chi$ 是键维。"),
    (r"$$|\psi\rangle=\sum_{s_1\dots s_N}\mathrm{Tr}\left(A^{s_1}\cdots A^{s_N}\right)|s_1\cdots s_N\rangle$$",
     r"$$|\psi\rangle=\sum_{s_1\dots s_N}L^{s_1}A^{s_2}\cdots A^{s_{N-1}}R^{s_N}\,|s_1\cdots s_N\rangle$$"),
])

patch("b05.json", [
    (r"经电压 $V$ 加速的电子波长约为 $1.23/\sqrt{V}$ 纳米（$V$ 以伏特计）：$100$ V 时约 $0.12$ nm，$100$ kV 时约 $3.9$ pm。要实现原子分辨，通常需要更高的加速电压和像差校正。",
     r"低能非相对论近似下，经电压 $V$ 加速的电子波长约为 $1.23/\sqrt{V}$ 纳米（$V$ 以伏特计）：$100$ V 时约 $0.12$ nm；$100$ kV 时相对论修正给出约 $3.7$ pm（非相对论近似给 $3.9$ pm）。要实现原子分辨，通常需要更高的加速电压和像差校正。"),
])

patch("glossary.json", [
    (r"=8\pi G T_{\mu\nu}", r"=\frac{8\pi G}{c^4}T_{\mu\nu}"),
])

patch("b08.json", [
    (r"单位面积简并度为 $eB/h$，总面积 $A$ 时每个能级的总简并度为 $eBA/h$。",
     r"单位面积、每个自旋分支的简并度为 $eB/h$；计入自旋 $1/2$ 时每个朗道能级为 $2eB/h$（自旋分裂被分辨时按分支计）。总面积 $A$ 时每个自旋分支的总简并度为 $eBA/h$。"),
])
