#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fix the eight physics statements audited by ChatGPT on 2026-11-30."""
import json, os

ROOT = os.path.dirname(os.path.abspath(__file__))

def load(p):
    with open(os.path.join(ROOT, p), encoding="utf-8") as f:
        return json.load(f)

def save(p, obj):
    with open(os.path.join(ROOT, p), "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write("\n")

def patch(path, name, field, old, new):
    d = load(path)
    hit = False
    for n in d["nodes"]:
        if n["name"] == name:
            assert old in n[field], (path, name, field, "OLD NOT FOUND")
            n[field] = n[field].replace(old, new)
            hit = True
    assert hit, (path, name, "NODE NOT FOUND")
    save(path, d)

# 1 Schwarzschild redshift: 1+z vs observed infinite wavelength
patch("data/b06.json", "施瓦西解与黑洞", "math",
    "视界处的引力红移因子趋于零，远处观察者看到的光子波长被无限拉长；掉入者的固有时却是有限的。",
    "对静止发射者，远处静止观察者测得的引力红移满足 $1+z=(1-r_s/r)^{-1/2}$；发射位置趋近视界时红移趋于无穷、频率趋于零，但这是视界外信号的渐近行为，不是实际接收到无限波长的光。自由落体观察者可在有限固有时内穿越视界；用 Kruskal–Szekeres 坐标可消除视界处的坐标奇异性。")

# 2 Renormalization: scheme-dependent notation; beta function model scope
patch("data/b07.json", "重整化与有效场论", "math",
    "裸参数与重整化参数通过反常量 $\\delta Z$ 联系，例如 $\\phi_0=Z_\\phi^{1/2}\\phi$、$m_0^2=m^2+\\delta m^2$。重整化群方程 $\\mu\\,d g/d\\mu=\\beta(g)$ 决定耦合随能标的跑动，固定点 $\\beta(g_*)=0$ 对应标度不变。截断依赖被吸收进参数后，物理量对截断不敏感；有效场论按能标展开，高维算符的系数被 $1/\\Lambda$ 压低，低能实验只敏感于少数低维算符。",
    "场重整化写作 $\\phi_B=Z_\\phi^{1/2}\\phi_R$；质量可用 $m_B^2=Z_m m_R^2$ 或加性反项 $m_B^2=m_R^2+\\delta m^2$（依赖方案）。重整化群方程 $\\beta(g)=\\mu\\,dg/d\\mu$ 的具体形式取决于模型、规范群、物质内容与方案；非阿贝尔规范理论的一圈项通常为负，这是渐近自由的来源。固定点 $\\beta(g_*)=0$ 对应标度不变；有效场论按能标展开，高维算符的系数被 $1/\\Lambda$ 压低。")
patch("data/b07.json", "重整化与有效场论", "formula",
    "$$\\mu\\frac{dg}{d\\mu}=\\beta(g),\\qquad \\beta(g)=-\\beta_0\\frac{g^3}{16\\pi^2}+O(g^5)$$",
    "$$\\beta(g)=\\mu\\frac{dg}{d\\mu},\\qquad \\beta_{\\rm QCD}(g)=-\\frac{g^3}{16\\pi^2}\\left(11-\\frac{2}{3}N_f\\right)+O(g^5)$$")

# 3 BCS: single-spin density of states + weak-coupling conditions
patch("data/b08.json", "超导与 BCS 理论", "math",
    "BCS 理论里，电子通过声子交换形成动量相反、自旋相反的库珀对，配对势 $\\Delta$ 打开能隙。临界温度 $k_BT_c\\approx1.13\\,\\hbar\\omega_D\\,e^{-1/(N(0)V)}$，$\\omega_D$ 是德拜频率，$N(0)$ 是费米面态密度，$V$ 是吸引耦合。零温能隙 $\\Delta(0)\\approx1.76\\,k_BT_c$。",
    "在标准弱耦合、各向同性 s 波 BCS 理论中，电子通过声子交换形成动量相反、自旋相反的库珀对，配对势 $\\Delta$ 打开能隙。临界温度 $k_BT_c\\approx1.13\\,\\hbar\\omega_D\\,e^{-1/(N(0)V)}$，其中 $N(0)$ 是费米能级处的单自旋态密度（若用包含两个自旋的总态密度，指数应写成 $2/[N_{\\rm total}(0)V]$），$V$ 是吸引耦合，$\\omega_D$ 是德拜频率；适用条件是 $N(0)V\\ll1$、声子介导、各向同性 s 波。零温能隙 $\\Delta(0)\\approx1.76\\,k_BT_c$；强耦合与非常规超导不能直接套用。")

# 4 Surface code: empirical scaling with prefactor, threshold model-dependent, odd d common not absolute
patch("data/b14.json", "量子纠错与表面码", "math",
    "稳定子码由一组相互对易的 Pauli 算子 $S_i$ 定义，编码空间是它们的 $+1$ 本征空间。错误 $E$ 把状态推出编码空间，测校验子 $S_i$ 读出错误模式。表面码的距离为 $d$ 时，逻辑错误率大致按 $(p/p_{th})^{(d+1)/2}$ 下降，阈值 $p_{th}$ 在 $10^{-2}$ 量级（具体数值依赖噪声模型）。",
    "稳定子码由一组相互对易的 Pauli 算子 $S_i$ 定义，编码空间是它们的 $+1$ 本征空间。错误 $E$ 把状态推出编码空间，测校验子 $S_i$ 读出错误模式。表面码在阈值以下，逻辑错误率通常随码距指数下降，常用经验标度为 $p_L\\approx A(p/p_{\\rm th})^{(d+1)/2}$；前置系数 $A$ 与阈值 $p_{\\rm th}$ 取决于噪声模型、解码器与码结构（电路级噪声阈值约 $0.5\\%$–$1\\%$，简化模型可更高）。奇数码距是常见设计选择，但不是绝对要求。")
patch("data/b14.json", "量子纠错与表面码", "formula",
    "$$p_{L}\\sim\\left(\\frac{p}{p_{th}}\\right)^{(d+1)/2},\\qquad d\\ \\text{odd}$$",
    "$$p_L\\approx A\\left(\\frac{p}{p_{\\rm th}}\\right)^{(d+1)/2},\\qquad d\\ \\text{odd (common)}$$")

# 5 Decoherence: off-diagonals suppressed, not exactly zero; decoherence != collapse
patch("data/b05.json", "测量问题与退相干", "math",
    "系统与环境的总态写成 $|\\Psi\\rangle=\\sum_i c_i|s_i\\rangle|E_i\\rangle$，环境态近似正交 $\\langle E_i|E_j\\rangle\\approx\\delta_{ij}$。对系统取偏迹，约化密度矩阵变为 $\\hat\\rho_S=\\sum_i|c_i|^2|s_i\\rangle\\langle s_i|$，非对角干涉项消失。退相干时标 $\\tau_D$ 随系统自由度与环境耦合迅速缩短，宏观物体可短到难以观测。坍缩是否真实发生，不同解释仍各执一词。",
    "系统与环境的总态写成 $|\\Psi\\rangle=\\sum_i c_i|s_i\\rangle|E_i\\rangle$。对系统取偏迹得 $\\hat\\rho_S=\\sum_{ij}c_ic_j^*\\langle E_j|E_i\\rangle|s_i\\rangle\\langle s_j|$；当环境态近似正交 $\\langle E_i|E_j\\rangle\\approx\\delta_{ij}$ 时，非对角项被强烈抑制（近似而非严格为零）。退相干时标 $\\tau_D$ 随系统自由度与环境耦合迅速缩短，宏观物体可短到难以观测。退相干不等于波函数坍缩，也不能单独解释单次测量为何得到确定结果。")
patch("data/b05.json", "测量问题与退相干", "formula",
    "$$\\hat\\rho_S=\\mathrm{Tr}_E|\\Psi\\rangle\\langle\\Psi|=\\sum_i|c_i|^2|s_i\\rangle\\langle s_i|,\\qquad \\langle E_i|E_j\\rangle\\approx\\delta_{ij}$$",
    "$$\\hat\\rho_S=\\mathrm{Tr}_E|\\Psi\\rangle\\langle\\Psi|=\\sum_{ij}c_ic_j^*\\langle E_j|E_i\\rangle|s_i\\rangle\\langle s_j|\\;\\approx\\;\\sum_i|c_i|^2|s_i\\rangle\\langle s_i|\\quad(\\langle E_j|E_i\\rangle\\approx\\delta_{ij})$$")

# 6 Dark energy: mass vs energy density; avoid double counting Lambda; model-dependent Omega
patch("data/b10.json", "暗能量与宇宙学常数", "math",
    "暗能量的状态方程 $w=p/(\\rho c^2)$，宇宙学常数对应 $w=-1$，能量密度 $\\rho_\\Lambda=\\Lambda c^2/(8\\pi G)$ 不随膨胀稀释。加速度方程 $\\ddot a/a=-\\frac{4\\pi G}{3}(\\rho+3p/c^2)+\\Lambda c^2/3$，当 $\\rho+3p/c^2<0$ 时膨胀加速。观测给出 $\\Omega_\\Lambda\\approx0.68$、$\\Omega_m\\approx0.32$，两者相加接近一。",
    "暗能量的状态方程 $w=p/(\\rho c^2)$，其中 $\\rho$ 是质量密度；宇宙学常数对应 $w=-1$，等效质量密度 $\\rho_\\Lambda=\\Lambda c^2/(8\\pi G)$（若用能量密度则为 $\\varepsilon_\\Lambda=\\Lambda c^4/(8\\pi G)$）不随膨胀稀释。加速度方程 $\\ddot a/a=-\\frac{4\\pi G}{3}(\\rho+3p/c^2)+\\Lambda c^2/3$，这里 $\\rho,p$ 是物质与辐射的总质量密度和压强；若把 $\\Lambda$ 当作 $w=-1$ 的流体并入 $\\rho$，就不应再单独加 $\\Lambda$ 项，否则重复计算。观测在平直 $\\Lambda$CDM 下给出 $\\Omega_\\Lambda\\approx0.685$、$\\Omega_m\\approx0.315$，数值依赖模型与数据组合。")
patch("data/b10.json", "暗能量与宇宙学常数", "formula",
    "$$w=\\frac{p}{\\rho c^2},\\qquad \\rho_\\Lambda=\\frac{\\Lambda c^2}{8\\pi G}$$",
    "$$w=\\frac{p}{\\rho c^2},\\qquad \\rho_\\Lambda=\\frac{\\Lambda c^2}{8\\pi G},\\qquad \\varepsilon_\\Lambda=\\frac{\\Lambda c^4}{8\\pi G}$$")

print("physics audit fixes applied")
