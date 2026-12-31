# 第三轮　从单次接触到滚动参考

**提交给统稿者。** [英文全节](../method.en.md) 和 [中文对照](../method.zh.md) 的独立稿件提交为 acf6bef08b798e1452153f2f17e65eb1e33a0776。[与第二轮精确比较](https://github.com/yzhongjobs-dotcom/academic-writing-skill/compare/5216abd42551c9ab97557756f72e60c6c5c58ab3...acf6bef08b798e1452153f2f17e65eb1e33a0776) 仅这两个文件。[英文补丁](method.en.diff) 与 [中文补丁](method.zh.diff) 均相对 5216abd4。各含 20 个差异区块，新增 57 行、删除 55 行，已逐行回放核对。

据负责人转述，主对话两名审核者交换顺序后均选第二轮稿，但均未认可其整体达到同类 T-RO 论文水准。先前的单稿有提示评阅未充分发现「公式都在，选择理由却仍须读者补全」的问题。以下是针对该意见的修改和自查，独立整体验证由负责人安排。不再重跑前两轮写稿和仿真，未改 Skill、论文仓库或算法。

## 修改内容与取舍

|位置|此前的缺口|本次处理|
|---|---|---|
|II-A，(1) 前|说单元修正量不够，漏了 MILC 本身也估刚度。|恢复逐单元更新的刚度估计和参考位置。一个单元的接触不改邻格的参考，引出提前预测下一位置在不同位移下的力。|
|(3)–(5)|读完线性式还要自行判断实测位移改变了哪部分信息。局部可辨识条件原在 (22) 后。|把局部条件移到 (4) 后。零位移时信号仅为截距，非零时刚度偏差按位移加权。在同一位移重复不能靠该处数据分离两者。保留每八个采样点只形成一行及误差来源。|
|II-B，(5)–(9)|高斯先验、局部残差和计算规模接连出现，为什么要联合建模没有说透。|从平方力误差需要 $a^2,ak,k^2$ 的期望出发。把给定观测设计及独立高斯噪声假设从 (11) 前移。在该模型内，线性投影和查询位置的系数联合高斯，局部未辨识时仍可逐次条件更新均值及协方差。随后才讨论稠密历史和局部独立拟合的代价，引出固定锚点和块内残差。预测依赖先验，未声称分别辨识高度和刚度。|
|II-C，(13)–(20)，附录 B|先读批量求和，后读实现所需的增量。局部条件矩多次重复同一矩阵乘积。|正文 (13) 初始化信息系统，(14) 取矩，(15)–(16) 对新增白化行累积。原批量和移到 (B6)，由 (B5) 说明等价。定义 $\mathbf G_\ast=\mathbf C_{g\ast}^{\mathsf T}\mathbf S_g^{-1}$ 缩写 (18)–(19)，保留同块偏差、给定锚点的协方差、锚点不确定性回传和未访块特例。|
|(21)–(26)|不确定性作用和局部辨识的范围重复。|保留固定观测设计下严格下降的充要条件；分清截距方差只改常数项，另两项影响位移选择。仍只对生成参考的均值限幅并联动截距，协方差未改。|
|II-D，(29)–(31)|两式相邻，读者可能把半响应看作队列递推的一步，或认为对候选逐拍推进。|最新位移单独初始化，上两条已施加和两条已提交指令进入队列，首窗没有前两条。递推在已提交指令末端停止。固定终值，用半响应在两拍后的风险位置评价每条指令。单点特例解释补偿和较大请求行程。实际解仍是 (32)–(35) 的联合解。|

## 复读原文与迁移依据

本轮重新从 0af9f450 的授权 PDF 读取对应页并核对五个 Git blob，见 [第一轮的文献对象号和段落记录](../sources.md)。前两篇为 T-RO，后三篇为学习组。下列句序按段中的论证动作标明，只据其核查写法，不用其他论文的稳定性结论或参数证明本算法。

1. **Xing 等，Impedance Learning for Human-Guided Robots in Contact With Unknown Environments**，IEEE Transactions on Robotics 39(5), 2023，PDF 4–6，3708–3710。II-B (7)–(10) 先写无扰目标，再暴露扰动项，给出可测时的抵消，最后指出估计不可得。III (11)–(13) 后第一段先指明更新量进入哪个控制式，再用一个离散步说明初值和实际量，接着对照扰动项解释更新依赖。IV (21) 后将分段更新与保留区间、时长取舍相连。对应本稿 (3)–(4) 的实际可用量及 (29)–(31) 的终值、索引和单点解释。该文离散步是具体计算，不能由此把本稿半响应写成离散化推导。
2. **Li 等，Force, Impedance, and Trajectory Learning for Contact Tooling and Haptic Identification**，IEEE Transactions on Robotics 34(5), 2018，PDF 3–4，1172–1173。式 (15)–(20) 从所需轨迹转向未知参数和可更新组合。III-A (23)–(25) 的相邻段先从组合量得到力关系，再限定哪些量不能推出，回到 (10) 指出和为零不足以分离分项，最后给附加条件。III-B 从零力、无阻尼等特例逐一回到原式解释后果。对应本稿一行测量能约束什么、何时才有局部秩，以及 (30) 对孤立命令的后果。未套用其持续激励条件。
3. **Yang 等，Spatial Iterative Learning Control for Robotic Path Learning**，IEEE Transactions on Cybernetics 52(7), 2022，PDF 4，5792。III-B (17)–(21) 由已知目标的特例追到未知原因，指出仍可用的周期性，给更新后立即接回 (18) 和 (8)，并区分两种计算时序。借用「尚可利用的关系」这一转折，SILC 能利用的是每次接触给出的投影。
4. **Li 和 Ge，Impedance Learning for Robots Interacting With Unknown Environments**，IEEE Transactions on Control Systems Technology 22(4), 2014，PDF 3–4，1424–1425。III-B (10)–(11) 分出可求与缺失因子，(12)–(16) 改写，(17) 标出近似，(18)–(19) 比较并代回，Remark 3 解释误差信号。对应本稿先写目标所需矩，再给获取方式，区分高斯条件恒等式和执行启发式。
5. **Zhang 等，Human–Robot Interactive Skill Learning and Correction for Polishing Based on Dynamic Time Warping Iterative Learning Control**，IEEE Transactions on Control Systems Technology 32(6), 2024，PDF 6–7，2315–2316。III-C (30) 先分指令和参考。(31)–(32) 理想差商后说明运动不复现的影响，(33) 换为对齐量，(34) 滤波，(35) 使用处理后的量并给初值。对应实测位移、八拍组均值、固定队列终值与实际执行修正的不同用途。没有引入时间规整或滤波步骤。

共同点是把理想关系、实际可用的量和由此能得出的结论放在同一段推理中。示例是否单列为小节、是否另写定理，各文不同。这里保留正文中的短特例，标准批量代数随原附录证明放置。

## 冻结实现、范围和检查结果

- [原稿 A 节](https://github.com/yzhongjobs-dotcom/silc-gp/blob/d4460b19c4bf333003236094d922a0f3911eca40/manuscript/method.md) 与 [图件归档 XiaMILC](https://github.com/yzhongjobs-dotcom/silc-gp/blob/d4460b19c4bf333003236094d922a0f3911eca40/manuscript/figures/inputs/run_surface.py#L61-L77) 支持逐单元存储、更新。局部刚度更新仍需有可用的位移差。此处未重新独立查阅 Xia23 的原论文。
- [冻结 rolling.py](https://github.com/yzhongjobs-dotcom/silc-gp/blob/61ad2e44fa9dddc3e03fe0a3ab37898478a6e5ca/independent-field-ilc/realtime-precision/validation/rolling.py#L93-L163) 的队列切片为 U[max(t−2,0):a]，初始化用 Z[t−1] 或零。八拍聚合、假定预测延迟和两拍调度前缀是不同概念。滚动执行仍逐点限幅写回。
- [冻结 servo_study.py](https://github.com/yzhongjobs-dotcom/silc-gp/blob/61ad2e44fa9dddc3e03fe0a3ab37898478a6e5ca/independent-field-ilc/realtime-precision/validation/servo_study.py#L3-L34) 及 [feedback.md](https://github.com/yzhongjobs-dotcom/silc-gp/blob/61ad2e44fa9dddc3e03fe0a3ab37898478a6e5ca/independent-field-ilc/realtime-precision/feedback.md#L21-L43) 区分 half 与 reach。前者冻结队列终值，固定增益 0.5。队列一步增益 $1-\exp(-0.020/0.4035)\simeq0.04836$。两者不同。两拍只用于预测对齐，不能当成实际轴向执行器的辨识结果。
- 单点检验令 $\widehat z=(\zeta_t^q+u)/2$，则 $d\widetilde{\mathcal R}/du=q\widehat z+b$，二阶导数为 $q/2>0$。故 $u^\ast-\zeta_t^q=2(z^{\rm stat}-\zeta_t^q)$。此式只解释方向和变化量，不能把它逐点写入缓冲来替代联合优化。$n_t-2$ 个有效风险从窗口第 3 个位置开始，末两条修正仍受结点和光滑项影响。
- [局部代数检查脚本](check_changes.py) 和 [输出](output.txt) 仅检查本轮改动涉及的等式。48 组合成矩阵下，增量和批量信息、改写前后条件矩的最大绝对差为 $5.68\times10^{-14}$。五组单点输入在所求最优值处的导数绝对值最大为零。本轮未新增仿真或硬件数据。
- 开发消融中 half 与 reach 的不同指标有取舍，窗内逐点与平均风险系数的比较也非一致占优。它们不能分别证明各空间建模选择、二阶风险与半响应的独立优势。[稿件表 III](https://github.com/yzhongjobs-dotcom/silc-gp/blob/d4460b19c4bf333003236094d922a0f3911eca40/manuscript/simulation.md#L136-L150) 的配对运行有 4/19,510 次超期，独立运行有 3/19,510 次。没有实时保证、跨块连续性保证或闭环收敛证明。
- 两稿各 57 个展示式，正文 (1)–(35)、附录 (A1)–(A10) 与 (B1)–(B6) 共 51 个编号，另有 6 个无编号式。中英展示式逐个一致。相对第二轮，53 个展示式原样保留，正文只改 (13)、(18)、(19)，另增 (B6)。检查正文和附录中的式号引用均可定位，保留引文键。核对 d4460b19 的摘要、引言、贡献、仿真和结论，没有需同步变换的旧式号引用。未做双栏渲染验收。
- 英文正文按删除标题、展示式及行内数学后用空白分词，从约 2017 词到 1982 词。其中 C 节约 436 到 310 词，腾出的篇幅主要用于 B 节说明建模选择及 D 节解释半响应。该口径用于版本内比较。
