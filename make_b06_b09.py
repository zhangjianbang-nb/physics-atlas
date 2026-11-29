#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate data/b06.json and data/b09.json with valid JSON escaping."""
import json

b06 = {
    "id": "b06",
    "num": "06",
    "title": "相对论与引力",
    "subtitle": "Relativity & Gravitation · 从光速不变到黑洞",
    "intro": "这一支从伽利略的相对性出发，走到爱因斯坦的弯曲时空。先问一个看似简单的问题：如果所有惯性系都等价，为什么光速却对所有观察者都一样？答案逼我们放弃绝对的 simultaneity，把时间和空间编成一张四维布。接着，等效原理把引力从「力」变成「几何」：自由落体只是沿测地线滑行，潮汐才是真正的曲率。于是爱因斯坦方程把物质与几何绑在一起，施瓦西解给出黑洞，引力波把时空的涟漪送到探测器，弗里德曼方程把整座宇宙变成一条尺度因子随时间的曲线。它上承经典力学与电磁学，下接天体物理、宇宙学与量子引力；读的时候带着一个问题：引力为什么偏偏是几何？",
    "nodes": [
        {
            "name": "狭义相对论两条公设",
            "alias": "Special Relativity Postulates、光速不变",
            "plain": "想象你在一列匀速行驶的火车里松手放下一颗球：球相对你竖直下落，和站在站台上做同样实验没有区别。没有任何力学实验能告诉你自己是否在匀速运动，这就是相对性原理。爱因斯坦把它推广到全部物理定律，再加上第二条：真空中的光速对所有惯性观察者都相同，与光源怎么运动无关。第二条最反直觉——你追一束光，永远追不上，光速仍是 c。两条合起来迫使时间与空间变成相对的，麦克斯韦方程在所有惯性系里保持同一形式。",
            "math": "设惯性系 $S$ 与 $S'$ 的相对速度为 $v$。光速不变要求 $c$ 不随光源速度改变；伽利略变换 $x'=x-vt$ 会给出 $c'=c-v$，与实验矛盾。洛伦兹变换保留时空间隔 $ds^2=c^2dt^2-dx^2$ 不变，是满足两条公设的运动学。",
            "formula": "$$c=\\frac{1}{\\sqrt{\\varepsilon_0\\mu_0}},\\qquad ds^2=c^2dt^2-dx^2-dy^2-dz^2$$",
            "how": "GPS 卫星每天要修正约 38 微秒的相对论钟差；粒子加速器的磁铁按相对论动量而非牛顿动量设计。它也是量子场论中洛伦兹协变性的起点：场方程必须在洛伦兹变换下保持形式。",
            "sim": "lightclock",
            "books": [
                {"id": "8db2f5c34d", "p": "第1章"},
                {"id": "f5e21b028f", "p": "第1章"},
                {"id": "5ad4f1f480", "p": "相关章节"}
            ]
        },
        {
            "name": "洛伦兹变换与同时性",
            "alias": "Lorentz Transformation、同时性的相对性",
            "plain": "一列火车穿过站台，车头和车尾同时被闪电击中。站台上的观察者说两道光同时到达中点；车里的乘客却先看到车头的光，因为他在向车头方向运动。谁对？都对。 simultaneity 不是绝对的，它取决于观察者的运动状态。洛伦兹变换把时间与空间像旋转一样混在一起：一个参照系里的「同时」，在另一个参照系里变成「先此后彼」。不变量不再是长度或时间，而是四维时空间隔。",
            "math": "沿 $x$ 方向以速度 $v$ 运动，记 $\\beta=v/c$、$\\gamma=1/\\sqrt{1-\\beta^2}$。变换为 $ct'=\\gamma(ct-\\beta x)$、$x'=\\gamma(x-\\beta ct)$。在 $S$ 中同时（$\\Delta t=0$）的两事件，在 $S'$ 中时间差 $\\Delta t'=-\\gamma\\beta\\Delta x/c$，间隔越远越不同时。",
            "formula": "$$\\begin{aligned}ct'&=\\gamma(ct-\\beta x)\\\\ x'&=\\gamma(x-\\beta ct)\\end{aligned},\\qquad \\gamma=\\frac{1}{\\sqrt{1-v^2/c^2}}$$",
            "how": "对钟协议、粒子衰变长度、GPS 时间同步都依赖这套变换；在量子场论里，洛伦兹群的表示决定粒子自旋的分类。它也是理解「双生子佯谬」的几何基础：不同世界线长度不同。",
            "books": [
                {"id": "8db2f5c34d", "p": "第1章"},
                {"id": "6257fa3c74", "p": "第2章"}
            ]
        },
        {
            "name": "时间膨胀与长度收缩",
            "alias": "Time Dilation & Length Contraction、钟慢尺缩",
            "plain": "宇宙线在大气层高处撞出 μ 子，它在自己参考系里只活 2.2 微秒，却常能到达地面。地面观察者说它的钟走得慢；μ 子说大气层被压扁了。两种说法描述同一件事。光钟把这件事画得很清楚：光子在两面镜子间来回，钟一运动，光路变成斜线，走得更长，于是「一次滴答」更久。速度到 0.9c 时 γ≈2.29，到 0.99c 时 γ≈7.09。",
            "math": "固有时间 $\\Delta\\tau$ 与实验室时间满足 $\\Delta t=\\gamma\\Delta\\tau$；沿运动方向的长度 $L=L_0/\\gamma$。$\\gamma\\ge1$，$v\\ll c$ 时回到牛顿。时间膨胀是相互的：双方都看对方钟慢，根源是同时性不同；双生子佯谬的破解在于加速的一方换过惯性系。",
            "formula": "$$\\Delta t=\\gamma\\Delta t_0,\\qquad L=\\frac{L_0}{\\gamma},\\qquad \\gamma=\\frac{1}{\\sqrt{1-v^2/c^2}}$$",
            "how": "宇宙线 μ 子、存储环粒子寿命、GPS 都是实测；设计高速飞行器与卫星时要把钟差当系统误差处理。它也是相对论性多普勒效应与粒子衰变寿命延长的基础。",
            "sim": "lightclock",
            "books": [
                {"id": "8db2f5c34d", "p": "第1章"},
                {"id": "f5e21b028f", "p": "第1章"}
            ]
        },
        {
            "name": "四维矢量与能量动量",
            "alias": "Four-Vectors、能量动量四矢量",
            "plain": "能量和动量原本是两本账，相对论把它们合成一本：时间分量是 E/c，空间分量是 p。洛伦兹变换让它们像 x 与 t 一样互相旋转。这个四维矢量的「长度」是静止质量，E²−p²c²=m²c⁴，所有惯性系都同意。于是无质量的光子也能有动量 p=E/c；低速时动能退回 p²/2m。四维动量让碰撞、衰变、加速器的能量账变得整洁。",
            "math": "四维动量 $p^\\mu=(E/c,\\mathbf p)$，采用 $(+,-,-,-)$ 号差。不变量 $p_\\mu p^\\mu=m^2c^2$。对光子 $m=0$，$E=pc$。四维力 $K^\\mu=dp^\\mu/d\\tau$ 描述加速；能量动量张量 $T^{\\mu\\nu}$ 是它的连续介质版本。",
            "formula": "$$p^\\mu=(E/c,\\mathbf p),\\qquad E^2-p^2c^2=m^2c^4,\\qquad E=\\gamma mc^2$$",
            "how": "对撞机的能量—动量守恒、PET 正电子湮灭、宇宙线簇射都用四维动量记账；它是相对论性流体与场论能量动量张量的原型。引力场中的守恒律也写成 $\\nabla_\\mu T^{\\mu\\nu}=0$。",
            "books": [
                {"id": "8db2f5c34d", "p": "第1章"},
                {"id": "f5e21b028f", "p": "第2章"}
            ]
        },
        {
            "name": "等效原理",
            "alias": "Equivalence Principle、引力=几何",
            "plain": "一间没有窗的电梯里，你感到脚底被地板压住。电梯是静止在地球表面，还是在深空里以 9.8 米每二次方秒加速？任何局部实验都分不出来。爱因斯坦把这个事实升格为等效原理：惯性质量等于引力质量，引力可以在局部被自由落体「变换掉」。电梯自由下落时，里面的苹果和电梯一起加速，你反而飘起来。于是引力不再是牛顿意义下的力，而是时空的几何。",
            "math": "弱等效原理要求 $m_{\\rm inert}=m_{\\rm grav}$，自由落体加速度与质量、成分无关。强等效原理把局部物理定律也纳入。数学上，总可选取局部惯性系使 $g_{\\mu\\nu}\\approx\\eta_{\\mu\\nu}$、$\\Gamma^\\lambda_{\\mu\\nu}\\approx0$，潮汐效应要到二阶才显现。",
            "formula": "$$m_{\\rm inert}a=m_{\\rm grav}g,\\qquad g_{\\mu\\nu}(x)=\\eta_{\\mu\\nu}+O\\left((x-x_0)^2\\right)$$",
            "how": "扭秤与月球激光测距把等效原理检验到 $10^{-13}$ 量级；它是广义相对论的公设，也是「引力不是力」的现代表述。GPS 的引力红移修正直接来自这里，原子干涉仪则用它测量重力梯度。",
            "books": [
                {"id": "f5e21b028f", "p": "第1章"},
                {"id": "6257fa3c74", "p": "第1章"}
            ]
        },
        {
            "name": "弯曲时空与度规",
            "alias": "Curved Spacetime & Metric、gμν",
            "plain": "在球面上画三角形，内角和大于 180 度；在马鞍面上小于 180 度。弯曲不必从外面看，住在曲面里的人用尺子和光线就能测出来。广义相对论把引力解释成时空的弯曲：度规 gμν 是每个点上的「尺子」，定义距离与时间。不同高度的钟走得不一样快，因为 gtt 不同。度规取代了引力势：不是一个函数，而是十个，既编码曲率，也编码参考系的拖曳。",
            "math": "时空间隔 $ds^2=g_{\\mu\\nu}dx^\\mu dx^\\nu$，度规对称，10 个独立分量。弱场静态近似 $g_{00}\\approx-(1+2\\Phi/c^2)$，牛顿势 $\\Phi$ 由此出现。固有时 $d\\tau=\\sqrt{-ds^2}/c$，不同世界线的固有时一般不同。",
            "formula": "$$ds^2=g_{\\mu\\nu}dx^\\mu dx^\\nu,\\qquad g_{00}\\approx-\\left(1+\\frac{2\\Phi}{c^2}\\right)$$",
            "how": "GPS 的引力红移、引力透镜、黑洞阴影观测都靠度规；数值相对论求解的正是 $g_{\\mu\\nu}$ 的演化。它与微分几何的流形、联络是同一套语言，也是引力波振幅 $h_{\\mu\\nu}$ 的背景。",
            "books": [
                {"id": "c8b9cf52bc", "p": "第2章"},
                {"id": "eeeba33c24", "p": "第1章"},
                {"id": "5ad4f1f480", "p": "相关章节"}
            ]
        },
        {
            "name": "测地线与 Christoffel 符号",
            "alias": "Geodesics & Christoffel Symbols、联络",
            "plain": "从东京飞洛杉矶，飞机走的是大圆——球面上最短的路径，看起来却像绕远。弯曲时空里的自由粒子也走「最直」的世界线，叫测地线。Christoffel 符号告诉你，当你沿路径移动时，坐标基矢怎样悄悄转动，所以它像一种惯性力：在一点总能选局部惯性系让它为零，但在整片区域消不掉。把这点残余的「转不动」量出来，就是曲率。",
            "math": "测地线方程 $\\frac{d^2x^\\mu}{d\\tau^2}+\\Gamma^\\mu_{\\alpha\\beta}\\frac{dx^\\alpha}{d\\tau}\\frac{dx^\\beta}{d\\tau}=0$。Christoffel 符号 $\\Gamma^\\mu_{\\alpha\\beta}=\\frac12 g^{\\mu\\nu}(\\partial_\\alpha g_{\\nu\\beta}+\\partial_\\beta g_{\\nu\\alpha}-\\partial_\\nu g_{\\alpha\\beta})$，它不是张量，坐标变换下会多出非齐次项。",
            "formula": "$$\\frac{d^2x^\\mu}{d\\tau^2}+\\Gamma^\\mu_{\\alpha\\beta}\\frac{dx^\\alpha}{d\\tau}\\frac{dx^\\beta}{d\\tau}=0,\\qquad \\Gamma^\\mu_{\\alpha\\beta}=\\frac12 g^{\\mu\\nu}\\left(\\partial_\\alpha g_{\\nu\\beta}+\\partial_\\beta g_{\\nu\\alpha}-\\partial_\\nu g_{\\alpha\\beta}\\right)$$",
            "how": "卫星轨道、光线偏折、引力波传播都解测地线；数值相对论里，测地线追踪是提取黑洞阴影和光子环的标准工具。它把「惯性」从力变成了几何，也是宇宙学中红移—距离关系的出发点。",
            "books": [
                {"id": "c8b9cf52bc", "p": "第3章"},
                {"id": "eeeba33c24", "p": "第2章"}
            ]
        },
        {
            "name": "曲率张量与爱因斯坦方程",
            "alias": "Riemann Curvature & Einstein Equation、场方程",
            "plain": "把一个矢量沿闭合回路平行移动一圈，回到起点时它可能转了角度。这个转角就是曲率，被黎曼张量完整记录。把黎曼张量缩并两次，得到里奇张量和曲率标量；爱因斯坦猜出最简单的方程：左边是几何，右边是物质的能量动量。物质告诉时空怎么弯，时空告诉物质怎么走。比安基恒等式保证右边自动守恒，所以场方程不会与能量守恒冲突。",
            "math": "黎曼张量 $R^\\rho_{\\ \\sigma\\mu\\nu}=\\partial_\\mu\\Gamma^\\rho_{\\nu\\sigma}-\\partial_\\nu\\Gamma^\\rho_{\\mu\\sigma}+\\Gamma^\\rho_{\\mu\\lambda}\\Gamma^\\lambda_{\\nu\\sigma}-\\Gamma^\\rho_{\\nu\\lambda}\\Gamma^\\lambda_{\\mu\\sigma}$。里奇张量 $R_{\\mu\\nu}=R^\\rho_{\\ \\mu\\rho\\nu}$，标量 $R=g^{\\mu\\nu}R_{\\mu\\nu}$。爱因斯坦张量 $G_{\\mu\\nu}=R_{\\mu\\nu}-\\frac12Rg_{\\mu\\nu}$ 满足 $\\nabla^\\mu G_{\\mu\\nu}=0$。",
            "formula": "$$R_{\\mu\\nu}-\\frac12Rg_{\\mu\\nu}=\\frac{8\\pi G}{c^4}T_{\\mu\\nu},\\qquad \\nabla^\\mu G_{\\mu\\nu}=0$$",
            "how": "宇宙学、黑洞、引力波都从这条方程出发；真空解 $R_{\\mu\\nu}=0$ 给出施瓦西与克尔度规。量子引力要解决的正是它在高能下的修正，而数值相对论把 $G_{\\mu\\nu}=8\\pi T_{\\mu\\nu}$ 当作演化方程来解。",
            "books": [
                {"id": "c8b9cf52bc", "p": "第4章"},
                {"id": "eeeba33c24", "p": "第3章"},
                {"id": "5ad4f1f480", "p": "相关章节"}
            ]
        },
        {
            "name": "施瓦西解与黑洞",
            "alias": "Schwarzschild Solution & Black Hole、事件视界",
            "plain": "把一个球对称质量放在原点，真空场方程给出施瓦西度规。到 r=2GM/c² 处，时间项的系数变成零，径向项的系数发散：这就是事件视界。视界以内，任何光都逃不出去。太阳的施瓦西半径约 3 公里，地球约 9 毫米。掉进去的观察者自己觉得时间正常，远处的观察者却看到他的钟越走越慢、光越拉越红，最后冻结在视界上。",
            "math": "施瓦西度规 $ds^2=-(1-r_s/r)c^2dt^2+\\frac{dr^2}{1-r_s/r}+r^2d\\Omega^2$，$r_s=2GM/c^2$。$r=r_s$ 是坐标奇点，曲率标量 $R^{\\mu\\nu\\rho\\sigma}R_{\\mu\\nu\\rho\\sigma}=48G^2M^2/(c^4r^6)$ 只在 $r=0$ 发散。视界处的引力红移因子趋于零。",
            "formula": "$$ds^2=-\\left(1-\\frac{r_s}{r}\\right)c^2dt^2+\\frac{dr^2}{1-r_s/r}+r^2\\left(d\\theta^2+\\sin^2\\theta\\,d\\phi^2\\right),\\qquad r_s=\\frac{2GM}{c^2}$$",
            "how": "EHT 拍到的 M87* 与 Sgr A* 阴影、LIGO 并合波形都依赖施瓦西或克尔解；它也是检验量子引力与信息悖论的舞台。轨道仿真里，初始横向速度决定圆轨道、椭圆或逃逸，正是这套度规的牛顿极限。",
            "sim": "orbit",
            "books": [
                {"id": "5ad4f1f480", "p": "相关章节"},
                {"id": "f5e21b028f", "p": "第9章"},
                {"id": "c8b9cf52bc", "p": "第6章"}
            ]
        },
        {
            "name": "引力波",
            "alias": "Gravitational Waves、时空涟漪",
            "plain": "两个黑洞互相绕转，越转越近，把时空搅得像被敲响的钟。涟漪以光速传播，到达 LIGO 时把一条四公里长的臂拉长、另一条压短，形变只有 10⁻²¹，约等于质子直径的千分之一。2015 年人类第一次听到这声「啁啾」。波形里编码着黑洞的质量与自旋，最后的铃宕则告诉我们新黑洞长什么样。广义相对论预言两种偏振，辐射由四极矩主导。",
            "math": "弱场下 $g_{\\mu\\nu}=\\eta_{\\mu\\nu}+h_{\\mu\\nu}$，$|h|\\ll1$。横向无迹规范中 $\\Box\\bar h_{\\mu\\nu}=0$，波速为 $c$。应变 $h\\sim\\frac{2G}{c^4}\\frac{\\ddot Q}{r}$，四极辐射功率 $P\\sim\\frac{G}{c^5}\\dddot Q^2$（量级）。",
            "formula": "$$\\Box\\bar h_{\\mu\\nu}=0,\\qquad h_+\\sim\\frac{G}{c^4}\\frac{\\ddot I_{xx}-\\ddot I_{yy}}{r},\\qquad h_\\times\\sim\\frac{2G}{c^4}\\frac{\\ddot I_{xy}}{r}$$",
            "how": "LIGO/Virgo/KAGRA 把引力波当标准汽笛测哈勃常数；脉冲星计时阵列探测纳赫兹背景。它是唯一能直接「听」黑洞并合的信道，也是检验强场引力的实验室。",
            "books": [
                {"id": "5ad4f1f480", "p": "相关章节"},
                {"id": "c8b9cf52bc", "p": "第7章"}
            ]
        },
        {
            "name": "弗里德曼方程与宇宙膨胀",
            "alias": "Friedmann Equation、宇宙学",
            "plain": "哈勃发现星系在退行，越远越快。把宇宙看成均匀各向同性的流体，广义相对论给出一个尺度因子 a(t)，描述整座宇宙如何伸缩。弗里德曼方程把膨胀速率与能量密度、曲率、宇宙学常数放在一起。物质密度随 a⁻³ 稀释，辐射随 a⁻⁴，暗能量却不变——所以宇宙可以从减速膨胀切换到加速膨胀。同一个方程还预言了热大爆炸和宇宙微波背景的声学峰。",
            "math": "弗里德曼方程 $\\left(\\frac{\\dot a}{a}\\right)^2=\\frac{8\\pi G}{3}\\rho-\\frac{kc^2}{a^2}+\\frac{\\Lambda c^2}{3}$。连续性方程 $\\dot\\rho+3\\frac{\\dot a}{a}(\\rho+p/c^2)=0$。红移与尺度因子的关系 $1+z=a(t_0)/a(t_e)$。",
            "formula": "$$\\left(\\frac{\\dot a}{a}\\right)^2=\\frac{8\\pi G}{3}\\rho-\\frac{kc^2}{a^2}+\\frac{\\Lambda c^2}{3},\\qquad 1+z=\\frac{a(t_0)}{a(t_e)}$$",
            "how": "宇宙学参数 $H_0$、$\\Omega_m$、$\\Omega_\\Lambda$ 由超新星、BAO、CMB 联合拟合；它把粒子物理的早期宇宙与天文观测接起来。暗能量的本质仍是开放问题，也是当前宇宙学最大的张力来源之一。",
            "books": [
                {"id": "5ad4f1f480", "p": "相关章节"},
                {"id": "478abe4531", "p": "相关章节"}
            ]
        },
        {
            "name": "相对论的实验检验",
            "alias": "Tests of Relativity、精密检验",
            "plain": "相对论不是哲学思辨，而是精密科学。存储环里的 μ 子寿命验证时间膨胀；飞机与卫星上的原子钟验证引力红移；水星近日点每世纪多进动 43 角秒，验证弯曲轨道；1919 年日食观测验证光线偏折；雷达回波验证夏皮罗延迟；2015 年 LIGO 直接探测引力波；2019 年事件视界望远镜拍到黑洞阴影。每一项检验都瞄准度规的不同项。",
            "math": "水星近日点进动每世纪约 $43''$，来自施瓦西度规的后牛顿项。引力红移 $\\Delta\\nu/\\nu\\approx\\Delta\\Phi/c^2$。光线偏折 $\\delta\\theta=4GM/(c^2b)$。夏皮罗延迟 $\\Delta t\\approx\\frac{4GM}{c^3}\\ln\\frac{4r_1r_2}{b^2}$。",
            "formula": "$$\\delta\\theta=\\frac{4GM}{c^2b},\\qquad \\frac{\\Delta\\nu}{\\nu}\\approx\\frac{\\Delta\\Phi}{c^2},\\qquad \\Delta t\\approx\\frac{4GM}{c^3}\\ln\\frac{4r_1r_2}{b^2}$$",
            "how": "这些检验把广义相对论推到强场和宇宙学尺度，同时它们也是寻找偏离标准引力（修改引力、额外维度）的窗口。GPS 每天 38 微秒的修正，就是工程版的相对论检验。",
            "books": [
                {"id": "f5e21b028f", "p": "第10章"},
                {"id": "8db2f5c34d", "p": "相关章节"},
                {"id": "5ad4f1f480", "p": "相关章节"}
            ]
        }
    ]
}

b09 = {
    "id": "b09",
    "num": "09",
    "title": "原子分子与等离子体",
    "subtitle": "Atomic, Molecular & Plasma Physics · 从光谱到聚变",
    "intro": "这一支是量子力学最接地气的实验室：原子发光、分子振动、激光、原子钟，都是能级跃迁的工程化。先看氢原子的离散光谱，再往里走一层，看精细结构与超精细结构怎样把一条线劈成几条；然后从原子到分子，振动与转动把化学键变成可测的弹簧。后半段离开单个粒子，进入等离子体：带电粒子的集体行为、磁流体力学、托卡马克与惯性约束聚变。它把量子力学、电磁学、统计物理和天体物理串在一起；读的时候带着一个问题：离散的能级怎样变成可观测的谱线，人类又怎样把上亿度的等离子体关进笼子？",
    "nodes": [
        {
            "name": "原子结构与光谱",
            "alias": "Atomic Structure & Spectra、巴尔末系",
            "plain": "把氢气充进放电管，它会发出几条锐利的亮线，而不是连续彩虹。巴尔末系在 656、486、434 纳米处排成一支向短波方向收紧的队伍，像梯子的横档越来越密。玻尔模型第一次算对了间距：能级按负的 1/n² 排布，n 越大越靠近零。量子力学把轨道换成波函数，但梯子还在。每种元素都有独特的谱线指纹，天文学家就是这样知道恒星里有什么。",
            "math": "氢原子能级 $E_n=-\\frac{mc^2\\alpha^2}{2n^2}=-13.6\\,\\mathrm{eV}/n^2$，$\\alpha\\approx1/137$。跃迁光子能量 $h\\nu=E_m-E_n$，里德伯公式 $\\frac{1}{\\lambda}=R\\left(\\frac{1}{n_1^2}-\\frac{1}{n_2^2}\\right)$。选择定则来自电偶极矩阵元，决定哪些跃迁亮。",
            "formula": "$$E_n=-\\frac{13.6\\,\\mathrm{eV}}{n^2},\\qquad \\frac{1}{\\lambda}=R\\left(\\frac{1}{n_1^2}-\\frac{1}{n_2^2}\\right),\\qquad R\\approx1.097\\times10^7\\,\\mathrm{m^{-1}}$$",
            "how": "光谱线是天文、等离子体诊断、激光选址的基础；它把量子力学的本征值问题变成可观测的波长表。工程师用原子发射光谱做材料成分分析，天体物理用吸收线测恒星大气温度与金属丰度。",
            "books": [
                {"id": "02ceccc110", "p": "第2章"},
                {"id": "5539f2b689", "p": "相关章节"},
                {"id": "3346c18f1b", "p": "相关章节"}
            ]
        },
        {
            "name": "精细结构与超精细结构",
            "alias": "Fine & Hyperfine Structure、21厘米线",
            "plain": "把钠的黄线放大，会发现它不是一条，而是两条：589.0 与 589.6 纳米。精细结构来自相对论修正和自旋—轨道耦合；再放大，超精细结构来自原子核自旋与电子自旋的相互作用。氢原子的 21 厘米线就是超精细跃迁，它是射电天文学最重要的谱线，用来追踪中性氢云。这些分裂小得可怜，却把量子数、自旋和 QED 修正都写进了波长。",
            "math": "精细结构能移 $\\Delta E_{\\rm fs}\\sim\\alpha^2E_n$，自旋轨道项正比于 $\\mathbf L\\cdot\\mathbf S$。超精细分裂 $\\Delta E_{\\rm hf}\\sim\\alpha^4(m_e/m_p)E_n$。总角动量 $\\mathbf J=\\mathbf L+\\mathbf S$，再耦合核自旋 $\\mathbf I$ 得 $\\mathbf F=\\mathbf J+\\mathbf I$；氢 21 厘米线频率约 $1420.4\\,\\mathrm{MHz}$。",
            "formula": "$$\\Delta E_{\\rm fs}\\approx\\frac{\\alpha^2}{n^3}E_n\\left(\\frac{1}{j+1/2}-\\frac{3}{4n}\\right),\\qquad \\nu_{21}\\approx1420.405\\,\\mathrm{MHz}$$",
            "how": "原子钟、磁共振、星际介质观测都靠这些分裂；超精细结构是铯钟、氢钟的工作频率，也是量子比特的候选能级。它还是检验 QED 的精密平台：兰姆位移就来自量子电动力学的真空极化与自能。",
            "books": [
                {"id": "02ceccc110", "p": "第4章"},
                {"id": "3346c18f1b", "p": "相关章节"}
            ]
        },
        {
            "name": "分子键与振动转动光谱",
            "alias": "Molecular Bonds & Ro-Vibrational Spectra、红外光谱",
            "plain": "两个原子共享电子，形成化学键。把势能曲线在平衡点附近展开，最低处像一个抛物线，于是分子像被弹簧连着的两个球，会振动；它还会整体转动，角动量是量子化的。振动能量约 0.1 电子伏，落在红外；转动能量约毫电子伏，落在微波。光谱是一排排间距近似相等的线，间距告诉你键长，线强告诉你偶极矩。星际云里的有机分子就是这样被认出来的。",
            "math": "谐振子 $E_v=\\hbar\\omega(v+\\frac12)$，转动 $E_J=\\frac{\\hbar^2}{2I}J(J+1)$，转动惯量 $I=\\mu r_e^2$。转动常数 $B=\\frac{\\hbar^2}{2I}$，相邻转动线间隔约 $2B$。真实分子用 Morse 势修正非谐性，高振动能级会变密。",
            "formula": "$$E_{vJ}=\\hbar\\omega\\left(v+\\frac12\\right)+\\frac{\\hbar^2}{2I}J(J+1),\\qquad \\Delta E_{\\rm rot}\\approx2B(J+1)$$",
            "how": "红外与微波光谱、大气遥感、星际分子探测都靠它；分子振转能级也是激光冷却、量子化学与飞秒光谱的接口。它把「化学键」变成可测的弹簧常数和转动惯量。",
            "books": [
                {"id": "3346c18f1b", "p": "相关章节"},
                {"id": "02ceccc110", "p": "相关章节"}
            ]
        },
        {
            "name": "激光原理与相干光",
            "alias": "Laser Principle、受激辐射",
            "plain": "激光是一台带反馈的光放大器。把原子泵到激发态，如果上能级粒子数多于下能级，就出现布居反转；此时一个光子经过，会诱发同样的光子，相位、方向、波长都一致。两面镜子挑出特定模式，增益超过损耗就起振。结果是相干光：几十亿个光子排着队、步调一致地走。爱因斯坦的 A、B 系数把吸收、自发辐射与受激辐射连成一本账。",
            "math": "增益系数 $g(\\nu)=\\sigma_{21}\\Delta N$，阈值条件 $g\\ge\\alpha+\\frac{1}{2L}\\ln\\frac{1}{R_1R_2}$。爱因斯坦关系 $A_{21}=\\frac{8\\pi h\\nu^3}{c^3}B_{21}$。相干时间 $\\tau_c\\sim1/\\Delta\\nu$，相干长度 $L_c=c\\tau_c$。",
            "formula": "$$A_{21}=\\frac{8\\pi h\\nu^3}{c^3}B_{21},\\qquad g(\\nu)=\\sigma_{21}\\left(N_2-\\frac{g_2}{g_1}N_1\\right)$$",
            "how": "光纤通信、激光雷达、激光聚变、原子钟都用激光；锁模技术把连续光变成飞秒脉冲，光学频率梳把光频与微波连接。它是量子光学与精密测量的引擎，也是惯性约束聚变的点火工具。",
            "books": [
                {"id": "4ffcad2ae6", "p": "第1章"},
                {"id": "d787c24cae", "p": "相关章节"}
            ]
        },
        {
            "name": "激光冷却与原子囚禁",
            "alias": "Laser Cooling & Trapping、多普勒冷却",
            "plain": "让原子迎面撞上稍微红失谐的激光：它更愿意吸收与自己运动方向相反的光子，吸收后动量减小；随后自发辐射的方向随机，平均下来动量又带走一点。一个循环接一个循环，原子越来越慢。多普勒冷却到微开尔文，光学黏胶里的西西弗斯冷却到纳开尔文，磁阱里的蒸发冷却到玻色—爱因斯坦凝聚。冷原子成了最干净的量子实验室。",
            "math": "多普勒冷却极限 $k_BT_D\\approx\\hbar\\Gamma/2$，$\\Gamma$ 是自然线宽。反冲极限 $T_r=\\frac{\\hbar^2k^2}{2mk_B}$。光偶极势 $U(\\mathbf r)=-\\frac{\\alpha(\\omega)}{2}\\langle\\mathbf E^2(\\mathbf r,t)\\rangle$，红失谐时原子被吸向光强处。",
            "formula": "$$k_BT_D\\approx\\frac{\\hbar\\Gamma}{2},\\qquad T_r=\\frac{\\hbar^2k^2}{2mk_B},\\qquad U(\\mathbf r)=-\\frac{\\alpha(\\omega)}{2}\\langle\\mathbf E^2(\\mathbf r,t)\\rangle$$",
            "how": "冷原子用于原子钟、量子模拟、原子干涉仪引力波探测；BEC 是宏观量子态的实验平台。它把温度降到接近绝对零度，让量子效应在毫米尺度上可见，也是量子计算中中性原子路线的基础。",
            "books": [
                {"id": "3346c18f1b", "p": "相关章节"},
                {"id": "02ceccc110", "p": "相关章节"}
            ]
        },
        {
            "name": "等离子体基本参数",
            "alias": "Plasma Parameters、德拜长度",
            "plain": "等离子体是带电粒子的气体，但它不是一堆独立的球，而是会集体响应电磁场的流体。三个尺度定义它的性格：德拜长度衡量电荷屏蔽的范围，等离子体频率是电子集体振荡的固有节拍，耦合参数衡量粒子间库仑作用与热运动谁更强。托卡马克里密度约 10²⁰ 每立方米、温度约一亿开尔文，完全电离且强磁化。闪电、极光、太阳日冕都是等离子体。",
            "math": "德拜长度 $\\lambda_D=\\sqrt{\\frac{\\varepsilon_0k_BT}{ne^2}}$，等离子体频率 $\\omega_p=\\sqrt{\\frac{ne^2}{\\varepsilon_0m}}$，耦合参数 $\\Gamma=\\frac{e^2}{4\\pi\\varepsilon_0ak_BT}$。磁化参数 $\\beta=2\\mu_0p/B^2$ 衡量热压与磁压之比。",
            "formula": "$$\\lambda_D=\\sqrt{\\frac{\\varepsilon_0k_BT}{ne^2}},\\qquad \\omega_p=\\sqrt{\\frac{ne^2}{\\varepsilon_0m}},\\qquad \\Gamma=\\frac{e^2}{4\\pi\\varepsilon_0ak_BT}$$",
            "how": "聚变、空间天气、等离子体刻蚀、激光尾场加速都先用这些参数判断 regime；托卡马克要求 $\\lambda_D\\ll L$、$\\omega_p\\tau\\gg1$。它把统计物理的分布函数与电磁学的场方程接在一起。",
            "books": [
                {"id": "af463a6822", "p": "相关章节"},
                {"id": "97346393e9", "p": "相关章节"}
            ]
        },
        {
            "name": "磁流体力学与托卡马克",
            "alias": "MHD & Tokamak、磁约束",
            "plain": "在强磁场里，带电粒子绕着磁力线打转，基本被「绑」在线上。把等离子体当成导电流体，就得到磁流体力学：纳维—斯托克斯方程加上麦克斯韦方程。托卡马克是一个甜甜圈形的磁笼，等离子体电流产生极向场，与环向场拧成螺旋磁力线。约束被湍流和不稳定性限制；ITER 的目标是 Q>10，即聚变功率超过加热功率十倍。",
            "math": "理想 MHD：$\\partial_t\\rho+\\nabla\\cdot(\\rho\\mathbf u)=0$，$\\rho(\\partial_t\\mathbf u+\\mathbf u\\cdot\\nabla\\mathbf u)=-\\nabla p+\\mathbf J\\times\\mathbf B$，$\\mathbf E+\\mathbf u\\times\\mathbf B=0$，$\\partial_t\\mathbf B=\\nabla\\times(\\mathbf u\\times\\mathbf B)$。安全因子 $q=rB_\\phi/(RB_\\theta)$ 描述磁力线的拧法。",
            "formula": "$$\\rho\\frac{D\\mathbf u}{Dt}=-\\nabla p+\\mathbf J\\times\\mathbf B,\\qquad \\frac{\\partial\\mathbf B}{\\partial t}=\\nabla\\times(\\mathbf u\\times\\mathbf B),\\qquad q=\\frac{rB_\\phi}{RB_\\theta}$$",
            "how": "托卡马克、仿星器、太阳耀斑、吸积盘都用 MHD；破裂预测与湍流控制是聚变工程的核心难题。它把流体力学与电磁学合成一套可计算模型，也是数值模拟最耗超算的领域之一。",
            "books": [
                {"id": "af463a6822", "p": "相关章节"},
                {"id": "97346393e9", "p": "相关章节"}
            ]
        },
        {
            "name": "惯性约束聚变",
            "alias": "Inertial Confinement Fusion、ICF",
            "plain": "不用磁笼，改用激光从四面八方轰击一颗毫米级的燃料丸。表面被烧蚀，反冲把内层压向中心，密度和温度在瞬间冲高，热斑里发生聚变。2022 年美国国家点火装置首次实现「科学净能量增益」：聚变释放的能量超过打进去的激光能量。难点在对称性、瑞利—泰勒不稳定性和激光—等离子体耦合。它也是研究恒星内部与高压物态方程的实验室。",
            "math": "劳森判据（D-T）$n\\tau_E\\ge\\frac{12k_BT}{E_{\\rm fus}}$，点火大致要求 $n\\tau_E T\\gtrsim3\\times10^{21}\\,\\mathrm{m^{-3}s\\,keV}$。增益 $Q=P_{\\rm fus}/P_{\\rm in}$。烧蚀压 $P_{\\rm abl}\\sim\\frac{2I}{c}$（量级），$I$ 是激光强度。",
            "formula": "$$n\\tau_E\\ge\\frac{12k_BT}{E_{\\rm fus}},\\qquad Q=\\frac{P_{\\rm fus}}{P_{\\rm in}},\\qquad P_{\\rm abl}\\sim\\frac{2I}{c}$$",
            "how": "ICF 连接等离子体物理、流体不稳定性、激光技术；它也是研究高压物态方程和核合成的平台。磁约束与惯性约束是两条不同的聚变路线，前者追求稳态，后者追求瞬间高密度。",
            "books": [
                {"id": "97346393e9", "p": "相关章节"},
                {"id": "af463a6822", "p": "相关章节"}
            ]
        },
        {
            "name": "等离子体波与不稳定性",
            "alias": "Plasma Waves & Instabilities、朗缪尔波",
            "plain": "等离子体能传播中性气体没有的波：朗缪尔波是电子的集体振荡，离子声波靠电子压力推动离子，阿尔芬波像拨动磁力线这根弦，哨声波则沿着磁力线传播。这些波负责加热、加速和湍流。只要系统里有自由能，不稳定性就会长起来：双流、魏贝尔、扭曲、香肠、交换模。托卡马克的边缘局域模和撕裂模会让约束变差，甚至触发破裂。",
            "math": "朗缪尔波色散 $\\omega^2=\\omega_p^2+3k^2v_{th}^2$。离子声波 $\\omega\\approx kc_s$，$c_s=\\sqrt{k_BT_e/m_i}$。阿尔芬波 $\\omega=k_\\parallel v_A$，$v_A=B/\\sqrt{\\mu_0\\rho}$。双流不稳定性的增长率在 $\\gamma\\sim\\omega_p$ 量级。",
            "formula": "$$\\omega^2=\\omega_p^2+3k^2v_{th}^2,\\qquad \\omega\\approx k\\sqrt{\\frac{k_BT_e}{m_i}},\\qquad v_A=\\frac{B}{\\sqrt{\\mu_0\\rho}}$$",
            "how": "等离子体加热（离子回旋、电子回旋）、激光尾场加速、空间天气中的哨声波都靠波；不稳定性控制是托卡马克运行的关键。它把波动光学与 MHD 接起来，也是等离子体湍流模拟的核心。",
            "books": [
                {"id": "af463a6822", "p": "相关章节"},
                {"id": "97346393e9", "p": "相关章节"}
            ]
        },
        {
            "name": "原子钟与精密测量",
            "alias": "Atomic Clocks & Precision Measurement、秒的定义",
            "plain": "一秒被定义为铯-133 超精细跃迁的 9,192,631,770 个周期。原子钟用反馈把振荡器锁在原子谱线上：微波或激光扫过，看到吸收峰就把频率钉住。锶、镱光钟的分数不确定度已达 10⁻¹⁸，相当于宇宙年龄里只差一秒。它们能在厘米高度差上测出引力红移，检验基本常数是否漂移，还支撑相对论大地测量。",
            "math": "稳定度用阿伦方差 $\\sigma_y(\\tau)$ 描述；光钟品质因数 $Q=\\nu/\\Delta\\nu\\sim10^{15}$。引力红移 $\\Delta\\nu/\\nu=gh/c^2$，1 厘米高度差对应约 $10^{-18}$。铯基态超精细频率 $\\nu_{\\rm Cs}=9\\,192\\,631\\,770\\,\\mathrm{Hz}$。",
            "formula": "$$\\nu_{\\rm Cs}=9\\,192\\,631\\,770\\,\\mathrm{Hz},\\qquad \\frac{\\Delta\\nu}{\\nu}=\\frac{gh}{c^2},\\qquad Q=\\frac{\\nu}{\\Delta\\nu}$$",
            "how": "原子钟支撑 GPS、VLBI、光纤时间同步、引力波探测；光钟比对是寻找暗物质与常数漂移的精密实验。它把量子跃迁变成导航、通信和基础物理的标尺。",
            "books": [
                {"id": "3346c18f1b", "p": "相关章节"},
                {"id": "02ceccc110", "p": "相关章节"}
            ]
        }
    ]
}

for name, data in (("b06", b06), ("b09", b09)):
    with open(f"data/{name}.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(name, len(data["nodes"]), "nodes written")
