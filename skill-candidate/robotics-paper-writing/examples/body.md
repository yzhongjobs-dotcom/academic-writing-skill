# Body examples B01–B15: whole manuscript, paragraphs, guarantees, results and ending

Used with the section file of the current task. Each card quotes original consecutive sentences with their analysis and transfer conditions; the science of an exemplar never transfers.

| Task | Cards |
|---|---|
| Whole manuscript and evidence division | B01, B13 |
| Literature paragraph (Introduction) | B02 |
| Contribution paragraph | B03 |
| Method paragraphs and equations | B04, B06, B07; B14 for combined control |
| Reason for a scientific decision | B05 |
| Guarantees and criteria | B08, B09 |
| Comparison results | B10, B12; B14 for explaining a role |
| Discussion and conclusion | B11; B15 for complete conclusions |

**Sources.** A cards use the author's current abstract selections and retained local illustrations. B cards in this file retain the earlier body evidence and source IDs; task-linked Introduction learning identifies original selections and explicitly marked adaptations separately. PDF pages count from the first file page; cards give sections, paragraph opening words, and ranges. For A cards and body cards in this file, quotations only join layout line breaks and repair end-of-line hyphenation and ligatures. An ellipsis marks an omission; text on either side is not evidence of consecutive-sentence progression. Source grammar and evidence-strength issues remain in selection notes. Abstracts, body, captions, equations, and cross-section links are distinguished.

## 正文：全文与章节组织

### B01｜双组件系统：正文结构、验证分组和摘要承诺互相对应

**功能／定位。** [P17] PDF p.1 Abstract／§I，p.2 §II，pp.3–4 §III，pp.5–7 §IV，pp.7–10 §V，p.10 §VI。这是全文与章节证据，不能当作同段连续句。

| 原文位置 | 信息与后续用途 |
|---|---|
| 摘要／引言 | 区分 motion generation 与 trajectory tracking；A06 的轨迹输出交给控制器 |
| §II Basic Model of Discrete Movement | 先交代 DMP 的动态结构，供 §III 的多示教估计使用 |
| §III Learning of the Motion Model | Problem Description → Learning From Multiple Demonstrations，得到可生成运动的模型 |
| §IV Adaptive Neural Control | Dynamics Description → RBFNN → Controller Design，支持闭环分析 |
| §V Experiments | 分别测试 NN controller 和 DMP motion model，随后 pouring／drawing 检验模型用途 |
| §VI Conclusion | 回收运动学习与跟踪，不新增实验 |

**原文短上下文。** p.7 §V 首段：

> The proposed system is tested by two groups of experiments: the test of the NN-based controller and the test of the DMP-based motion model.

p.7 §V.A 首两句：

> In this group of experiments, the performance of NN learning is tested, which compensates for the uncertain manipulator dynamics caused by the payload. The experiments are performed on the Baxter robot that has two seven degrees-of-freedom arms.

**具体实现。** 章节不是按“先讲方法、再堆实验”分隔：DMP 的输出成为控制器 reference；验证节首句先声明证据分工，再进入硬件与工况。该开头承担 section roadmap，不是性能主张。Drafting 可用作者的“任务／对象／支持证据”安排章节和小节；Polishing 检查实验标题与本节测试对象是否一致。

**取舍与变体。** 不学 `performance … is tested, which compensates`的含混回指，应明确是 NN learning／controller 补偿动力学，而非 performance。系统不必须每模块一个实验。另一合理顺序是 P09 p.4 §III 先仿真、p.7 §IV 后证明、p.8 §V 实机；实读这些标题确认顺序，保证与证据对应才是可迁移关系。

### B13｜章节入口：指出前节产物如何支撑当前构造

**功能／定位。** [P12] PDF p.8 §IV “Learning a GAS ADS With Predefined Position Constraint”首段；上文 §III 已学习 NEUM，后文 §IV.A 从原 ADS 学习起步。

> In this section, we first learn an original ADS ˙x = o(x) with a desired equilibrium point, i.e., o(0) = 0, using a modified Gaussian process regression (GPR) algorithm [47]. Then, we introduce an approach to formulate a GAS ADS by combining the original ADS and the NEUM learned in the previous section. Except for considering the global stability, we further show that we can add a predefined position constraint to the learned ADS, which may be valuable for some robotic tasks. Moreover, we analyze the generalization ability of the learned ADS in areas away from the demonstration area by utilizing the flexibility of the NEUM.

**组织与句法。** 首句交代本节新输入；第二句明确 previous section 的产物和当前输入如何组合。第三句增加约束，第四句才转向示教区外分析。`original ADS`、`GAS ADS`、`learned ADS`修饰对应构造状态，不能为了不重复改成无法回指的同义词。

**可迁移实现。** 对复杂方法章节可先给短路线图：当前新对象、已有对象、组合后性质、分析范围。Drafting 只预告本节实际内容；Polishing 删纯粹“本节提出一种方法”的空引导，必要时写出先后依赖，而非增加连接词。

**取舍与变体。** `Except for considering`表达附加关系不够自然，不作为搭配学习；may be valuable 是潜在用途，不能改为已证价值。若当前小节对象已由标题和前段充分定义，可以直接从条件或定义开始，无需每节都再写 roadmap。同一论文的章节导读和摘要承担不同功能，不应逐句重复。

## 正文：段落展开与连续句

### B02｜文献段：通过观测输入和控制动作比较路线

**功能／定位。** [P11] PDF p.2 §I.A “Previous Works in Human–Robot Interaction”，段首 “Facing uncertain human behaviors”。首三句为相邻句；下面另列的段末句与它们相隔数条方法，不能拼成四句连续链。§I.B 随后改谈环境侧，§I.C 才合并问题。

> Facing uncertain human behaviors, a number of works estimate the human impedance or intention to dynamically adjust the robot’s impedance parameters for efficient and stable interaction. For instance, it has been proposed to regulate the robot impedance using muscle activity measured with surface electromyography, although the underlying control is limited by the large signal variability and neural constraints [1], [2]. To address these limitations, several approaches used the force and position information of the human limb, which can be directly measured by sensors, to infer their impedance and adjust the robot’s impedance correspondingly [3], [4].

**同段后续上下文。** 后面依次讨论其他 intention／impedance 推断、velocity heuristic、probability／time-series、改 reference trajectory 等路线，最后一句是：

> However, previous works do not explicitly consider concurrent interactions between the robot, human operator, and environment.

**组织与句法。** 首句由不确定的人体行为引出该段比较范围；`For instance`给具体信号路线，although 限定信号方案；`To address these limitations`引出可直接测量的力／位置。关系从句限定传感可测的是 force/position information，主句的 infer 作用于 impedance，测量与推断没有混同。段内后来也有 alternative 控制动作，而非每句都说“旧方法失败”。

**可迁移实现。** Drafting 文献段落组时按“什么输入、推断什么、改哪个控制量、在哪个设置有效”选择相关信息；Polishing 检查比较项是否同层及量的来源是否改变。具体可用的关系是 `use measured force and position … to infer impedance`，前提是作者文献确有这些观测与推断。

**取舍与变体。** 原文整段较长，不迁移作者逐项罗列的篇幅。这里的 previous works 是该文综述集合，不能推广为当前全部文献，更不能从作者未提供某篇信息制造 gap。可分成 EMG／测力位置与 motion-based 两段，只要段落组的比较任务完整；独立 Related Work 和 Introduction 内文献段都合理。

### B03｜贡献段：由耦合矛盾许可设计动作

**功能／定位。** [P11] PDF p.3 §I.C “Contributions … Human–Robot–Environment Interaction”首段全段；前面两组文献分别处理人机和环境交互，后段再讨论学习如何用于 carving／grinding／polishing。

> Different from the aforementioned works that considered either the interaction between robot and environment, or the interaction between robot and human, we will consider here both the human operator and the environment. We will design a robot controller that automatically infers the intention of the human and adapts to an uncertain environment by learning the resulting impedance to improve the task performance. It is not a simple combination of two controllers for robot–environment interaction and human–robot interaction, as the two control objectives can be contradictory, leading to a conflicting trade-off between maneuverability and contact stability as discussed above. Our idea is to maintain the robot’s maneuverability by inferring the human intent while only introducing additional impedance to deal with the environmental disturbance and, thus, ensure contact stability. As a result, both the maneuverability and the contact stability can be ensured during the human–robot–environment interaction, and the conflict between the human effort and the task performance is addressed.

**组织与句法。** 五句分别转换设置、设计动作、不能简单组合的理由、应对该理由的机制、目标回收。`as … can be contradictory`给具体原因；`by inferring … while …`明确两条动作的不同职责。主语由 we 到 it／objectives／our idea／two goals，变化服从论证焦点。

**可迁移实现。** 贡献并非堆两个模块：先明确组合会遇到什么技术冲突，再用实际设计解释如何处理它。Polishing 追问“our idea”的动作是否回应上一句的冲突；若作者仅组合模块而没有冲突证据，不借用这个否定句型。

**取舍与变体。** future `we will`是作者行文偏好，本稿可用 we develop／the controller adapts 等已完成设计的叙述。最后句保证须回到实际模型和证明，不复制为无条件能力；conflicting trade-off 有语义重复。连续段落与有内容的贡献列点都是合理实现，不能据此固定贡献段长度或第一人称比例。

### B04｜方法段：四种主语，连续的估计—应用对象链

**功能／定位。** [P01] PDF p.2 §II.A “EMG-Based Variable Stiffness Estimation”首段全段；前一节入口说明该模块的位置，后一段才给人臂刚度坐标变换式 (1)。

> This modality is developed to enable the robot to learn a proper stiffness regulation strategy from the human tutor during demonstrations. To do so, the human tutor’s limb endpoint stiffness is estimated first. The EMG signals extracted from the tutor’s arm are used to monitor the muscle activation for the stiffness estimation. Subsequently, the estimated human endpoint stiffness profile is transferred to the robot as the gains in the joint impedance controller.

| 句位 | 主语／谓语与信息顺序 | 为下句提供什么 |
|---|---|---|
| 1 | modality → is developed → 学习目的／示教阶段 | 要学习的是刚度调节策略 |
| 2 | limb endpoint stiffness → is estimated first | 必须先得到估计量 |
| 3 | EMG signals → are used to monitor → activation／估计用途 | 估计所依据的信号角色 |
| 4 | estimated stiffness profile → is transferred … as gains | 估计输出变为控制器参数 |

**可迁移实现。** 先确定目的与待估计对象，交代输入及观测量，再写输出的下游用途；各句可变换主语和语态。Drafting 不需要四句齐全，但不能把 EMG 当成直接测刚度。Polishing 查看 monitor／estimate／transfer 是否作用于正确对象；`as gains in … controller`表示参数映射，不等于把物理刚度直接“施加”给机器人。

**学习性改述。** 在上述已给事实内，可将末两步写为：`EMG signals are used to monitor muscle activation for endpoint stiffness estimation. The estimated stiffness profile is then mapped to the gains of the robot’s joint impedance controller.` 这保留观测、估计用途与参数映射，删去原段的宽泛评价。它只演示两个操作的清楚表达，不能代替当前作者缺失的估计模型或把任务内容直接复制进其他稿件。

**取舍与变体。** proper、enable 等宽词非必选；当题目和前文已清楚，可直接以待估计量或信号开头。主动实现可明确 signal-processing／estimation model 的施事者，但需要作者确有该模型；不能仅为改被动句而补造步骤。这是信息链，不是要求每句保持相同语法主语。

### B05｜方法选择段：承认解析路线，再说明实验测定理由

**功能／定位。** [P19] PDF p.5 §V “Stability Region”第二段全段，首词 “The stability region”。前一短段设定研究对象，后文才给线性情形与具体实验参数。

> The stability region in the impedance parameters space could be estimated analytically (see, e.g., [24]). However, many authors have observed that the actual bounds of the stability region are dependent on the robot’s hardware and, in the case of interaction with a human operator, also on the impedance of the human arm, which cannot be accurately modeled and evaluated [19], [20]. A further complication here is represented by the null-space stability for the presence of redundant DOFs [30]. Therefore, in this study, the stability region has been found experimentally.

**组织与句法。** 首句说明可行理论路线而非立即否定它；第二句以 many authors 归属已有观察，并把人臂依赖放在交互条件中；第三句引入冗余 DOF 额外问题；第四句仍以 stability region 为对象，experimentally 区分测定途径。However 是范围转折，further complication 是新增障碍，Therefore 是方法选择的结论。

**可迁移实现。** Drafting 先写作者为何未沿用一条原本可行的路线，理由应涉及真实对象和条件；Polishing 将空泛“therefore we propose”改为可回指具体限制的决定。`estimated analytically`与`found experimentally`不是风格同义词。

**取舍与变体。** 可将长第二句拆成硬件依赖与人机条件两句，只要归属及作用域保留。`is represented by`和`for the presence of`较重，不是推荐固定搭配；可以选择直接 complication arises from 等普通实现，但须保持零空间问题。没有该类限制时，可直接给方法，不要求每段都先否定解析路线。

### B06｜扩展段：新任务条件改变系数，再修改已有控制律

**功能／定位。** [P11] PDF p.5 §IV 首段全段。段落从左栏底连续到右栏顶；回看 PDF 确认不是两个段落。§III 是非重复任务自适应控制，后续式 (19) 才写新的扰动形式。

> When the robot performs a repetitive task, the environment has spatial periodicity, thus, the disturbance can be considered as a function of the position as discussed in [26]. To further elaborate, instead of constant matrices, coefficients of the disturbance are spatially periodic, i.e., their values are the same for the same position in different iterations. We modify here the adaptive impedance control proposed in Section III for repetitive tasks, making it suitable for space-related disturbances with varying coefficients. The subscript s is used for space-related variables and time-related variables are without s. The subscript i of a variable denotes its iteration number.

**组织与句法。** 任务条件首句 → 系数的同位置跨迭代含义 → 修正 §III 控制 → 索引定义。第二句不是再说一次 repetitive，而是将第一句条件落实到系数；第三句明确修改对象；两个短定义供下一式使用。

**可迁移实现。** 适用于同一方法在新条件下的扩展。Drafting 把“什么条件变了、哪个对象因此变了、旧方法哪处要改”写清；Polishing 检查是否只靠 When／thus 建立不存在的因果。`same position in different iterations`比只写 spatially periodic 更具体，只有作者模型如此定义时才使用。

**取舍与变体。** 重复任务不普遍意味着环境空间周期，不能迁移为机器人领域事实；首句是本研究设置。原文逗号串连与 `We modify here`字序不作优选句型。短索引句可保留，也可按变量定义合并；当不涉及迭代，没有理由加入这套下标。非重复与重复条件的重复用于标识不同保证，不能按无用词删去。

### B07｜公式前后：将建模假设、目标和权衡留在同一段

**功能／定位。** [P16] PDF p.3 §III.A “Reference Trajectory Shaping”首段、式 (5) 及紧随解释；此前 §II 已定义动力学，后续式 (6) 用阻抗模型求解代价。以下前引三句为连续句，后引在式 (5) 后，不能去掉公式当作四句直接相邻。

> While interacting with the human, the robotic exoskeleton will track a new trajectory that deviates from the desired trajectory, which is due to the human subject’s intention. In general, the human intention can be represented by the new trajectory, namely reference trajectory. Considering the decrease in the interaction force and the convergence of the tracking errors in the meantime, we assume that the adaption to the desired trajectory is to minimize the following cost function:

**式 (5) 后的局部解释：**

> Then, there is a balance between the human force and the error of the reshaped trajectory.

**组织与句法。** 首句为交互情境，次句命名本文的意图表示，第三句把 force 与 error 双目标对应到 minimize cost，并用 we assume 标记建模决定。公式后不是重列参数，而是说明权衡含义；具体 R／G 权重仍在式后的定义中。

**可迁移实现。** Drafting 将作者选择的表示与双目标交代在公式前，公式后说代价结构意味着什么；Polishing 修复“裸公式”或不明所以的优化，而不添加作者未提出的优化问题。`represented by … reference trajectory`是模型表示，不能自动写成已直接测得人的意图。

**取舍与变体。** 原文 which 回指、adaption／in the meantime 和泛化 `In general`不作为标准表达；具体稿可改成明确的模型内陈述。公式作用若已由上段解释，例行等式无需重复动机。这组证据不能推导每段必须“目标—公式—解释”齐套。

## 正文：条件保证、比较与结尾

### B08｜定理句：约束、方法和保证相邻而不混同

**功能／定位。** [P08] PDF p.5 §III Theorem 1 全陈述（不含随后 Proof）；前面式 (35)／(36) 定义控制器与自适应律，(11)／(12) 在前文定义约束。

> Theorem 1: For the unknown robot manipulator in (1), when the initial conditions are within the output constraints in (11) and (12), the tracking error ei in (10) can be fixed-time convergent without violating the constraints when the NN controller in (35) and the adaptive law in (36) are employed. Moreover, all the closed-loop signals in the system are GUUB.

**组织与句法。** For 指系统域，第一个 when 指初值域；tracking error 是被断言 fixed-time 的对象；第二个 when 指采用的控制器／自适应律。末句改谈 all closed-loop signals 的 GUUB，是另一个保证，而非固定时间的同义换说。

**可迁移实现。** Drafting 先确定保证对象、条件和方法，写在同一语义单位内；Polishing 可将初值条件独立成句，下一句明确用 under those conditions／under the stated controller 等回接，不能切断适用范围。`without violating the constraints`修饰同一跟踪保证，需要保留。

**取舍与变体。** 原文 can be fixed-time convergent 不必照搬为优选语法。长句也不是质量证明，若符号关系易读可保留，若过载可拆；不用 30 词阈值判断。finite-time、fixed-time、GUUB 与 SGUUB 是不同性质，不进行“更高级词”替换。此卡学习陈述组织，未复算定理。

### B09｜上下界的物理后果与跨节判据修正

**功能／定位。** [P18] PDF p.8 §IV “Vertical-Thrust-Based Stability Criterion and Enhancement”开头第二段全段，后续优化求最大／最小推力；同页 Remark 5 在 §V 前。前段的四句连续；Remark 与新标题是跨节关系。

> When the vertical thrust is too large, the robot may fall due to the support leg’s torque limit. When the vertical thrust is too small, the forward and lateral contact forces may not be sufficient to suppress the robot’s inertial and fluid forces, resulting in the support leg slipping. Setting the appropriate vertical thrusts is necessary so the robot will not fall or slip. We need to find the maximum/minimum vertical thrusts that can be applied to the robot body without losing stability.

**Remark 5 的连续前五句：**

> Although it possesses the above advantages, the criterion in this section only uses vertical thrust. Once the robot cannot maintain the prescriptive balance by adjusting the vertical thrust, the criterion regards that the robot is unstable. However, the robot may still be stable when using the 6-D thrust. That said, the criterion is slightly conservative. Thus, we need to use the 6-D thrust to improve its necessity and the accuracy of judging the robot’s stability.

随后另说恒定 relaxation 的限制，再进入 §V “6-D-Thrust-Based Stability Criterion and Enhancement”。

**组织与句法。** 句首条件对举给两种不同失败后果，第二句的 resulting in 指向支撑腿打滑，不是第一句的跌落。前段末句从这两个后果导出允许推力范围。Remark 将“竖直调整失败”与“所有推力都不可行”区分，随后新章节扩大判据输入。

**可迁移实现。** Drafting 按作者确有的上下界分别写条件与后果，再引出区间／判别量。Polishing 防止将两方向压成“增加推力提高稳定性”。必要性、充分性和可行范围须按实际定理表达；可以用两个短条件句，也可合成对比复句。

**学习性改述。** Remark 中的关键区别可以直接说：`Failure of the vertical-thrust test does not rule out stability with six-dimensional thrust.` 这里没有断言六维推力必定能稳定，只保留原文的可能可行性；后文仍需给作者实际构造的判据和条件。它是特定原文关系的另一实现，不是所有“旧方法失败”都能套用的反驳句。

**取舍与变体。** 原文 `regards that`、`prescriptive balance`、`improve its necessity`不作默认搭配；应澄清判据保守性／适用范围，不能借润色改变数学性质。跨节扩展不是普通句间衔接范例。Remark 的必要条件重复承载不同判据，不能机械删去。

### B10｜结果段：先区分指标，再限定趋势和解释

**功能／定位。** [P19] PDF p.11 §VII.D “Variable Versus Constant Impedance”，段首 “For the sake of completeness”，全段。前文已交代五名受试者、Fig.15 的 H／路径长度误差、Table I 的 t-test；本段只比较 high／low constant damping，不是 variable 与 constant 的全部结论。

> For the sake of completeness, the results of the comparison between high and low constant damping parameters have also been reported. By observing Fig. 15 and Table I, the advantage of using high damping parameters for accuracy appears clear and statistically significant. The execution time improves when low damping is adopted since the robot become lighter and easier to move (see Fig. 16). However, the result on the execution time is not statistically significant: This is probably because the subjects were instructed to prefer accuracy over speed during the execution of the task, which has led to a higher dispersion of the data related to execution time.

**组织与句法。** 首句界定这是一项补充比较，次句将 high damping 的精度与图／表绑定；第三句换 execution time 及 low damping 条件，第四句 immediately 限定同一指标的统计地位，再用 probably 提解释。换主语正好体现换指标，不能把两句合成“总体更好”。

**可迁移实现。** Drafting 报两个方向不同的指标时，让 comparator／metric／condition 同位，统计限定贴近所属指标；Polishing 让“时间更短”保留为未显著趋势，解释留在可能层。更直接的指标名来自前文定义，不可以仅凭 accuracy 猜误差方向或指标值。

**学习性改述。** 本段的两项发现可分别写成：`High damping produced significantly better accuracy in this comparison. The execution-time improvement with low damping was not statistically significant.` 这里没有推断阻尼必然造成结果，也没有把趋势删掉；前文仍需保留真实比较设置和指标定义。解释是否另写一句由当前任务决定，不强制在每个结果段都添加原因。

**取舍与变体。** `For the sake of completeness`与图表全套复述未必值得占主文；若是次要比较可按本稿意义压缩。`robot become`的语法错误不迁移。该段 since 的因果比证据可能更强，末句 `which has led`也偏确定，应按作者实验设计决定能否保留。紧邻上一段的 “guarantees the best performance”不作为优选表达：这个指标与统计分离的段落是学习对象，不全盘认可整节措辞。

### B12｜组件比较：固定输入后才能解释消融差异

**功能／定位。** [P06] PDF p.12 §IV.C “Ablation Study”开头的比较目的与固定因素段，随后列两种 variant。此前 §IV 给两主控制器任务结果；本小节明确要区分 sZFT 重建与 directional adaptation。

> In addition to the two main controllers, we performed an ablation study to isolate the contributions of the reconstructed sZFT (Section III-A) and the directional impedance adaptation (Section III-E).

> Importantly, the nominal ZFT was kept fixed throughout the ablation study. It was generated from simple kinesthetic demonstrations and was not optimized for the two tasks and pegs. Videos illustrating the kinesthetic teaching procedure for the parkour and peg-in-hole tasks are provided on the project website.

**结果上下文。** 原文随后区分 uniform adaptation＋reconstructed sZFT、directional adaptation＋nominal ZFT 两变体，报告前者两场景失败；后者 parkour 停止，圆柱 peg 达 30/30，但方形和星形失败。最后推断是针对这些设置的 directional factors 来源，不是所有机器人控制的充分必要性定理。

**组织与句法。** 小节首句给比较目的与两待分离组件；下一段以 nominal ZFT 为主语说明固定因素，再追溯生成来源和未优化状态。句子的 fixed／not optimized 是作者明确报告的实验控制，不是执行者从没有材料猜出来的研究限制。

**可迁移实现。** Drafting 只有作者提供消融时才交代改动与保持因素；Polishing 核查结果归因是否与消融设置一致。`kept fixed throughout …`、`generated from … demonstrations`是实验控制与来源的具体搭配，需要真实支持。

**取舍与变体。** 不把消融写成每篇必须补做的实验，不复制网址信息来证明因果。原文结尾 must／insufficient 不能自动扩大到其他任务。即使保留数字，也应同时保留成功和失败条件，不择取 30/30 作普适成功。

### B11｜结尾：作者支持的限制与有边界的回收

**功能／定位。** 两种实现。第一组 [P19] PDF p.12 §VIII 最后一段全段，首词 “Another important issue”；随后 §IX 首段回到冗余策略与合作书写实验。第二组 [P04] PDF p.9 §IV Example 2 末段，首词 “Compared with Example 1”。这是两个不同片段，不是一条连续句链。

**P19：**

> Another important issue is that our study does not include a rigorous stability proof, for both fixed and variable impedance parameters. As a matter of fact, although the experimental results provide significant and useful guidelines, these cannot be easily generalized to any kind of robot and task.

**紧随的 §IX 首三句：**

> In this paper, the problem of Cartesian impedance control of a redundant robot arm executing a cooperative task with a human has been addressed. In particular, redundancy has been used to keep robot’s natural behavior as close as possible to the desired impedance behavior, by decoupling the end effector equivalent inertia. This allows easily finding a region in the impedance parameter space where stability is preserved.

**P04 的结果／潜在用途：**

> Compared with Example 1, the new stability measure reduces the minimum cost from 0.72 to 0.50. Loop shaping improves performance, and complementary stability parlays knowledge of the environment into further performance gains. The latter result is robust to realistic environmental uncertainty; an exact model is not required to reap benefits. Though not demonstrated here, this approach also provides a means of controller design when the environment may be nonpassive.

**组织与句法。** P19 明说研究未含严格证明，再界定实验指南的推广边界；Conclusion 改做问题、策略和作用回收，没有把限制段逐句再播。P04 从当前对照结果转到模型要求，再用 Though not demonstrated here 将另一用途放在未展示层。

**可迁移实现。** 科学限制必须是作者证据中的研究事实，缺输入只进入作者说明。Drafting／Polishing 在结尾保留会改变推断的边界，但每次出现应承担新作用；Discussion 综合、Conclusion 压缩回收，不在两处复制同一适用域清单。定理条件若限制新的保证，仍需要邻接保留。

**取舍与变体。** P19 significant and useful 不能替代具体范围，`cannot be easily generalized`需要本稿作者支持。P04 parlays／reap benefits 比本项目要求的朴素表达更修辞化，不列入推荐搭配；该文的明确 demonstrated 边界可学。独立 Discussion、实验内局部讨论、直接 Conclusion 均可能合理，按本文确需的解释选择。

### B14｜组合控制：职责分工接耦合优化，比较结果接作用解释

**功能／定位。** [RRL2019] 出版版 §III.A（PDF p.3／6025），式(5)及基准误差动态讨论之后的完整相邻三句；§VI.A（p.4／6026）首段前三句。前一处接控制组合为何仍需整体优化，后一处接所比较设计怎样减少从零学习的负担；不是同一连续段落。与 A08 共用原件和核验文本。

> The residual controller πθ(sm, so) can now be used to maximize the reward term g(so) in (4). Since the control sequence (5) enters (1) through the dynamics of sm and sm is in fact the control input to the dynamics of so, we cannot simply use the a-priori hand-engineered feedback controller to achieve zero error of sm and independently achieve the control objective on so. Through the coupling of states we need to perform an overall optimization of (5), whereby the hand-engineered feedback controller provides internal structures and eases the optimization related to the reward term f(sm).

> First, we compare residual RL and pure RL without a hand-engineered controller on the insertion task. Fig. 2 shows in simulation and real-world that residual RL achieves a better final performance and requires less samples than RL alone, both in simulation and on physical hardware. Unlike residual RL, the pure RL approach needs to learn the structure of the position control problem from scratch, which explains the difference in sample efficiency.

**组织与句法。** 方法段先以 `The residual controller … can now be used to …`接前文职责；第二句 `Since …, we cannot … independently …`立即说明机器人状态 sm 与物体状态 so 的耦合为什么使独立完成两目标的直观理解失效。第三句 `Through the coupling of states … overall optimization …, whereby …`把该约束接到具体优化对象，同时保留基准结构仍能简化学习的作用。不能只摘第一句说学习仅优化物体奖励，也不能把 `overall`删成两个分别最优的控制器。比较段的 `we compare … on the insertion task`先确定对象与任务，`Fig. 2 shows … better … less … than …`报告两个实际指标，`Unlike … from scratch, which explains …`再将样本区别接到已有位置控制结构的作用；解释承接所测结果，不是另报未经比较的总体优越性。

**可迁移实现与范围。** 作者确有耦合设计时，可借 `Since …`、`Through …, whereby …`或拆开的成熟用途句法，明确什么相互作用决定了哪项设计、该设计保留了什么优势。比较有支持的作用解释时，可沿用这组三句的比较对象—结果—作用关系；把变量、图号、任务、指标及原因全部换成作者事实。原文 `less samples`的可数名词搭配在新文用 `fewer samples`；`in simulation and real-world`及重复的两类平台表述也按准确、自然的当前句意整理，原引文保留。只有实测结果才用 `shows`，结构作用不能由普通相关性推成唯一因果；不迁入本文的指数稳定条件、千步数量或未经保证的安全性。读者已经知道比较设置时可省开头，条件较多时可拆句，不要求复刻原句长。

### B15｜完整的结论

三篇结论的原文，按篇幅由短到长。写结论时与 B11 一起参照。

**一段写完。** [CL-VIC] §V 全部：做成了什么和条件，两个设计各自带来的能力，由此得到的整体作用，实验平台和结果，后续工作及其原因。

> This letter has proposed a novel CL-VIC strategy for robots to achieve variable target impedance under parametric uncertainty. The proposed control scheme ensures smooth transitions between the robot-dominant and human-dominant modes, and the composite learning mechanism ensures the exact estimation of the robot dynamics under the much weaker IE condition. Thus, the proposed method does not depend on dynamic model information and achieves safety and efficacy during interaction. Experimental results have validated that the 7-DoF collaborative robot with the proposed method transitions stably and smoothly between different modes and interacts safely with environments under different stiffness values. In the future, we would extend the proposed CL-VIC to FJRs that explicitly consider underactuated phenomena, which requires some adaptations due to the underactuated feature of FJRs.

**局限接后续工作。** [VIC-GMR] §V 全部两段。第一段按最优性和稳定性两项承诺回收设计；第二段先说明所用函数的来历，再说它为什么不是最优、有什么影响，最后由这一点接出后续工作。

> In this paper, we presented a novel approach to design an optimal and stable VIC algorithm, where the optimality and stability were achieved by using the GMM/GMR-based demonstration learning algorithm and Lyapunov function-based method, respectively. In the demonstration learning, the special formulation of the GMR result was utilized to fit the human-impedance functions without using the ground-truth information. To ensure the stability, we introduced a complementary input into the learned second-order impedance system and designed it by solving a convex optimization problem with Lyapunov function-related constraints. We gave the criterion and method to design the Lyapunov function to ensure the feasibility of the optimization problem, and derived an analytical solution. Finally, the effectiveness of the proposed approach was validated by two practical experiments.
>
> In this paper, a typical quadratic Lyapunov candidate function that satisfies the feasibility criterion given in Proposition 1 was presented, and function parameters were determined by trial-and-errors in simulations. However, both the function formulation and function parameters are not optimal for the demonstration data set, which may decrease the reproduction accuracy of the proposed demonstration learning approach. Thus, determining an optimal Lyapunov candidate function satisfying the feasibility criterion by using learning or optimization approaches will be considered in our future works.

**多段。** [P06] §VI 全部四段：核心设计使什么成为可能；证据和适用的场景；超出本文结果的意义；后续工作。

> This work introduced Diffusion-Based Impedance Learning, a framework that unifies generative trajectory models in the information domain with adaptive impedance regulation in the energy domain. By reconstructing simulated Zero-Force Trajectories (sZFTs) from contact-perturbed displacements and external wrench signals, the method enables real-time impedance adaptation for contact-rich manipulation.
>
> The framework consistently outperformed fixed and heuristic strategies in experiments on a KUKA LBR iiwa. It enabled smooth traversal of obstacle-rich parkour environments where conventional impedance control failed, and achieved 30/30 success rates in cylindrical, square, and star peg-in-hole insertions without any task-specific demonstrations in the training data. The experiments in this work intentionally withhold geometric information from the controller, targeting scenarios in which such knowledge is unavailable or unreliable due to unstructured environments. Diffusion-Based Impedance Learning should therefore be understood as a general, interaction-driven alternative rather than a replacement for highly engineered solutions in fully structured assembly lines.
>
> Beyond these results, Diffusion-Based Impedance Learning establishes a general interface between learning and model-based control. It extends the role of generative models from visuomotor trajectory planning to physical interaction, demonstrating that contact-rich manipulation can be learned from relatively small datasets while maintaining real-time control performance.
>
> Looking ahead, we aim to extend this framework from single-arm to dual-arm setups. While this work focuses on impedance learning and used a fixed ZFT, Diffusion-Based Impedance Learning can naturally be embedded in hierarchical architectures that couple high-level visuomotor motion policies with low-level impedance regulation.

## 选择范例时的边界

本组任务卡保留多类正文实现，摘要以作者认可的五篇为主要参考并按需补充局部写法；不对整篇论文作统一优劣评分，也不把某卡片视为最佳答案。部分原文有宽泛自评、长信息串或术语问题，卡片已明确取舍。理论和实验内容仅为写作关系定位，未复算公式、统计或推广性能；“可回查、能指导表达”仍不等于实际 Drafting／Polishing 已提高能力。没有适配作者当前任务的卡片时，保留成熟通用规则，说明证据不足，不硬套相似词句。

**论文编号。** 写作时不必打开原文。

- P01：A DMPs-Based Framework for Robot Learning and Generalization of Humanlike Variable Impedance Skills
- P05：Composite-Learning-Based Adaptive Neural Control for Dual-Arm Robots With Relative Motion
- P04：Complementary Stability and Loop Shaping for Improved Human–Robot Interaction
- P06：Diffusion-Based Impedance Learning for Contact-Rich Manipulation Tasks
- P08：Fixed-Time Neural Control of Robot Manipulator With Global Stability and Guaranteed Transient Performance
- P09：Human-Like Adaptation of Force and Impedance in Stable and Unstable Interactions
- P11：Impedance Learning for Human-Guided Robots in Contact With Unknown Environments
- P12：Learning a Flexible Neural Energy Function With a Unique Minimum for Globally Stable and Accurate Demonstration Learning
- P16：Physical Human–Robot Interaction of a Robotic Exoskeleton By Admittance Control
- P17：Robot Learning System Based on Adaptive Neural Control and Dynamic Movement Primitives
- P18：Stability Criterion and Stability Enhancement for a Thruster-Assisted Underwater Hexapod Robot
- P19：Variable Impedance Control of Redundant Manipulators for Intuitive Human–Robot Physical Interaction
- Fuzzy2023：Fixed-Time Fuzzy Control of Uncertain Robots With Guaranteed Transient Performance
- ESO2017：Extended State Observer-Based Integral Sliding Mode Control for an Underwater Robot With Unknown Disturbances and Uncertain Nonlinearities
- RRL2019：Residual Reinforcement Learning for Robot Control
- CL-VIC：Composite Learning Variable Impedance Robot Control With Stability and Passivity Guarantees
- VIC-GMR：An Optimal Variable Impedance Control With Consideration of the Stability
