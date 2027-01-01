# 写作流程诊断：从中文提纲到英文段落

写作基线为 `0af9f4506aca2fdbe87ceb2c09186ecdb344efdc`。本轮只核对已归档稿件、提纲、事实与公开原文，尚未改写 Skill。

## 四处实际轨迹

### SILC-GP 摘要：事实材料有一条提纲没有选的关系

[R 事实 L3–6](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/b1d41e3be689cba1d47d8702542f3c55310f6171/analysis/gpt-audit-20261231/abstract/r4/facts/R.md#L3-L6)写明一次测量给两个系数一个方程。[实际写作者提纲 L48–55 与英文 L61](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/b1d41e3be689cba1d47d8702542f3c55310f6171/analysis/gpt-audit-20261231/abstract/r4/replication/a2.md#L48-L61)分别交代空间模型、跨轮稳定性、GP 共享与滚动修正。英文从两个系数及其预测用途进入 GP，共享的物理前提已写清，但没有说明实测力和位移提供怎样的系数信息。提纲本身未选这项信息。[一次后续处理 L19–23](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/b1d41e3be689cba1d47d8702542f3c55310f6171/analysis/gpt-audit-20261231/abstract/r4/replication/c2.md#L17-L23)补写了如何将系数变成预测力。它说明的是给定系数后的预测关系，读者仍无法从这一新增句得知如何用测量学习未知系数。该候选整段 203 词，[既有双评](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/b1d41e3be689cba1d47d8702542f3c55310f6171/analysis/gpt-audit-20261231/abstract/r4/replication/README.md)指出口述乘加影响句式。[冻结摘要](https://github.com/yzhongjobs-dotcom/silc-gp/blob/9a0b3c37cf18fa87f3f0cfc29c73cd73f8d5929a/manuscript/abstract.md#L3)改为一句给出观测约束和辨识边界，再以约束作为递推更新的输入，保留了学习方向。

同功能对照是 [Ajoudani、Tsagarakis 与 Bicchi，IJRR，摘要第二段](https://journals.sagepub.com/doi/10.1177/0278364912464668#abstract)。其段首先用前段的复合参考作为承接，指出它来自人体接口的位姿和肌电测量，下一句切换到接口能区分的两种估计，后句再交代腕部位置的单独用途。它选入的是数据来源和得到的信息，未把估计算法当作承接解释。SILC 有关候选指令到预测位移的实现关系另经[实际匿名首读](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/0f7666d62412083e07c5f2af51a960f6b707ed01/analysis/writing-pilot-abstract-prediction/pair-1.md)核对，未达到应在摘要补入的证据门槛。

### X2 引言：承接词指向正确，关系仍只写了一半

[试写 41 中文提纲 L65–69、英文 L83–87](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/5a902809dcaac3e775de91971ecbf83f690604b7/analysis/gpt-audit-20261231/introduction/runs/41.md#L63-L87)已列出动量、变形、未知刚度及交替估计。英文也按这个顺序写。刚度进入状态转移的段末之后，下一段以给定刚度的滤波开头，再写刚度更新 “requires information about these states”。这能承接两个状态，也说明了算法需要什么，尚未说明为什么动量预测偏差携带刚度信息。[试写 52 L71–73](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/5a902809dcaac3e775de91971ecbf83f690604b7/analysis/gpt-audit-20261231/introduction/runs/52.md#L69-L75)在介绍借用的 EM 之前解释刚度怎样影响变形对预测动量的作用，继而说明偏差为何可用于估计。[既有裁决 L17–23](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/5a902809dcaac3e775de91971ecbf83f690604b7/analysis/gpt-audit-20261231/introduction/reviews/23.md#L15-L23)明确察觉到这个差别，同时认可 41 稿把可观性与局部可辨识性的问题分段交代得更清楚。对比支持迁移解释与布局上的各自优点，不证明 52 的整段组织整体优越。

同功能对照是 [Xing 等，T-RO，§III 式 (11)–(13) 后](https://uwe-repository.worktribe.com/OutputFile/10888943#page=4)。原文先将估计值放回对应控制律，再把扰动式中的位置和速度与学习律中的信号对应起来，随后解释跟踪误差和运动量分别怎样驱动更新。它在主语变化的情况下仍推进同一条解释。只重提动量、误差或模型名称，无法代替这一物理对应。

### D2 引言：有界性写成了段落任务，没有写成可核对的句子

[试写 52 D2 提纲 L11–12、英文 L26–28](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/5a902809dcaac3e775de91971ecbf83f690604b7/analysis/gpt-audit-20261231/introduction/runs/52.md#L9-L28)有自适应、补偿残差、柔顺性和有界性字样。正文末段的主题是本文目标，所述只是要使跟踪误差有界，读者尚不能确定在什么前提下哪些误差获得何种结论。[试写 41 L27–31](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/5a902809dcaac3e775de91971ecbf83f690604b7/analysis/gpt-audit-20261231/introduction/runs/41.md#L25-L31)把证明结论与目标分开，明确给出过滤跟踪误差和估计误差的一致最终有界性及其前提。[既有裁决 L7–13](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/5a902809dcaac3e775de91971ecbf83f690604b7/analysis/gpt-audit-20261231/introduction/reviews/23.md#L5-L13)单独识别出这项差别，也保留了 52 中“未知界”所起的动机作用。问题是段落收尾的科学动作从报告已证结论变成重述研究目标。其结构和词语可以都自然，论证仍未闭合。

同功能对照是 [Li 等，T-RO，§III-A、式 (23)–(25) 后](https://scispace.com/pdf/force-impedance-and-trajectory-learning-for-contact-tooling-3t52bv8vut.pdf#page=4)。原文先给定理在跟踪上的含义，随后以式 (10) 的合量回指为什么不能推出各参数分别趋于真值，最后另列需要的激励条件并总结两类结论。该范例比较的是怎样将结论贴回证明对象，SILC 与 D2 均不迁移该文的定理。

### 空中接触 Method：知道结论有限，但英文略去决定变化方向的关系

[事实 L15–19](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/f78440f2cc74019dc57569e35aa3586d37efae7c/analysis/gpt-audit-20261231/method/pilot/input.md#L13-L19)同时给出实际更新、历史割线绝对值及当次代价差。[试写 2 L89–107](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/f78440f2cc74019dc57569e35aa3586d37efae7c/analysis/gpt-audit-20261231/method/pilot/drafts/2.md#L89-L107)先列理想变化和实现替代，随后从步幅转到正代价时参数仍下降，再作不保证收缩的判断。其结论谨慎，但主题一直在参数的步幅和方向，读者在这一段得不到当次代价是升还是降的判据。[试写 3 L85–91](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/f78440f2cc74019dc57569e35aa3586d37efae7c/analysis/gpt-audit-20261231/method/pilot/drafts/3.md#L85-L91)在解释参数下降后显式转向代价差，展示代回结果，并区分历史斜率幅值与当次斜率符号。[既有比较](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/f78440f2cc74019dc57569e35aa3586d37efae7c/analysis/gpt-audit-20261231/method/pilot/result.md#L24-L28)确认这一局部差别，但比较方向不稳定，两题的总体结果不足以保留当时改动。

第 3 稿的做法与 Li 等 §III-A 一样就地交代哪个量可用来判断什么。另一个同功能原段是 [Chen 等，T-RO，Remark 4–5](https://fileserver-az.core.ac.uk/download/629894668.pdf#page=8)。原文先说明仅用垂直推力的判据能简化什么，再指出垂直推力不足时六维推力仍可能维持稳定，下一节由这个明确反例引出。写法不同，一个把实际量代回关系，另一个明示反例，均让读者能看出结论边界为何存在。

## 信息结构能解释什么

[Daneš 1974 原文](https://www.degruyterbrill.com/document/doi/10.1515/9783111676524.106/html)将已知与新信息、主位与述位作为可区分的问题。[Lorés 2004 §3.2](https://www.sciencedirect.com/science/article/pii/S0889490603000528)将语步组织与主位推进并读，语步样本为 36 篇语言学期刊摘要，§3.2.3 的主位推进对照取两类各 10 篇。此处只借用方法，未用其学科分布作为机器人语料证据。[Moreno 与 Swales 2018 正文引言](https://www.sciencedirect.com/science/article/pii/S0889490617303332)指出功能边界并无通用最小句法单位，而且隐含的因果关系可能没有专用表达标记。

三个可观察位置因此需要分开。R 的证据在材料里，但中文提纲漏选。X2 的提纲给了主题和程序顺序，英文写出两步怎样交替而弱化了信息为什么有用。D2 的提纲只有抽象功能词，英文又把结果改成目标。空中接触段先承接熟悉量却没转向段落最后需解释的量。这些对照显示同一类失败可以发生在不同阶段，同时证明重提主语或使用承接词不能诊断每个关系是否写出来。它们不能证明逐句迁移本身造成了遗漏，当前没有过程对照可隔离这一因果。

## 可检验的下一步

试验中为 X2 补充 [Park 与 Khatib，IJRR，§1 刊页 577](https://manips.stanford.edu/publications/pdfs/Park_2006_IJRR.pdf#page=3) 为主范文。从说明力控制带宽的作用进入主动观测器，再区分中等刚度变化与更大变化，在线刚度估计因此成为针对后一情形的设计。该段还交代这一估计怎样用于力控制带宽和虚拟弹簧。Xing §III 用作技术关系表达的补充，Park 与 Khatib 的引言段落用于核对引言的取舍与推进。两组看到同一冻结材料。

- **实验只改一处工作方式。** 中文提纲与证据核对保留。在段落进入英文时，试验流程先从一篇功能相同的原文中看连续几句怎样把关系写完，再选择句式。对最关键的一处承接，提纲须交付带实体的科学关系（例如某观测限制哪个量、哪个条件只支持哪个结论），而非仅记录“提出差距”“解释更新”“给出保证”。不预设该关系在一条或几条句子里完成，也不强制某种段首或句式。逐句对照和独立润色保留，不增加一个全稿审查环节。
- **先用旧稿配对短段修订。** 使用同一版本历史英文、同一事实便笺和同一篇相邻范文，在相同模型、相同指令及近似相同篇幅下对照“现行写作步骤”与试验步骤。先对 X2 从增广模型交接到滤波与参数估计（41 稿 L83–85）和空中接触从实际更新到代价变化（2 稿 L95–107）做一次小规模试验，同一书面说明覆盖两个任务。准备时保留原句功能、句首所从何处承接和科学关系三个观察项，但不把它们变成得分或贴标签作业。保留各自未经润色的英文、中文提纲和一次既有润色后的英文，以定位改善发生在哪一步。
- **设置反例。** 在匿名呈现中加入现成的对照：X2 41 对可观性和局部可辨识性的分开表述，以及 SILC 冻结摘要在已经明确候选位移、未提交参考和同轮优化时不必推导执行映射的情形。若修改只是加细节、把两项条件重新挤在一句或机械重复句首，即未达标。SILC 摘要不再另发本轮写作任务。
- **判定依据。** 写作者不见原诊断或优秀对照稿以外的参考答案。独立读者只看匿名文本，先各自复述，再比较专业、准确、简洁和清晰，完成后核对源事实。只认具体关系能否由段落独立读出、语言负担有没有变化。若两段无可观察收益，或有效的对照受损，保留现行指导。局部双向收益才值得用 D2 或新题做一次迁移复测，届时再决定是否修订入口，仍不计入封存验收。

两份共同试验材料已冻结于 [revision-input.md](revision-input.md)。写作者只收到该文件及各自的工作步骤。基准只用当前 Skill。候选附加的唯一操作为：在选择个别句式前，先对读同功能的范文连续几句，在中文提纲中注明它们完成的关键科学关系，并用稿件的实际对象写出对应关系；如果研究需要，允许调整句边界。两组都保留原有事实核对、专业表达要求与最终润色。
