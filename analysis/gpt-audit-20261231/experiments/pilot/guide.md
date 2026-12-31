# 机器人论文实验部分：段落逻辑、表达与放图（经验层）

写、改或审机器人控制/学习/交互论文的实验（仿真）部分时读本文件；需要原句参照时读 [../examples/experiments.md](../examples/experiments.md)（案例层）。
本文件只写多篇论文共有、或作者明确提出的做法。来源标注：E01–E18 为案例层编号的 18 篇论文（2026-12-15 逐篇精读实验部分，引文已对照原文核实）；**[作者]** 为作者的要求或经验；**[前调研]** 为 2026-12-14 对 30 篇论文版面的调研（看过版面，未逐篇留档）。
重点是逻辑和表达，放图其次。单篇论文的特殊写法留在案例层，不上升为规则；某篇论文的具体决定（如某稿的括号写法）放在该项目里，不写进这里。

## 1. 总原则
- 每句都服务于让读者快速、准确地接受本段结论；先定逻辑（写什么、什么顺序、写到哪一层），再定措辞。**[作者]**
- 实验检验的是方法部分承诺的性质：每个小节回答一个验证问题（收敛、泛化、鲁棒、交互安全……），指标要能回指这一承诺。E11 先列研究问题再逐节回应；E17 按收敛 → 泛化 → 鲁棒分节；E13 用一张表把每个模块对应到验证小节。
- 观察到的结果、对结果的解释、未检验的推测分开写；推测用 probably / may 标出（E02 p7 “probably due to”）。

## 2. 段落逻辑

### 2.1 整节顺序
- 常见顺序：平台与任务 → 参数与对比方法（含公平性）→ 按验证问题分小节给结果 → 小结。多数论文如此。
- 小节按难度或条件递进，每步只加一个新因素：无扰到有扰（E17）、仿真到真机（E05、E15、E18）、确定性弹簧环境到真人（E14）、单自由度到多自由度（E02）、单维泛化到双维泛化（E01）。
- 后一小节复用前一小节的设置，只改一个条件，并明说改了什么：“the same cases and parameters as those in Section IV-B, except that …”（E17），“The other parameters use the previous definitions.”（E15）。这样前后结果可直接对照，也省去重复交代。
- 先展示代表性单次运行的细节，再给多次运行或多受试者的统计（E03、E12、E11）。
- 先给外部表现（轨迹、误差、力），再给内部变量（阻抗、权值、估计值、增益）解释外部表现为何如此：E06、E08、E09、E12、E14。

### 2.2 Reading the result

Build the paragraph around the comparison that answers its question. Give the reference condition and the performance measure, then compare the two responses in the same interval or task. Use the trace to locate the change and the table to give its size. A first response, a learned response and a summary over trials can answer different questions. Give each its own scope. If a ranking changes with the condition, show where it changes before drawing the conclusion. See E03 and E12, complete paragraphs in §9.

Explain the observation while the reader can still see it. Trace a change in the output to the relevant setting, equation or signal. Where an internal variable is available, show whether it changed in the direction and at the time the explanation requires. A design may explain why an action was possible without explaining the size of the gain. Distinguish such a prediction from a measured effect. When evidence leaves several explanations open, report what happened and which distinction the comparison leaves open. A plausible reason grounded in the study may be given as such (E02). Close on the answer these observations support.

### 2.3 Comparing implementations and isolating an effect

Describe how each variant was obtained and which inputs, parameters and operations it shares with its reference. A comparison with another controller establishes the performance of the two implementations under those conditions. To attribute a change to one operation, compare versions that differ in that operation alone (E02, E12, E15). When several choices vary together, describe their combined effect. If a separate test isolates one choice, bring it next to the result it can explain. Use a common table where the metric and conditions match.

Where both directions are tested, compare the gain on adding a component to the baseline with the loss on removing it from the full method. The author's rough check is agreement within a factor of 1.5. Investigate differences in settings and interactions before interpreting a larger discrepancy.

### 2.4 公平性与参数
- 参数集中在设置段交代，结果段不再穿插参数（E06、E09、E10）。
- 对比方法写清调参方式：按原文设置（E07），与本文相同的调参流程（E14 p8），反复试验所得（E18 p8），手动调参（E13）。
- 条件对齐要明说：同一环境、同一轨迹、同一初值（E14、E18 “To be fair, …”、E16 从同一 1500 N/m 出发）。
- 跨任务沿用同一组参数，本身就是“无需逐任务调参”的证据（E16 p7）。
- 传感器只用于记录、不进控制器时要明说（E14、E16），以免被质疑依赖额外信息。
- 对比方法各自公平调参，不强求相同学习率；调参依据和更大参数下的结果要披露，不能只报好看的那组。**[作者]**

### 2.5 不利结果
- 直接写出，再写原因，再界定影响范围。E17：所提方法阻抗突变更多，原因是导纳部分频率低，但这些低频变化幅值小，不会在接触力和位置上引起突变。E12：接触时跟踪误差更大，原因是低刚度低阻尼，换来更小的接触力矩。
- 难工况下的局部退化如实标出并归因（E14 三角轨迹拐角处的误差峰值和增益尖峰，用黑圈标在图上）。
- 承认基线还有调优空间（E18 “In fact, better control performance can be obtained with more proper designed parameters …”），复现结果可能与原文略有差异（E07 p14）。
- 方法前提与失效边界放在实验末尾或讨论里写一两句（E16 p10，E01 p9）。

### 2.6 实时性
- 18 篇中只有 E04（每步 0.036 s）和 E13（MPC 平均 22 Hz 对 13 Hz）报告了计算时间；多数只给控制或采样频率。报告计算时间本身就是加分项。
- 写法：控制周期 → 本方法单步时间 → 与周期比较 → 多出的计算来自哪里。E07 先说 QP 形式简洁、可保证实时，再给 5 ms 采样周期；E13 把计算代价和控制效果放在同一段比较。

## 3. 表达

### 3.1 句型（原句见案例层对应小节）
- 引图：主语是结果或物理量，图号放句尾或方括号里。“The experimental results are depicted in Figs. 5–9.”（E05）；“… [see Fig. 7(e)]”（E12）。同类多图合并引用（E08 “Figs. 11–15 show that …”），不逐图写套话。
- 数值对比：数值紧跟比较对象和参照。“… nearly 70% lower than the case of the NNLC controller.”（E08）；“… only 19.19% higher than that of LQR, whereas the other two methods show increases of 72.44% and 51.70%”（E15）；“This was five times larger than …”（E14）。
- 归因：现象在前，原因用 because / due to / owing to / attributed to / which is caused by 接具体机制（E12 “attributed to the decreasing damping”，E14 “due to the lack of consideration of …”）。
- 不利结果：However / Although 起句，承认后接原因或影响范围（E17、E13、E16）。
- 公平性：To be fair / For fair comparisons / The same … as … （E18、E07、E14）。
- 消融：without X / by simply setting … / only … is adapted（E09、E12、E02）。
- 小结：In summary, compared to [A], the proposed … （E17）；These results indicate/validate that …；只概括已有证据。

### 3.2 用词
- 常用动词：show、indicate、demonstrate、validate、confirm、is attributed to、results in。demonstrate/validate 用于有数值支撑的结论，indicate/suggest 用于推断。
- 限定词：approximately、about、nearly、slightly、less than；配数值用，不单独当结论。
- 少用：very well、good、excellent、superior、satisfactory、effectively 等不带数值的评价词。多数论文的通病是“更好”没有数值（E04、E07、E09、E10、E17、E18 的“不宜学”都指向这一点）；写的时候每个“更好”都给出数值。
- 避免 Notely、This maybe because、well-turned 一类笔误（E04、E08）。

## 4. 放图与表
- 一张图回答一个问题，子图之间是因果链，而不是一个指标一张图。E17 成对放图：学习域（阻抗、代价）一张，物理域（接触力、位置）一张；E15、E16 用“场景 → 控制量 → 结果”的子图链。
- 全节统一图例：在设置段一次说明颜色、线型、迭代深浅的含义，各图保持一致（E17 p5）。
- 曲线图给趋势，表格给定量汇总；重要对比配一张汇总表（E12 Table I、E15 Table IV）。
- 通栏图子图铺满整行（1×3、1×4、2×3、2×4）；计时单独给出时都很小（单栏小表或单栏小图），也可作为对比图的最后一格；实物照片可单独成单栏图，也可作为子图 (a)。**[前调研]**
- 信号曲线可只画滤波后的结果；正文引用的数值要与图上画的一致（哪次运行、哪次迭代、滤波与否）。**[作者]**
- 图注说明子图内容和取数方式；正文引用的子图编号要与图注一致（E17、E13 有错位，是反例）。

## 5. 自查
- 每个“更好”有数值，每个数值有原因或说明。
- 每个数值能在图表上找到，取数方式与图一致。**[作者]**
- 不利结果写了吗？写了原因和影响范围吗？
- 对比方法的调参方式和条件对齐写了吗？
- 消融每次只动一个模块吗？两个方向的结果量级相近吗？**[作者]**
- 推断是否标成推断？
- 子图编号、图例、颜色在正文和图注中是否一致？
