# CLVIC 复合学习变阻抗控制（RA-L 2024，pp.119–126，Franka Panda 实验）

## 1. 主线
- 问题：动力学参数不确定时，难以既实现变目标阻抗又保证稳定；已有自适应方法要求 PE。
- 核心设计：权重函数统一三种模式的控制律，复合学习在线辨识动力学。
- 保证：IE 条件下，τe=0 时参数误差与跟踪误差指数收敛到零；对 τe→es 无源（Theorem 1，pp.121–122）。
- 证据：S1–S5 五项任务，与恒阻抗版本 CL-CIC 比较；S2 另有 10 名受试者。

## 2. 承诺追踪
引言用一段话写两项成果（p.120）。

|承诺|方法|证据|结论|
|---|---|---|---|
|1) 变刚度阻尼并保持“exponential stability and passivity”|III-A，式(3)–(9)|Theorem 1；Fig.7(b)–(d)、Fig.8、Table I；无源性仅有证明|“transitions stably and smoothly”，不再提 passivity|
|2) 低阻抗下高精度跟踪，归因于精确估计|III-B，式(13)–(17)|S1 误差 0.02 rad；**没有去掉复合学习的对照，CL-CIC 同用此机制**|“ensures the exact estimation”|
|IE 远弱于 PE|Definitions 1–2 及其后解释|Fig.7(a) 参数范数在任务前趋稳，tc=33.0 s|“under the much weaker IE condition”|
|三模式平滑切换|III-A、III-C|S1–S5 依模式设置|重述|

## 3. 同一结果和条件
**指数稳定**：摘要“guaranteed exponential stability and passivity of the closed-loop system”，引言同；定理拆成“when the contact torque τe=0”与无源性两条；III-C 再说各模式都稳定。摘要、引言省了 τe=0，接触时只是有界和无源，强度偏大。结论改说“interacts safely”。

**精确估计**：摘要“exact parameter estimation”，定理是误差指数收敛到零。实验只能看到“parameter estimate norm converges to a certain constant”，措辞恰当，但 Table I 后由此说 IE 成立，属于间接证据。S1 中理论误差趋零，实测 ‖e‖ 稳定在约 0.018–0.02 rad（Fig.7(e)），文中没有解释摩擦、噪声等来源。

**接触力矩峰值**：Table I 中 CL-VIC/CL-CIC 为 S3 7.1/10.5，S4 8.0/13.8，S5 7.4/10.15 Nm，与 Figs.7(b)、8(a) 相符。正文同时写明代价：“it shows a larger e in the contact tasks (S3-S5)… which is advantageous to keep the contact torque small”。自由运动精度只对 S1 说，范围准确。S2 单次为 12 Nm，10 人平均为 11.01 N.m，两数口径分别写明。摘要与结论没有这些数字。

## 4. 名称
- CL-VIC 从摘要、引言、方法、图例、Table I 到结论完全一致；基线 CL-CIC 说明了如何得到：“simply setting ωd = 1 and ωs = 0”。命名显示只差“变/恒”，对照关系一望而知，是五篇中最好的。
- 三种模式名在摘要、引言、III-C、任务说明、图中一致。
- 符号欠严：ωs/ws、ka/κa 混用；σ 既是激励强度又是过渡宽度；Table I 用 ‖τ‖max 表示接触力矩，而 τ 是控制力矩。
- p.123 写机器人主导模式“we can get ωs = 1”，但由式(3)(5)和 Fig.7(c)应为 0，与人主导模式的 ws=1 冲突，是影响理解的错误。权重定义处“a ≥ b”也与 σ=b−a>0 冲突。

## 5. 分工和详略
- 模式在引言只点名，III-A 给公式，III-C 讲闭环方程与物理行为，实验说明每项任务落在哪个模式，四层递进不重复。
- III-C 说机器人主导模式与恒阻抗跟踪相同→实验说两者误差几乎相同，“consistent with the analysis… in Section III-C”。理论预测被明确回收。
- III 开头用一段预告 A、B、C 各做什么；实验先说任务与模式，再说参数、现象，最后将数据归为四条 merits。
- 引言两页偏长，设计加证明约两页，仍完整；篇幅大体相称。

## 6. 取舍
**可学**：消融式命名；预测→现象→代价→数值的结果写法；任务按模式设计；S2 不可比时说明为何空缺。
**欠缺**：复合学习作为题名核心却没有单独对照；摘要漏掉指数收敛的前提；ωs 错误。
**常见欠缺**：“guarantees safety”只有平均力矩支持，没有安全阈值；残余误差不解释；结论无数值，局限只借未来工作带出。
