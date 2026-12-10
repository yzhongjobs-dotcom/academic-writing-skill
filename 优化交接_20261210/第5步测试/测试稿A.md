# 测试稿 A（SEDS）

检测到的轴：task = manuscript；paper_type = algorithmic；section = intro（贡献列表单条）+ method；language = zh-to-en；journal = generic（T-RO）。

已读取：nature-writing/SKILL.md、manifest.yaml；always_load 全部（reader-workflow、paper-type-taxonomy、ethics、terminology-ledger、scientific-expression、stance、workflow、output-format）；task/manuscript、paper_type/algorithmic、section/intro、section/method、language/zh-to-en、language/en、journal/generic；nature-shared/core/robotics-writing-examples.md（共用说明、作者要求 1–18、任务索引）；robotics-contribution-examples.md（K01–K09）；robotics-method-examples.md（M01–M11）；robotics-main-text.md；robotics-introduction-examples.md（索引）及其指向的 robotics-introduction-section.md §6 贡献、robotics-introduction-paragraphs.md §5 P17 I08、robotics-introduction-expression.md E24–E26。

术语表（锁定）：GMM（Gaussian mixture model）、GMR（Gaussian mixture regression）、BM [18]、heuristic approach [21], [23]、SEDS（Stable Estimator of Dynamical Systems）、θ、ξ*（target）、global asymptotic stability、MSE（mean square error）、log-likelihood、式号 (9)、(13)、(19)、(20)。

---

## A1　贡献 1（引言末编号列表第 1 条）

### 1. English

1) Explicit constraints on the GMM parameters are derived such that the global asymptotic stability of the learned dynamical system at the target can be guaranteed. Then, the numerical stability checks of the heuristic approach in [21], [23] and the numerically determined region of local stability in BM [18] are no longer required.

### 2. 中文翻译

1) 本文推导出关于 GMM 参数的显式约束，使所学动力系统在目标点的全局渐近稳定性能够得到保证。由此，[21]、[23] 中启发式方法所需的数值稳定性检验，以及 BM [18] 中需要数值确定的局部稳定区域，都不再需要。

### 3. 模仿的卡片与逐句说明

主卡：K02（Fuzzy2023 C2，即 E26 中的同一条目：设计 such that 性质可证明／保证，"Then," 接对已有工作要求的改变）。辅卡：K04（C01，与最接近工作在原理层面对照）、K09（动词与效果词的选择：proof 之后用 guaranteed）、E25（P05 C2 的 "is designed for ... such that ..." 单句结构）。K01 的做法（比较放在列表前一段）未采用，因为只写第 1 条且简报要求本条带出与 BM 和启发式方法的定位。

- 句 1：设计及其理论保证。功能是给出本文的新构造（对混合模型参数的显式约束）和它带来的保证（目标点全局渐近稳定）。仿 K02／E26 "A novel adaptive law for fuzzy weight estimation is proposed such that the boundedness of all the closed-loop signals can be proved."；动词由 proposed 换为 derived（条件是推导出来的，不是设计出来的），效果动词按 K09 用 "can be guaranteed"（有定理 1 的证明支撑）。
- 句 2：以最接近工作为改变对象的后果句。功能是按作者定位，把 [21]、[23] 和 BM [18] 依赖数值检验、只得到局部稳定的要求写成"不再需要"的对象，用它们实际做的事描述它们而不作评价。仿 K02／E26 "Then, the assumption that fuzzy weight estimates are bounded in recent fixed-time control research [23]–[25] can be relaxed."；按 K04 的原则，对两类工作分别写出其真实机制（启发式方法：数值稳定性检验；BM：数值确定局部稳定区域）。

### 4. 技能中不清楚或缺失之处

单条贡献的路由有两套重叠材料：SKILL.md 规定"引言任务直接读 robotics-introduction-examples.md、不读 robotics-writing-examples.md"，而后者的任务索引又把"贡献点"指向 robotics-contribution-examples.md，两边的 K01/K02 与 E25/E26 引用的是同一批原句，读者需自己判断以哪边为准。作者要求 8 说贡献要讲"on what evidence"，而引言索引的信息选择规定贡献条目中排除本研究的实验与结果，两者对实验型贡献是冲突的（本条证据是定理，恰好不受影响）。K09 给出单条 20–40 词，但没有一张卡同时在单条内完成"设计＋保证＋点名最接近工作"，K01 的办法是把比较移到列表前一段；只写一条时，比较应放在条内还是前段没有说明，本稿因此约 55 词。作者要求 7 要求贡献给出"概念名"，但本条是理论条件而非 SEDS 算法本身，概念名该用什么（SEDS 还是"稳定性约束"）没有指引；另外 E24／P17 I08 的范例内容恰好就是在评价 SEDS [3]，测试时有内容串入的风险，技能没有提醒。

---

## A2　第 V 节开头段（至引出优化问题 (19)）

### 1. English

While Theorem 1 gives sufficient conditions for the global asymptotic stability of the model in (9), it does not determine the parameters θ of this model. To compute θ under the conditions in (13), we propose a learning algorithm, called the Stable Estimator of Dynamical Systems (SEDS), which solves an optimization problem constrained by (13). Two objective functions, the log-likelihood and the mean square error (MSE), are considered for this problem and compared in Section VI-A. With the log-likelihood as the objective function, SEDS computes θ by solving the following optimization problem:

### 2. 中文翻译

定理 1 给出了式 (9) 中模型全局渐近稳定的充分条件，但并未确定该模型的参数 θ。为了在式 (13) 的条件下计算 θ，本文提出一种学习算法，称为动力系统稳定估计器（Stable Estimator of Dynamical Systems，SEDS），它求解一个以式 (13) 为约束的优化问题。对该问题考虑两种目标函数，即对数似然和均方误差（MSE），二者在第 VI-A 节中进行比较。以对数似然作为目标函数时，SEDS 通过求解如下优化问题来计算 θ：

### 3. 模仿的卡片与逐句说明

主卡：M07（C01 §III-B，用 "While A achieved X, it cannot Y" 由前一构造未完成之事引出下一构造，再以目的从句给出新设计）、M03（P17 §IV s2，"To account for ..., an NN-based controller is designed to ..." 的目的从句＋设计句）。辅卡：M01／M02（承接前节结果、点名被延续的前节构造，不重证）、M09 与 M11（式前引导句 "the following ... :"，以及 L03 "a cost function ... is usually defined ... and explain it later" 的先定义后详述做法）。整段对应作者要求 11 的"目的从句＋所提设计，三到四句"。

- 句 1：承接第 IV 节，指出尚未解决的部分。功能是从定理 1 的充分条件过渡到"参数 θ 仍需计算"。仿 M07 "While the selective damping in Section III-A allowed selective energy dissipation, it can not drive the robot forward along the integral curves of f."；按 M02 点名被延续的前节结果（Theorem 1、式 (9)）。
- 句 2：目的从句＋所提算法及其原理。功能是提出 SEDS，并说明其本质是以 (13) 为约束求解优化问题。仿 M03／P17 "To account for the influence of the unknown payload on the manipulator dynamics, an NN-based controller is designed to track the reference trajectory ..."，以及 M07 "In order to make the robot move along the integral curves of f without external input, we have to add some driving control to Eq. (2)."；作者动作用 "we propose"（K09／M08：新构造用 proposed，借用工具用 adopted）。
- 句 3：目标函数的两个候选及其比较位置。功能是交代优化问题的目标函数选择，并把比较放到实验节，不在 Method 中讨论。仿 M09／L03 "To develop impedance learning, a cost function to measure the interaction performance is usually defined. We denote this cost function as Γ(t) and explain it later."（先给出对象，细节后述）。
- 句 4：式前引导句。功能是指定本段采用的目标函数并引出 (19)。仿 M11 "To gradually decrease Γ(t) by updating Cd(t) and Gd(t), the gradient-following scheme is employed and the following learning law is proposed:" 和 R13 "Given a demonstration set D ..., we present the following neural energy function to capture demonstration preferences:"；按 scientific-expression 对非引言正文的要求，不用分词开头，改用介词短语 "With ... as ..."。约束 (20) 的组成按 M09 放到式后的 where／说明句，不在本段。

### 4. 技能中不清楚或缺失之处

作者要求 11 规定 Method 小节"以已有做法或方法类开头，再接目的从句和所提设计"，但本段是"理论节 → 算法节"的过渡，作者逻辑以第 IV 节结果开头；技能中只有 M02／M07 覆盖"由前节结果或前一构造的未尽之处开节"，两者与要求 11 的关系（何时以方法类开头、何时以前节结果开头）没有说明，若强行用 GMR 等回归方法无稳定约束开头，又会与引言重复，触发 main-text 的重复检查。要求 11 的 50–80 词是否包含式前引导句也不清楚（本稿前三句约 74 词，含引导句约 91 词）。卡片中没有"列出两个候选目标函数、比较放到实验节"这种前向指引句的范例，只能借 L03 的"先定义后详述"。另外 M09 说式后用 where 分句交代符号，但约束 (20) 含五条约束，属于"式后说明"还是另起一段，卡片未覆盖；SEDS 全称在引言已定义时 Method 是否重新展开，术语表规则（只在首次出现时定义）与要求 7（各位置用同一概念名）之间也未明确。

---

## 作者备注（稿外）

- 假设：引言中已定义 GMM、GMR、BM 及 [18]、[21]、[23]；"the learned dynamical system" 指式 (9) 的模型。若作者希望贡献 1 直接以 SEDS 命名，可把句 1 主语改为 SEDS 的约束，需作者确认贡献 1 与后续条目（算法、实验）的分工。
- 第 V 节开头段到 (19) 为止，(19) 之后需要说明约束 (20)：(13a)(13b) 两条稳定性条件，以及 Σ^k 正定、0 < π_k ≤ 1、先验之和为 1 三条 GMM 约束，再引出 SQP 求解。
