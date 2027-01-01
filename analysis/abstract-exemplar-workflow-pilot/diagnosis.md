# 摘要写作流程诊断

## 上轮结案

[上轮表达试验](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/651ca0a45eaae4c9fe55fd099e779a1d4ed2e5c0/analysis/writing-pilot-information-packaging/trial-1.md) 的末次匿名读者记录为 `6b370b62-4f14-83eb-a2cf-35b3a7ea01ae`。据负责人复核，D1 基准的科学表述略优，SILC 两稿并列。D1 的候选可能让读者理解为直接拟合力读数，事实是由测力构造指标再调参数。两名写作者共同见到具体问题和改法，不能把结果归因于指导。原 Skill 未采用该操作。此处评阅结果来自负责人转述。

## 冻结 SILC-GP 摘要

[SILC-GP 英文审阅稿摘要](https://github.com/yzhongjobs-dotcom/silc-gp/blob/9a0b3c37cf18fa87f3f0cfc29c73cd73f8d5929a/manuscript/paper_draft.md#L3-L5) 已准确交代重复关系、单次观测约束、共享表示、滚动参考和代理仿真的比较。跨轮复用靠固定地点响应重复，跨块利用靠空间关联与共享响应。第三句提出独立网格更新的限制，接下来依次介绍跨轮假设、单次观测的识别限度、联合 GP，第七句才由锚点回答跨块信息怎样共享。读者要跨过另一条观测识别链，才能把锚点与开头的缺口接上。第八、九句对预测和控制的承接更直接。仿真结尾给的是整套控制器对 MILC 的比较。引言把空间相关、网格内变化和个别位置预测连得更完整，实验 §III-B 明确首轮差异也涉及先验和同轮更新。这指向动机、机制和证据如何协调。冻结稿经作者审阅，无法反推出最初使用了哪条写作指令。[引言核对](https://github.com/yzhongjobs-dotcom/silc-gp/blob/9a0b3c37cf18fa87f3f0cfc29c73cd73f8d5929a/manuscript/paper_draft.md#L15-L21) · [实验结果](https://github.com/yzhongjobs-dotcom/silc-gp/blob/9a0b3c37cf18fa87f3f0cfc29c73cd73f8d5929a/manuscript/paper_draft.md#L607-L644)

旧 D1/X2/R 配对给了旁证。D1 增加预设轨迹族和逐轴系数后，读者指出主干宾语里的修饰层数增加。X2 说明比例关系时用了同词根回环。R 的候选要读者靠口述乘加确定模型角色。现有指导已要求明确谓语和科学主语，值得追查的是起草时如何分配关系。旧配对无法证明逐句起写是原因。[旧盲审与复述](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/b1d41e3be689cba1d47d8702542f3c55310f6171/analysis/gpt-audit-20261231/abstract/r4/replication/README.md) · [局部定位](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/651ca0a45eaae4c9fe55fd099e779a1d4ed2e5c0/analysis/writing-pilot-information-packaging/README.md)

## 同功能顶刊原文

- Li 等 T-RO 在提出交互控制器后，用各自有谓语的分句区分参考轨迹与力、阻抗承担的作用，再分别交代分析和展示。一个设计的两个作用可以在同一句内表达清楚。[论文公开版本摘要](https://scispace.com/pdf/force-impedance-and-trajectory-learning-for-contact-tooling-3t52bv8vut.pdf#page=1)
- Chen 等 IJRR 先说明空间平稳假设怎样使不确定性无法指示误差，再提出非平稳核。制图比较之后，摘要重新取起不确定性，说明它怎样引导下游路径规划。科学对象在前后承担了不同的作用。[出版商摘要](https://journals.sagepub.com/doi/abs/10.1177/02783649231184498)
- Jankowski 等 IJRR 第一条线从接触动力学接到方差预测，再接方差约束。第二条交代接触知情采样针对需要建立或断开接触的情况，然后转向长时域推送展示。同一个设计的作用可以跨句展开。[出版商摘要](https://journals.sagepub.com/doi/10.1177/02783649251318046)

Moreno 与 Swales 将常见语言形式与所承担的交际功能联系起来，区分显性形式和由语境推得的关系。Lorés 从信息推进另看一遍摘要，提示需要观察语段的写作功能与科学对象在相邻句中的交接。Biber 与 Gray 的语料结果解释了为什么专业的短语压缩常能让读者高效阅读，也会使某些关系变得依赖推断。这里借用分析尺度，具体写法取自机器人期刊原文。[Moreno 与 Swales](https://www.sciencedirect.com/science/article/pii/S0889490617303332) · [Lorés](https://www.sciencedirect.com/science/article/abs/pii/S0889490603000528) · [Biber 与 Gray](https://jan.ucc.nau.edu/biber/Biber/Biber_Gray_2010.pdf)

## 可证伪的解释

现行摘要[提纲第 5 步与写作段](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/0af9f4506aca2fdbe87ceb2c09186ecdb344efdc/skill-candidate/robotics-paper-writing/sections/abstract.md#L149-L175) 规定在中文提纲中先给每句找 A09 同功能原句，英文起稿时保留结构。与此同时，核心原则要求下一句接住上一句交出的对象。当一个科学关系横跨句子时，作者自己的交接顺序可能与已选句式互相牵制。候选把整段范文的推进放到起稿时，单句卡作为局部资源，保留中文提纲、证据核对与独立润色。这个试验检验整套替换，无法把收益分配到每处文字。

## 新题来源

独立准备者从已转入调试组的 S06 事实笔记打乱改写英文事实便笺，未查阅目标摘要。该研究曾用于贡献验收，本轮独立起草完整摘要。便笺区分 120 ms 的开环离线预测与 180 ms 闭环实物试验，避开旧笔记中混用的约 6° 误差。4.0 Nm 是平衡设定值，较高增益时实测峰值接近 5 Nm。历史目录仍有封存命名，S06 的调试状态已按基线分组登记核实。[冻结事实来源](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/0af9f4506aca2fdbe87ceb2c09186ecdb344efdc/优化交接_20261210/自主优化/第20轮_由总到分/封存验收/材料/S06_材料.md#L31-L115) · [分组登记](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/0af9f4506aca2fdbe87ceb2c09186ecdb344efdc/优化交接_20261210/论文分组.md)
