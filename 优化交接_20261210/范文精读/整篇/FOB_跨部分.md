# FOB Force Observer-Based Motion Adaptation and Adaptive Neural Control for Robots in Contact With Unknown Environments（T-CYB 2025）

## 1 主线
- 问题：接触任务要保持期望力，但力传感器贵且笨重；按时间迭代的轨迹学习要求每次速度相同；神经网络的输入一变，原有节点就盖不住。
- 核心设计：空间域力估计、按位置迭代的参考轨迹更新、可增删节点的神经网络控制。
- 保证：力误差、跟踪信号、权值误差有界（p.2142）。
- 证据：两连杆仿真三种期望力、网络对比；7 自由度 ROKAE 人机避障及与时间型迭代的对比（表 I）。

## 2 承诺追踪
|贡献（p.2139）|方法|证据|结论（p.2147–2148）|
|---|---|---|---|
|1 空间力估计，"eliminating the noise interference and providing an accurate force estimation"|III-B|图 5、6、8、9、11、12、21 与传感器读数比；**没有与文中所列 [8][10][11] 比**|承认最小二乘带来时滞|
|2 空间域轨迹学习，不受速度限制|III-C 式 (40)|四组速度（图 22）；与 [22][23] 比较（图 23、24，表 I）|"smoother interaction… better adaptability"|
|3 受宽度学习启发的动态网络，减轻计算|III-D 式 (41)–(44)|仿真：节点 1024→452，时间 2.11→1.73 s；输入改变后近似误差 1.32 对 0.51；真机没有对照|重述|

结论所说 "smaller control effort" 无证据：图 27 只画了本文的控制输入。

## 3 同一结果与条件
**力误差的保证。**摘要 "the system is proved to be stable, and all the states are bounded"，定理 "the force tracking error eτ is **bounded**"，两处相符。但方法以 "To make lim eτ = 0" 立目标，仿真写 "eζ′, eτ → 0, which is analyzed through Lyapunov theory in Appendix"（p.2144），把有界说成趋零。正确分工应是：定理给有界，图给"最后两次迭代已接近零"。

**力误差的数值。**正文说重复实验的力误差为 0.5×10⁻³ 至 4.3×10⁻³ N（p.2147，图 22）；同页表 I 中本文方法的力 AE 为 1.5565 N，相差约三个数量级；轨迹误差也从 0.03–0.22 cm 变为 0.7685 cm。两处用同一 AE 式，却没说明是否取不同迭代或速度。摘要、结论都不引数值，读者也无从判断该信哪一个。

**近似精度。**正文称减节点 "without affecting the approximation precision"（p.2145），同节的平均误差却是 0.61 对 0.37；可支持的说法是"误差略增、时间缩短"。跟踪误差 0.95→0.022 cm 只属于输入轨迹改变之后，正文写清了这一阶段。

**适用条件。**注 1 说空间周期假设对打磨等重复任务合理；结论写明只适用于式 (2) 的线性周期环境，环境变化慢时才成功，"but fails otherwise"（p.2148），且只试了单方向、平面运动。摘要、贡献完全没有这些条件，贡献 2 还说在人机协作中 "more flexible and robust"。

## 4 名称
- 力估计有四个叫法：题名、摘要 force observer，贡献 spatial force estimation algorithm，III-B Force Estimation，结论 force sensing algorithm。
- 轨迹学习：摘要 spatial learning control system，贡献 space-based learning law，III-C 题为 Adaptation Law，实验 trajectory IL method，后面突然出现未解释的缩写 sIL。
- 网络：BLS-inspired controller、dynamic NN framework、incremental algorithm 混用；摘要只说普通的 "adaptive controller with neural networks"，第三条贡献在摘要中看不见。
- 结论首句写 "with force sensors"，与 "sensing devices are not required" 相反；ME 叫 mean square error，公式却是带正负号的平均误差，表中也有负值。
- 图 21 图题说估计为实线、实际为虚线，正文正好相反。

## 5 分工与详略
- II 节开头列出三项要求（不用传感器、保持力、准确跟踪），与三条贡献、III-B/C/D 一一对应，图 1 又把各块画出，骨架很好。
- 引言三段文献也按这三块排列，每段以缺口收尾。
- 实验解释常回指公式和小节（如更新律式 (40) 由闭环误差驱动，故初期有差距），能把现象追到设计；但回指有误（把力估计指到 III-A，应为 III-B），也常以重述公式代替解释。
- 网络部分只在仿真验证，力与轨迹部分仿真、真机都做；三块证据深浅不等，未交代原因。
- 局限集中在结论，写得具体，是本文写得最诚实的一段。

## 6 值得学与欠缺
值得学：要求—贡献—小节—框图同序；改变输入再测，直接检验动态网络的理由；结论写出何时失败。
欠缺：同一力误差两处差三个数量级；有界写成趋零；同一构件多名；无证据的"控制量更小"；引言点名的力估计方法没有比较。
已发表也常见：条件只在结论出现；部分贡献只有仿真；摘要无数值。
