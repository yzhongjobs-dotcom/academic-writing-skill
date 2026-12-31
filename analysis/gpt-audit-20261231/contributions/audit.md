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

## SILC-GP 原稿对照及修改依据

原稿 manuscript/contributions.md 与引言末尾同文。候选见 SILC-GP.md，以下均依当前引言语境判断。引言第5段已说明两种区域更新的比较，第6段已将测量约束与 PIC 区分，第7段已逐项对照参考更新，第8段保留粗略几何参考和未知局部量。若汇总时这些前提消失，须像 Fuzzy 第2项那样补足具体比较。

|层|原稿判断与依据|候选落实|
|---|---|---|
|逻辑整体|达。两个需要为换路径后学什么、何时使用。P17 生成与跟踪，ESO 观测与控制均由上一项输出引出下一项|保留两条。空间学习输出响应场，后者用场生成同轮参考。共享 GP、PIC、核和求解器均不单列|
|段落|未达。1首句和2首句两度从 Xia 起笔，重复紧邻第5及7段，尤其第2条第一句未推进论证|照 P05 定位段及列表，前文保留比较，每条首句直接点出改造|
|句间|未达。1首句组合模型，次句直接给预测能力，未说一对观测究竟提供什么。2末句同轮更新应保留|照 P17 图1段对象交接、P05 第2项信息进入更新律，1依次写场、观测线性约束、共享与局部作用，2从场到风险再到未锁定参考|
|单句内容|未达。1首句对比单格估刚度与整场重构，比较层次不平行。重复接触可修正估计，但不能保证次次提高准确度|照 Fuzzy 第3条限定对象，明确关系为轴向位移到力误差，观测只约束一个线性组合。局部变化由条件残差表述|
|表达整体|未达。第1项多重修饰遮住动作，第二项核心术语和同轮边界可保留|照 P05、ESO 让两个动作领句。条目按空格计词，含引用不含引导及编号，从 74+59 到 56+50，无字数上限|
|句型|未达。1首句 In contrast、which、by combining、under、relating 叠在一起|借 P17 主动句、ESO 目的结构，We formulate 和 We develop 分别带出对象。2末句 It 回指 controller|
|用词搭配|局部未达。under the contact equation 关系含糊。posterior moments 与 uncommitted reference corrections 有依据|承接 P05 以信息为主语的思路，用 observation constrains a linear combination。保留原稿的同轮限定，采用调整后二次准则|

## 科学核查

- II-A (1)–(4) 中 e=a+kz，位置相对粗略名义几何，z 为实际轴向位移，u 是参考修正量。固定 z 只能给一个有噪约束，z 为零时没有直接刚度项。按附录 A 的聚合观测理解，未说每个采样点都独立更新。II-B (8)–(9)、II-C (16)、(20) 区分共享项与局部项，(21)–(22) 只在指定模型下约束预测方差。前文保留 Snelson07 的 PIC 及方法所引间接观测来源，未主张新发明高斯过程、PIC 或条件方差性质。
- II-D (23) 为期望平方力误差，(24)–(25) 调整预测均值后形成风险，未改存储后验。(27) 锁定前缀，(32)–(35) 还含平滑代价及执行近似。故用评估风险与修改尚未锁定的修正量，不把全部尚未执行的命令都写为可改。原中文摘要式译文缺少这一区别，已重译。
- 核读 independent-field-ilc/realtime-precision/validation/ 下 README.md、frozen-config.json、validation_report.md 和 rolling.py 的 coefficients、field、readout、trial。只用 t 之前观测，查询未来名义位置。冻结配置每8采样聚合、前缀2、窗口48，为实现参数。III-C 表II 两种条件首轮延迟更新误差较高，B 次轮反向（0.3892 对 0.4421 N），窗口平均四格反略低。不能归因于滚动形状的独立优势。未复跑仿真、未做硬件验证、未独立重审 Xia 等文献，比较边界据稿内引文表。
- 独立知版核查者对 cd95d29 的两稿均未报硬伤，同意保留分组、前置比较和作用范围，指出 jointly constrains 可被理解为每次各自约束两个参数，建议改为线性组合并统一 effective contact stiffness。已据 (2)(4) 修改，修改后仅自审。未采纳改用 blocks 的建议，引言此处尚未定义分块细节。原候选 103 词，修订后 106 词。此记录不等于 SILC 双盲验收。
