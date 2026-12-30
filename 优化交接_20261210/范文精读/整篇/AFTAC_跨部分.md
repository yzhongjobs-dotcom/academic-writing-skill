# AFTAC 有限时间预设性能的自适应力跟踪（TIE 2024，pp.16338–16347，ROKAE 实验）

## 1. 主线
- 问题：环境刚度、几何未知且变化，导纳控制的力精度受内环精度和环境不确定性共同限制。
- 核心设计：内环用 PPF、有限时间项和单参数 RBFNN；外环用导纳模型加 DOB。
- 保证：闭环信号在有限时间内进入有界集合（附录 Theorem 1、式(46)–(52)）。
- 证据：内环三关节跟踪，对照 PD 与 [26]；外环平面、斜面、复杂面，对照传统导纳控制 AC。

## 2. 承诺追踪
|承诺|方法|证据|结论|
|---|---|---|---|
|C1a 内环兼顾瞬态与稳态（p.16339）|III-A，式(11)–(29)|Figs.4–6|“PPF is utilized to guarantee convergence… within a finite time”|
|C1b 单参数逼近减轻计算负担|式(26)–(30)|参数个数减少可由推导看出；**没有计算时间或与全权值 NN 的比较**|“low-cost approximation-based”，当作已成立|
|C2 DOB 补偿环境几何与动力不确定，提高力精度|III-B，式(32)–(34)|Figs.9–13，RMSE|对应|
|C3 有限时间内一致最终有界|附录|Theorem 1|正文只借式(52)谈局限|

## 3. 同一结果和条件
**保证**的说法五处不同：摘要“uniform convergence of the system is proved”；C3“uniform ultimate boundedness… within finite-time intervals”；II-A“semiglobally finite-time stable”；定理“all signals… converge in finite time and ensure… the desired force-tracking performance”；证明末尾“converge to Θ in finite time”，即进入残差集。C3 与证明最接近，摘要最含混。Lyapunov 函数含 e1、s、θ̃、δ̃，没有力误差 ef，“确保期望力跟踪性能”超出所证内容。实验又由曲线得出“guarantees the semiglobally finite-time stability of the tracking error z1”（p.16343），实验不能给出保证。

**力精度**：正文“within the time range of 5–45 s… surpassing the performance of the AC by more than twofold”。Fig.13：平面 0.2465/0.1226，斜面 1.0313/0.4001，复杂面 1.0923/0.4107，比值约 2.01、2.58、2.66，三类均成立；指标、稳态时段、对象都写清，是五篇中最规范的数值陈述。摘要仅说“show the effectiveness”，结论仅说“superior performance”，最好的结果没有带出。图中 RMSE 未标单位。

**环境变化**：摘要强调“unknown and varying stiffness and geometry”和飞机蒙皮、薄软材料；实验都是钢带的三种几何形状，刚度称未知并随时间变化，却没有数值。结论“easy extension to… thin-walled part polishing”没有试验。

**局限**：结论明确引用式(52)，指出收敛时间受初始状态影响，再引出 prescribed-time 工作，保证、局限、展望相接。

## 4. 名称
- AFTAC 在摘要、引言指**整个双环框架**；实验图例指整个方法；结论却先说有限时间控制器，再说“Furthermore, we proposed an… (AFTAC) that incorporates a DOB”，变成只指外环，一名两物。末词也有 controller 与 control 之别。
- 题名突出 Neural Learning 与 Finite-Time Prescribed Performance，未出现 DOB，而力精度的直接证据主要来自 DOB 外环。
- 内环比较图用 proposed method/Ref. [26]，外环用 AFTAC/AC。Figs.4–6 的上下子图中 PD 与 [26] 的颜色互换，易看错。
- 误差先称 e1，约束写 z1，式(17)又另定义 e1；ϑe、θ、Θ 三符号相近。

## 5. 分工和详略
- 双环是全文骨架：引言说明“inner loop… controller of the outer loop”及其关系→贡献 1、2→III-A、III-B→IV-A、IV-B，次序完全一致，最值得学。
- 内环推导约两页，外环约半栏，且 C2 的创新 DOB 只有式(32)–(34)；详略偏向推导量，而非对力跟踪的作用。
- 定理全放附录，正文 III 没有“稳定性见附录”的指引或结论句，读者从设计直接跳到实验。
- 外环实验没有交代 AC 的内环是否相同，因此改善来自 DOB 还是内环无法区分。

## 6. 取舍
**可学**：引言、贡献、方法、实验同构；图看现象、RMSE 给总量、写明统计时段；局限指到具体公式。
**欠缺**：保证五种说法；AFTAC 指代变化；计算负担无证据；附录定理无指引。
**常见欠缺**：没有拆开各设计作用；摘要结论不给最强数值；由实验曲线宣称“guarantees”。
