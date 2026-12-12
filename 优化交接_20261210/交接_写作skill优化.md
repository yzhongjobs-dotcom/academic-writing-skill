# 交接：academic writing skill 优化（2026-12-10）

## 目标
把作者过去的写作经验变成 skill，使之后用它写 Abstract、Introduction/贡献、Method 时，作者需要的手动修改尽可能少。skill 文件用英文写，与作者用中文讨论；每处改动先经作者确认。

## 位置
- skill 仓库：D:\桌面\正文writing skill（GitHub yzhongjobs-dotcom/academic-writing-skill）。
  - 候选版：skill-candidate/。安装位置：C:\Users\user\.claude\skills\。基线备份：C:\Users\user\.claude\skills-backup-20261209\。
  - 推送若被重置，仓库内已配置 schannel 并固定 github.com IP。
- 作者要求：核心要求.txt、我自己的经验和做法.txt、摘要写作方法.txt、引言写作方法.txt、current-author-adjustment.txt、11当前进展.txt。
- 范例库：skill-candidate/nature-shared/core/robotics-writing-examples.md（A01–A08 摘要，B01–B14 正文）、robotics-introduction-*.md；原文语料在 analysis/extracted 和 文献资料。
- 论文项目：D:\桌面\科研_response\ilc优化版_tcyb\第4轮。
  - notes/：贡献点写法学习笔记.md、method写法学习笔记.md、method骨架_对照范例.md、自主工作流程与标准.md、fast-AGP改进逻辑链_定稿.md。
  - research/顶刊贡献原文摘录.md。
- 本文件夹（D:\桌面\正文writing skill\优化交接_20261210）：lessons0–3.md 是从 11/20–12/09 对话中提取的作者反馈，按主题整理，引文带时间戳；skilltest/ 是 12/09 三轮测试的输入、输出和评审记录。

## 历史（按时间）
1. 9/28–10/4 摘要：以 DMPs/P17、Composite-Learning dual-arm、Residual RL 为主范文，在 P17、E01–E04 上测试，基本达标。
2. 10/5–10/10 引言：按整节、段落、句子三层学习，锚点 P17，辅以 P05、Fuzzy、ESO。大体可以，但贡献写得不好、篇幅偏短、贡献前两段缺文献；原计划下一步写 Section II/III，未做。
3. 11/22–11/25 论文第 4 轮修改（真机实验前），依次为：
   - R4-1：引言、III 节、附录；
   - 贡献 (i)：先写学习笔记，再仿 C01，11/23 定稿；
   - 摘要：先理清摘要与贡献的分工，11/23 定稿；
   - 补概念名 time–iteration memory；
   - Method：写学习笔记，定骨架，再按 II、III-A、III-B、附录逐段对照范文修改；修改流程与汇报格式于 11/25 由作者确认。
4. 12/8–12/9 真机实验后：重新确定 fast-AGP 相对 IL-SOGP 的改进逻辑（已定稿），III-A 开头已提交（1561816）；条件集段暂停。
5. 12/09：另写了 4 个以禁令为主的规则文件（robotics-paper-workflow / method-section / contributions-abstract / expression-ledger），又做了 3 轮自测，效果差。作者判定：内容、逻辑、表达都达不到顶刊水平。这些提交（2997ac1、9ab8b5f、f932065、f645191、97399a2）应回滚或重写。

## 已确认的方向
- 以正向范文为主：整段原文，标注每句的功能、衔接方式、句式和用词；规则只占很少篇幅，并以"应怎样写"表述。
- 不打补丁：每个问题先判断缺在哪一层（内容、范文选择、模仿颗粒度、流程），在那一层修改，不针对单个错句加规则。
- 沿用 skill 现有结构：范例库、各 section 指引、作者要求文件；新增的 Method 部分也按这个结构写。
- 测试不能只用本论文：结果由作者判断；评审标准是"与范文同一水准"。
- 迭代计划以作者在新对话中确认的版本为准。

## 核心经验框架（作者已基本认可，12/10）
1. 内容先行：先用中文写出本处的科学内容和逻辑（几句话），作者确认后再写英文；主张要有实现、证明或实验支撑；包装是在准确的前提下给核心构造取概念名，并在摘要、贡献、Method 中用不同层次表达。
2. 表达靠范文：找同一位置、同一功能的完整范文段落，模仿每句的功能、衔接、句式和用词，内容换成自己的；少数主范文维持风格，其他论文补充。
3. 流程：逐部分、先给示例；汇报格式（位置、范文及逻辑、原文/译文/修改稿/译文、一句理由、联动修改）；独立审查；作者确认后写入；最小改动，不在正文中回应审稿人。
4. 评判顺序：先逻辑和内容，再高级感，最后表达。

## 做法
以上面的框架为骨架，逐条回到原始材料，梳理出完整依据：
- 原对话：论文项目对话记录位于 C:\Users\user\.claude\projects\D--------response-ilc----tcyb--4-\*.jsonl，主要在 11/22–11/26 和 12/08–12/09；
- 论文项目的 notes 和提交历史；
- skill 仓库中的作者要求文件和范例库。
需要找出的是作者认可和否定的具体实例、对应范文原文，以及作者原话。lessons0–3 只用作索引，不作为结论直接采用。

## 目标、执行要求、流程与验收（12/10 定）
**目标**：用 skill 写 Abstract、Introduction/贡献、Method 时，产出在内容、逻辑和表达上达到顶刊范文水准，作者需要的手动修改尽可能少；换一篇论文同样适用。

**执行要求**
1. 每条经验都要有依据：作者原话，或作者认可、否定过的具体实例，以及对应的范文原文；不凭印象，也不凭 lessons 摘要。
2. 以正向范文为主：用整段原文，逐句标注功能、衔接、句式和用词；规则少而精，用"应怎样写"表述；不以禁令为主，不针对单个错句打补丁。
3. 遇到问题先判断缺在哪一层（内容、范文选择、模仿颗粒度、流程），只在那一层修改。
4. 沿用 skill 现有结构（范例库、各 section 指引、作者要求文件），不另起一套。
5. 不过度贴合 TCYB ILC 这一篇论文；这篇论文中作者认可的稿子只作为"认可实现"示例。
6. skill 文件用英文写，与作者用中文讨论；汇报要简洁。

**流程**
1. 梳理：按四类核心经验回到原始材料取证，写成一页《作者写作经验》，交作者确认。
2. 清理：回滚 12/09 的规则文件和补丁，其中有依据的要求并入作者要求文件。
3. 补范例：贡献和 Method 两部分，按整节、段落、句子三层写成范例条目，先给作者过目。
4. 写指引：摘要与贡献的分工、概念的分层表达、写作流程，用正向表述写入。
5. 测试：用未见过的材料（skill 已有的测试论文）和本论文的一两处，自主写作；子 agent 评审；汇报。
6. 每步经作者确认后再改，然后同步安装、提交并推送（只提交自己改动的文件）。

**验收**
1. 测试稿与同位置的范文相比：逻辑推进、句子功能、句式和用词处在同一水准；内容准确，没有超出证据的主张。
2. 在一篇未见过的论文上同样成立，而不只在本论文上成立。
3. 作者只需要做少量措辞调整，不需要重写逻辑或结构。
4. 最终是否通过由作者判断；评审 agent 判 PASS 只作参考。
5. skill 文件精简：范例占主体，规则只有少量正向条目，每条都附有依据。

## 逻辑优先阶段（12/10 定）
作者批准新方案：先只做逻辑层，表达层暂停（skill 基线 7621b4c）。第 7 轮原测试材料作废。

**目标**：给出作者材料（方法、代码、证明、实验结果），skill 能产出摘要、贡献、Method 的中文逻辑提纲，达到顶刊水平，作者基本不需要调整结构，并能泛化到其他论文。"逻辑"指：写什么、不写什么；顺序与衔接（问题怎么产生→导致什么→怎么解决→效果）；每部分写到哪一层（Method 写到实际计算式，摘要写作用）；每个主张有实现、证明或实验支撑，与最接近工作在原理上对比。句式、用词一概不管。

**学习文献**
1. 已确认范文：P05、C01、L03、R13、T02、P03、P17、K16、Fuzzy2023 等。
2. 新增约 10 篇同领域顶刊（来自作者论文库 D:\桌面\论文），按贡献类型覆盖，挑选理由见下表。
3. 每篇只拆逻辑骨架（中文）：整节小节顺序（是否按算法依赖）、小节开头（方法类别→局限机理→目的→设计）、新构造如何引出、公式前后各交代什么、性质与 Remark 放哪、摘要与贡献各写到哪一层。同一位置看多篇，找共同规律和合理变体，不以单篇为准。引文对照 PDF 核实。

| 编号 | 论文 | 期刊 | 贡献类型 | 挑选理由 |
|---|---|---|---|---|
| G01 | Composite Learning Variable Impedance Robot Control With Stability and Passivity Guarantees | RA-L 2024 | 新学习器 + 理论保证 | 变阻抗学习律与稳定/无源保证并存，看学习器与保证如何分节 |
| G02 | Spatial Iterative Learning Control for Robots in Contact With Unknown Environments | TCYB 2022 | 新学习器（ILC） | 与本文同属 ILC，看迭代学习律的引出与收敛分析位置 |
| G03 | Force, Impedance, and Trajectory Learning for Contact Tooling and Haptic Identification | T-RO 2018 | 新学习器 | 多个量同时学习，看多构造的整节顺序 |
| G04 | Human–Robot Interactive Skill Learning and Correction for Polishing Based on DTW-ILC | TCST 2024 | 新学习器（ILC） | 在已有 ILC 上加对齐机制，看"改进已有方法"的引出 |
| G05 | Event-Triggered Adaptive Neural Impedance Control of Robotic Systems | TNNLS 2024 | 新控制器 | 神经网络控制器 + 触发机制，看控制器设计与稳定性定理的组织 |
| G06 | Adaptive Fuzzy Neural Network Control for a Constrained Robot Using Impedance Learning | TNNLS 2018 | 新控制器 + 阻抗学习 | 控制与学习两部分的分工与顺序 |
| G07 | Neural Learning-Based Adaptive Force Tracking Control for Robots With Finite-Time Prescribed Performance | TIE 2024 | 新控制器 | 性能约束类控制器，看约束变换、控制律、定理的顺序 |
| G08 | Force Observer-Based Motion Adaptation and Adaptive Neural Control for Robots in Contact With Unknown Environments | TCYB 2025 | 估计器／观测器 + 控制 | 观测器如何引出、其输出如何进入后续设计 |
| G09 | Haptic Identification by ELM-Controlled Uncertain Manipulator | TSMC 2017 | 估计／辨识 | 辨识构造与控制的衔接 |
| G10 | An Optimal Variable Impedance Control With Consideration of the Stability | RA-L 2022 | 理论条件 | 稳定性条件如何推出并用于设计 |
| G11 | Modern Compliant Robot Control: Exploring Benefits From Singular Perturbation Synthesis | TIE 2025 | 理论条件 / 控制综合 | 理论框架先行、设计随后的组织 |

**测试对象**（SEDS、P02 在前几轮已用作测试并据此调过 skill，不再算未见论文，换成下列三篇；均不放进任何卡片；给测试 agent 方法内容，不给正文；提纲与论文实际逻辑对比）

| 编号 | 论文 | 期刊 | 类型 |
|---|---|---|---|
| X1 | Learning Stable State-Dependent Variable Impedance Control for Compliant Manipulation | TMECH | 学习器 + 稳定性条件 |
| X2 | Composite Disturbance Filtering for Interaction Force Estimation With Online Environmental Stiffness Exploration | TMECH 2025 | 估计器 |
| X3 | Robust Admittance Control of Optimized Robot–Environment Interaction Using Reference Adaptation | TNNLS 2023 | 新控制器 |
| Y1 | TCYB III-C 神经元输入构造 | 本论文 | 对照作者确认的逻辑 |
| Y2 | TCYB III-B 概述段 | 本论文 | 对照作者确认的逻辑 |

**优化要求与流程**
1. 范文卡加"逻辑骨架"：每步做什么、为什么在这里、可迁移什么；表达部分保留不动。新论文按需新增卡。
2. skill 流程：先整节提纲，再小节提纲，再段落提纲，全部中文；每步注明依据（代码、证明、实验）与参照范文；作者确认后才写英文。
3. 测试只交中文提纲，不写英文。
4. 出现逻辑问题，先回多篇顶刊确认确实是问题，再改卡里的逻辑骨架；不加禁止条文，不针对单篇打补丁，不加否定稿对照表。

**验收**
- 判不合格：逻辑错、漏必要步骤、顺序造成理解障碍、层次不对（过细或过空）、主张无支撑、对比不在原理层。
- 判合格：组织与参考答案不同但顶刊中存在这种写法。
- 连续两轮全部合格，再交作者抽查，才算逻辑层通过；之后再进入表达阶段。最多约 6 轮，仍不过就汇报主要障碍。

**其他**：每次改 skill 提交推送并同步安装。汇报用大白话：做了什么、哪里不合格、顶刊怎么写、怎么改的。需作者拍板的事单独列出，不自行决定。

## 自主优化阶段（12/12 定）
作者同意：顶层原则写进 skill；作者只确认核心创新点和整节提纲，其余自查；先做摘要、贡献、Method，再补引言和实验，最后整篇验收；并希望 skill 能自主优化。

做法、评审校准、停止条件见 [自主优化闭环.md](自主优化闭环.md)，它取代上一节的测试与验收方式。
