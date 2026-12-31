# 贡献点第一轮审计

基线 0af9f4506aca2fdbe87ceb2c09186ecdb344efdc。实稿与冻结证据按 silc-gp 的 d4460b19c4bf333003236094d922a0f3911eca40。仅审阅，未改论文。优先执行本轮分支要求及 current-author-adjustment.txt 中引言结尾要求。

## 原文证据

直接从文献资料根目录授权学习组四个 PDF 读取二进制，解压页面内容流，抽取 TJ/Tj 文本，按页眉和正文定位。处理连字、断行和跨页列表，未作版面图像复核。以下按原句顺序概述完整贡献段及邻接论证，仅摘必要短语。

### Yang 等，Robot Learning System Based on Adaptive Neural Control and Dynamic Movement Primitives，IEEE TNNLS 30(3)，2019，PDF 第2页，刊页778，§I 图1后、篇章安排前

前文由多次示教与运动生成转到动力学不确定下的执行。图1对应段三句依次交代系统两部分、前者把技能表示为关节轨迹、后者跟踪该轨迹并补偿不确定动力学。其后贡献段五句依次为 ① “we present” 统摄生成与跟踪。② 用 SEDS 的相似点定位比较。③ However 接其约束对学习复杂度的影响。④ “In contrast to” 转到仅建模工作，给出引入控制器和神经补偿的实质差异。⑤ “This design enables” 接整项设计对执行的意义。下段按运动模型、学习、控制、实验展开。借其对象交接和准确指代，不把连续段形式、复杂度批评或鲁棒性结论迁入。

### Jiang 等，Composite-Learning-Based Adaptive Neural Control for Dual-Arm Robots With Relative Motion，IEEE TNNLS 33(3)，2022，PDF 第2页，刊页1011，§I 末段

上段从传统激励难以满足，到局部激活仍要求回归轨迹，再到估计误差信息可用于更新。定位段六句依次为 ① 从上段动机提出双臂相对运动控制器。② 指出相对运动与未知动力学并存的研究范围。③ 与 [46] 比较，给出部分持续激励的作用。④ 与 [45] 比较，说明权值估计误差怎样用于逼近。⑤ 回收跟踪目标。⑥ 引出列表。图1图注插入第③句，非段落断点。三条各一句，① “is developed for” 接系统、任务及未知动力学条件。② “is designed for” 以更新对象带出何种信息进入学习律及目的。③ “is introduced for” 以条件说明放宽的要求。下接章节安排。列表回收两处差异，未复述两个对照句。

### Zhu 等，Fixed-Time Fuzzy Control of Uncertain Robots With Guaranteed Transient Performance，IEEE Transactions on Fuzzy Systems 31(3)，2023，PDF 第2页，刊页1042，§I 末至 §II-A 式(1)后目标

前文从有限时间依赖初值转向固定时间，列出非严格反馈与悬架应用。① 动机句限定不确定机器人、FLS 和 BLF。② 引出列表。第1条一句以对称 BLF 接避免越界及瞬态性能。第2条首句 “such that” 引出闭环信号有界可证，次句 “can be relaxed” 落到 [23]–[25] 的权值估计假设。第3条一句直接给 practical fixed-time convergence 与初值关系。下一节式(1)后把目标写成零邻域，说明 practical 不能删。仅在尚未交代差异的第2条补比较。

### Cui 等，Extended State Observer-Based Integral Sliding Mode Control for an Underwater Robot With Unknown Disturbances and Uncertain Nonlinearities，IEEE TIE 64(8)，2017，PDF 第2–3页，刊页6786–6787，§I 末

邻段由扰动补偿和状态观测转到速度不能直接测量，回顾已有验证方式。末段依次为 ① 补偿针对抖振。② 承接 [32][39]，给出多输入多输出观测器的两类估计对象。③ 补充不确定性界的估计。④ 说明控制律设计依据。⑤ 指出两部分控制与理论目标。⑥ 交代平台。⑦ 引出贡献。三条各一句，先用 “is developed to estimate” 指定不可测速度和扰动，再用 “is designed to ensure” 写使用此观测器的控制器及理论目标，最后写实物比较。下接章节安排。借前两条的输入输出关系，验证条属该文选择，作者当前引言明确排除。

四篇都让读者识别设计作用，比较位置、是否列验证、是否编号并不一致。P05、ESO 把铺垫过的论证收回到作用，Fuzzy 只在必要处补差异，P17 在尚未说明处展开比较。故判断单位是读完前文后的同行能否解释差异、机制与作用。不能用句数或词数代替。
