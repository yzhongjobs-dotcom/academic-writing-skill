# Abstract examples: sentences by function and complete abstracts

Used with `../sections/abstract.md`, which decides the content, the depth of each part and the length. Read A09 first: for each sentence of the outline, take an original sentence with the same function and replace all of its science with the author's. A01–A08 are complete abstracts with analysis; read the one or two closest in type when the progression or the language of the whole paragraph needs checking, and use them for the comparison with exemplars before delivery. Example facts, guarantees and evidence strength never transfer.

**Selection.** 以 A06（*Robot Learning System Based on Adaptive Neural Control and Dynamic Movement Primitives*）作为默认摘要语言风格锚点：借鉴明确的主语—动作—对象、普通学术搭配和连续句的对象交接，不要求当前研究也有两个组件。A07（*Composite-Learning-Based Adaptive Neural Control for Dual-Arm Robots With Relative Motion*）新增为核心模仿对象，提供反复命名科学对象、设计—作用推进、分析及验证的实际英文。A02（*Fixed-Time Fuzzy Control of Uncertain Robots With Guaranteed Transient Performance*）、A04（*Extended State Observer-Based Integral Sliding Mode Control for an Underwater Robot With Unknown Disturbances and Uncertain Nonlinearities*）和 A05（*Human-Like Adaptation of Force and Impedance in Stable and Unstable Interactions*）仍是主要参考。根据当前科学内容选择、组合，并与 A06 的主要语言习惯协调；不需要每次读完五篇或复刻一个全段。A01、A03 按需补充合适的局部英文，不作为默认整体语言模型。

When the abstract and the contribution list present the same design, read the author-approved realization at the end of A07 for the division between them and for the level at which the concept is expressed in each position.

A08（*Residual Reinforcement Learning for Robot Control*）按需补充已有方法互补、任务分工到信号组合的摘要写法；其正文 B14 说明耦合优化和比较结果如何接作用解释。不改变 A06 默认锚点或上述主要参考分工。

**Sources.** A cards use the author's current abstract selections and retained local illustrations. B cards in this file retain the earlier body evidence and source IDs; task-linked Introduction learning identifies original selections and explicitly marked adaptations separately. PDF pages count from the first file page; cards give sections, paragraph opening words, and ranges. Source links identify current PDFs or an unchanged archived PDF where a retained source has left the active corpus; an archive link does not make that paper a current main abstract reference. Existing extracted texts are optional under `../../../analysis/reading/Pxx.txt`; named additions are located by their PDF links. For A cards and body cards in this file, quotations only join layout line breaks and repair end-of-line hyphenation and ligatures. An ellipsis marks an omission; text on either side is not evidence of consecutive-sentence progression. Source grammar and evidence-strength issues remain in selection notes. Abstracts, body, captions, equations, and cross-section links are distinguished.

### A09｜Sentences by function: the actual English for each step of the outline

For each sentence of the outline (`../sections/abstract.md`), choose a sentence below with the same
function, keep its construction, and replace its science with the author's.
The quotations are verbatim from published abstracts, apart from repaired line
breaks. When none fits, take the construction from A01–A08.

**Proposing the method** (method, object, task, difficulty)
- "This article presents an adaptive control method for dual-arm robot systems to perform bimanual tasks under modeling uncertainties." (P05)
- "In this article, an adaptive fixed-time fuzzy control scheme is proposed for an uncertain robot manipulator with user-defined performance." (Fuzzy2023)
- "This paper presents a novel human-like learning controller to interact with unknown environments." (P09)
- "This article proposes a spatial learning control system for robots to achieve a desired behavior during interacting with unknown environments." (G08)

**Leading in from the problem** (the ability that exists, then its limit)
- "However, the stability guarantee may sacrifice the demonstration learning accuracy." (R13)
- "However, achieving variable target impedance with guaranteed stability is not trivial, particularly under parametric uncertainty in the robot dynamics." (G01)
- "To this end, this letter proposes a force-dependent variable impedance controller (FVIC) that provides compliance in the presence of reference uncertainty and improves the position tracking accuracy as the certainty of the reference position increases." (FVIC)

**Naming the difference**
- "Different from the traditional symmetric bimanual robot control, we study the dual-arm robot control with relative motions between robotic arms and a grasped object." (P05)
- "Different from existing iterative learning control methods in the literature, this method does not require repeating the interaction with the environment in time" (G02)
- "Compared with the trajectory iteration algorithm based on time domain, which requires maintaining a fixed motion speed for each iteration, the proposed method can remove this limitation" (G08)

**A borrowed tool and its role**
- "In this controller, a radial basis function neural network is used to compensate for the effect caused by the dynamic environments." (P17)
- "Then, adaptive online estimation for impedance parameters is employed to deal with the nonlinear and variable stiffness property of the limb model." (P03)
- "The critic NN is introduced to evaluate the long-time performance of the designed control in the current time step, and the action NN is used to compensate for the unknown dynamics." (AUV neural control)

**A design and the property it brings**
- "A novel symmetrical barrier Lyapunov function is designed based on the error conversion mechanism and the performance function such that the tracking errors will not violate the prescribed output constraints." (Fuzzy2023)
- "A neural learning law is designed to ensure finite-time convergence of the neural weight learning, such that exact matching with the reference model can be achieved after the initial iteration." (G09)
- "A switching mechanism is integrated into the control design such that the semiglobal stability of the conventional NN control systems can be extended to global stability." (Fixed-Time Neural Control)

**A design introduced by its need**
- "To ensure the stability, a minimal complementary input is designed for the learned second-order impedance system." (G10)
- "In addition, to deal with the inevitable dynamic uncertainties, a radial basis function neural network (RBFNN) is employed for the robot, with a novel composite learning law to update the NN weights." (P05)
- "To overcome the potential instability problem in the presence of delayed communication channels, wave variables and their corrections are effectively embedded into the control system" (Teleoperation control)

**One design feeding the next** (the object handed over is named again)
- "Besides, a neural-network-based controller is designed for the robot to track the trajectories generated from the motion model." (P17)
- "First, an admittance model is creatively applied to generate reference trajectory online for each manipulator according to the desired path of the rigid object, which is the reference input of the controller." (Admittance-based cooperative control)
- "With the learned neural energy function, a globally asymptotically stable ADS with predefined position constraint is further formulated." (R13)
- "These two components are then integrated into the admittance model to construct a highlevel interaction strategy that generates compliant reference trajectories for smooth and stable collaboration." (Neural adaptive admittance control)

**The key idea of the core design**
- "The composite learning is mainly based on an integration of the historic data of NN regression such that information of the estimate error can be utilized to improve the convergence." (P05)
- "In this FVIC, the stiffness and damping of the robot are defined as functions of force and force rate, respectively, to ensure compliance and stability." (FVIC)
- "the controller compensates for the disturbance in the environment in interaction tasks by adapting feedforward force and impedance" (P09)
- "the information of parameter estimation error was properly integrated into the proposed identification algorithm, such that enhanced estimation performance was achieved" (finite-time parameter estimation)
- "Any geometric knowledge of contact surfaces is not required by projecting the force into the redundant space of the visual task rather than the surface’s normal space." (Hybrid vision-force control)

**The ability gained**
- "In contrast with conventional learning controllers, the new controller can deal with unstable situations that are typical of tool use and gradually acquire a desired stability margin." (P09)
- "By using the formulation of the GMR result, the regression task can be completed without using the ground-truth information of the human impedance parameters." (G10)
- "In contacting with the environment, the force is estimated by a force observer, so sensing devices are not required." (G08)

**The guarantee** (the name of the property is enough)
- "Furthermore, the uniform convergence of the system is proved by Lyapunov’s method." (Neural learning framework)
- "Through Lyapunov’s theory, the system is proved to be stable, and all the states are bounded." (G08)
- "An analysis of the interaction dynamics using Lyapunov theory yields the conditions for convergence of the closed-loop interaction mediated by this controller." (G03)
- "The proposed method can achieve variable active stiffness and damping with guaranteed exponential stability and passivity of the closed-loop system, which ensures safe interaction." (G01)

**The evidence**
- "Comparative simulations and experiments are conducted on a robot platform to verify the effectiveness of the proposed method." (G08)
- "Numerical simulation results demonstrate the validity of the proposed control and learning algorithm." (P05)
- "The implementation of this controller for typical interaction tasks including drilling, cutting, and haptic exploration shows that this controller can outperform conventional controllers in contact tooling." (G03)
- "The numerical simulation and experimental tests demonstrate that the proposed ETANIC scheme can achieve better efficiency for controlling the robotic systems to perform the interaction tasks with the environment in comparison to the adaptive neural IC (ANIC)." (G05)

**Use.** Prefer the plain verbs of these sentences ("used", "employed",
"designed", "developed", "integrated"). Repeating the name of an object links
two sentences more clearly than a connective. Self-praise found in some sources
("novel", "effectively", "properly") adds nothing that the stated property does
not already say, and a guarantee names the property obtained, not only the tool.

## Complete abstracts with analysis

### A01｜双交互目标：先界定新设置，再分条件说明方法

**功能／定位。** [P11] PDF p.1，Abstract 全段，首词 “Previous works”。上文题名限定 human-guided robots 与 unknown environments；摘要最后接 Index Terms，未混入引言。适用于已有两类控制目标在同一任务中发生耦合的摘要。

> Previous works have developed impedance control to increase safety and improve performance in contact tasks, where the robot is in physical interaction with either an environment or a human user. This article investigates impedance learning for a robot guided by a human user while interacting with an unknown environment. We develop automatic adaptation of robot impedance parameters to reduce the effort required to guide the robot through the environment, while guaranteeing interaction stability. For nonrepetitive tasks, this novel adaptive controller can attenuate disturbances by learning appropriate robot impedance. Implemented as an iterative learning controller, it can compensate for position dependent disturbances in repeated movements. Experiments demonstrate that the robot controller can, in both repetitive and nonrepetitive tasks: first, identify and compensate for the interaction, second, ensure both contact stability (with reduced tracking error) and maneuverability (with less driving effort of the human user) in contact with real environments, and third, is superior to previous velocity-based impedance adaptation control methods.

**组织与句法。** 首句以 previous works 为主语，`either … or …`限定已有设置；次句将人引导与未知环境接触放入同一句，不先贴“研究不足”标签。第三句以作者为主语、adaptation 为设计对象，`to reduce … while guaranteeing …`表示同时处理两个目标。第四句用任务条件作入口，第五句以实施方式承接同一 controller；最后一句把两项抽象目标分别绑定 tracking error 和 driving effort。

**可迁移实现。** 用旧设置与新设置的区别承接贡献；再按作者确有的条件区分方法，而不是逐模块清点。Drafting 需要明确“谁与谁交互、什么条件改变、哪个指标对应哪个目标”；Polishing 检查是否把交互对象、新条件或指标关系写散。`reduce the effort required to …`、`compensate for … disturbances`有具体受事，可按真实对象使用。

**取舍与变体。** `novel`、`superior`不作为必学词；末句并列项目的语法不完全平行（can identify／ensure／is superior），不迁移。保证需有作者证明条件，不能因摘要如此写就无条件使用 guaranteeing。也可将任务分支压成一个条件复句；无需仿照末句的三项长列举。

### A02｜固定时间模糊控制：关键设计直接接其保证

**功能／定位。** [Fuzzy2023] *Fixed-Time Fuzzy Control of Uncertain Robots With Guaranteed Transient Performance*，PDF p.1／印刷页1041，Abstract 全段，首词 “In this article”；下接 Index Terms。TFS 31(3)，2023，DOI `10.1109/TFUZZ.2022.3194373`。完整摘要按空白分词约102词，供信息量比较，不是篇幅或句数规格。

> In this article, an adaptive fixed-time fuzzy control scheme is proposed for an uncertain robot manipulator with user-defined performance. A novel symmetrical barrier Lyapunov function is designed based on the error conversion mechanism and the performance function such that the tracking errors will not violate the prescribed output constraints. A novel adaptive law is constructed and incorporated into the fixed-time controller design such that all the closed-loop signals can be bounded and achieve practical fixed-time convergence regardless of the initial conditions. Finally, the feasibility and superiority of the proposed scheme are demonstrated based on simulation and experimental studies using a Baxter robot.

**Logic skeleton.** Method class, object and performance requirement in one sentence → construct 1 with its basis and the property it secures → construct 2 with the guarantee it gives → simulation and experiment. No background or gap sentence; each guarantee is named by type, with conditions left to the theorem (../sections/abstract.md).

**组织与句法。** 首句把控制方案、对象和性能要求放在一起，没有长背景铺垫。接着以 `A … barrier Lyapunov function` 和 `A … adaptive law` 为具体主语，`is designed based on … such that …`、`is constructed and incorporated into … such that …`分别连接设计依据、设计动作与作用。最后从方法转到模拟和实机验证，不展开实验设置清单。两项设计各自承担不同保证，不是同一句性能宣传反复出现。

**可迁移实现。** 当作者确有误差约束、控制律或自适应律贡献时，可直接借鉴“设计对象＋构造动作＋必要依据／用途”的句法，把优势落实为对应误差或信号的性质。`based on …`交代依据，`incorporated into …`说明加入哪个设计，`such that …`连接受支持的结果；不要求同时使用这三个短语。设计较多时仅保留使优势可辨的关系，不按正文小节逐个展开。

**取舍与变体。** 保留 `practical fixed-time convergence` 与 `prescribed output constraints` 的技术区别，不把实用收敛改成精确零误差。正文定理1（PDF p.4）要求初始误差在性能边界内，并分别给跟踪误差收敛和闭环信号有界；源文摘要将二者压在一个 `such that` 中，本稿须使各保证的对象和必要条件清楚。原文 `novel`、`superiority` 不提供本稿比较证据；结尾按实际结果表达，不照搬自评。主动设计句或自然被动句均可；不能为模仿本段的短篇幅删除必要条件。

### A03｜判据贡献：把判别操作写到具体可计算量

**功能／定位。** [P18] PDF p.1，Abstract 全段，首词 “The stability criterion”。正文 §IV–V 分别展开竖直及 6-D 判据；摘要不是某一具体定理的完整条件集。

> The stability criterion is critical for the design of legged robots’ motion planning and control algorithms. If these algorithms cannot theoretically ensure legged robots’ stability, we need many trials to identify suitable parameters for stable locomotion. However, most existing stability criteria are tailored to robots driven solely by legs and cannot be applied to thruster-assisted legged robots. Here, we propose a stability criterion for a thruster-assisted underwater hexapod robot by finding maximum and minimum allowable thruster forces and comparing them with the current thrusts to check its stability. On this basis, we propose a method to increase the robot’s stability margin by adjusting the value of thrusts. This process is called stability enhancement. The criterion uses the optimization method to transform multiple variables such as attitude, velocity, acceleration of the robot body, and the angle and angular velocity of leg joints into one kind of variable (thrust) to judge the stability directly. In addition, the stability enhancement method is straightforward to implement because it only needs to adjust the thrusts. These provide insights into how multiclass forces such as inertia force, fluid force, thrust, gravity, and buoyancy affect the robot’s stability.

**组织与句法。** 第一至三句依次给判据用途、缺少理论判别的代价、驱动形式变化。贡献句的 `by finding … and comparing …`把“判据”落实为边界计算和当前量比较。`On this basis`从判别引出调节；单独的短定义句让 stability enhancement 有固定指称。后句以 criterion 为主语解释多变量归约，而非只用 effective 描述性能。

**可迁移实现。** 判据摘要可以围绕“判断对象、许可范围、判别动作、由此可做的调节”组织，适用于真正具有该计算关系的作者结果。Polishing 检查 allowed／current 等修饰是否区分边界与实际值，不能把它们合成笼统 thrust。短命名句无需为凑句长扩写。

**取舍与变体。** 原文宽泛 `critical`、`most existing … cannot`及末句 insights 不提供独立证据。第七句变量清单较长，另一稿可只保留决定可理解性的量。该摘要未给实验结果：这是实际变体，不能推出“所有判据摘要可省验证”。也不能从摘要中缺少定理条件推断保证无条件；B09 的正文条件更具体。

### A04｜观测器与滑模控制：区分估计、控制与验证的对象

**功能／定位。** [ESO2017] *Extended State Observer-Based Integral Sliding Mode Control for an Underwater Robot With Unknown Disturbances and Uncertain Nonlinearities*，PDF p.1／印刷页6785，Abstract 全段，首词 “This paper develops”；下接 Index Terms。TIE 64(8)，2017，DOI `10.1109/TIE.2017.2694410`。完整摘要约148词。

> This paper develops a novel integral sliding mode controller (ISMC) for a general type of underwater robots based on multiple-input and multiple-output extended-state-observer (MIMO-ESO). The difficulties associated with the unmeasured velocities, unknown disturbances, and uncertain hydrodynamics of the robot have been successfully solved in the control design. An adaptive MIMO-ESO is designed not only to estimate the unmeasurable linear and angular velocities, but also to estimate the unknown external disturbances. An ISMC is then designed using Lyapunov synthesis, and an adaptive gain update algorithm is introduced to estimate the upper bound of the uncertainties. Rigorous theoretical analysis is performed to show that the proposed control method is able to achieve asymptotical tracking performance for the underwater robot. Experimental studies are also carried out to validate the effectiveness of the proposed control, and to show that the proposed approach performs better than a conventional potential difference (PD) control approach.

**组织与句法。** 首句命名控制器、机器人对象及其依赖的观测器，第二句概括被处理的问题。第三句将观测器作主语，用 `is designed … to estimate …`列出两类估计对象；第四句换到控制器及自适应增益算法，`using …`说明设计方法，`to estimate the upper bound of …`明确算法用途。最后分别由理论分析和实验研究承载结论，使设计、保证和实际比较可区分。对象转换有功能依据，不靠频繁代词维持表面连贯。

**可迁移实现。** 对作者自己的多组件方法，借鉴具体主语和设计／用途搭配，说明哪个对象提供估计、哪个对象控制、哪个量的边界被调整。只保留与关键优势有关的分工，摘要不需解释观测器或控制器的全部内部步骤。理论结果与实验比较分别匹配作者支持的保证、对照及指标；可以压缩来源第二句宽泛的“问题已解决”，把所处理问题直接接到方法优势。

**取舍与变体。** 引文保留原貌，但其 `potential difference (PD)` 不能作为术语范例：正文 §V.B（PDF p.8／6792）的对照采用位置误差及其导数、Kp／Kd 增益，对应通常的 proportional–derivative（PD）控制，而非电势差。本稿先核实实际控制器再命名。理论跟踪通常用 `asymptotic tracking` 表达，并保留当前作者的证明条件；`unmeasured` 与 `unmeasurable` 也应按传感和材料区分。`novel`、`successfully solved`、`rigorous` 和无指标的 `performs better` 不代替本稿证据。自然并列或分句均可，但不照搬整句的多项长串。

### A05｜力与阻抗学习：用机制和比较突出方法优势

**功能／定位。** [P09] *Human-Like Adaptation of Force and Impedance in Stable and Unstable Interactions*，PDF p.1／印刷页918，Abstract 全段，首词 “This paper presents”；下接 Index Terms。TRO 27(5)，2011，DOI `10.1109/TRO.2011.2158251`。完整摘要约111词。

> This paper presents a novel human-like learning controller to interact with unknown environments. Strictly derived from the minimization of instability, motion error, and effort, the controller compensates for the disturbance in the environment in interaction tasks by adapting feedforward force and impedance. In contrast with conventional learning controllers, the new controller can deal with unstable situations that are typical of tool use and gradually acquire a desired stability margin. Simulations show that this controller is a good model of human motor adaptation. Robotic implementations further demonstrate its capabilities to optimally adapt interaction with dynamic environments and humans in joint torque controlled robots and variable impedance actuators, without requiring interaction force sensing.

**组织与句法。** 首句直接给控制器和交互任务。第二句的主体仍是 controller，`compensates for … by adapting …`把控制动作及其实现方式接起来；开头交代设计依据，没有展开学习更新步骤。第三句以已有控制器为比较对象，在同一句给新的可处理设置及稳定裕度。最后 `Simulations show …` 与 `Robotic implementations … demonstrate …`区分人类适应模型的检验和机器人实现，`without requiring …`限制实现对传感的依赖。方法优势由可处理情况、稳定裕度和传感需求承载，而非只称性能更好。

**可迁移实现。** 直接参照控制器作主语、具体动词接作用对象和方式的英文；本文关键设计可用其机制解释优势，再接与已有方法的真实比较。`compensates for … by adapting …`、`can deal with …`、`without requiring …`只有在相应动作、能力和前提确实属于作者工作时才能适配。模拟和实机的结论按各自对象紧凑交代，不要求所有作者都安排这两类证据。

**取舍与变体。** 该摘要的信息选择紧凑，但第二句的分词开头不是固定样式；本稿可以把设计依据放在清楚的有限动词句中，保留其作用关系。末句同时列环境、平台和传感条件，本稿只保留与贡献相关且会影响理解的部分。`strictly`、`a good model`、`optimally` 需要本稿自己的定义和支持，不作为成熟语言的必用词。比较范围和稳定裕度不可无条件迁移，必要条件不能为压缩篇幅而丢失。

### A06｜默认摘要语言锚点：明确对象、普通句法与句间交接

**功能／定位。** [P17] *Robot Learning System Based on Adaptive Neural Control and Dynamic Movement Primitives*，PDF p.1／印刷页777，Abstract 全段，首词 “This paper proposes”；下接 Index Terms。TNNLS 30(3)，2019，DOI `10.1109/TNNLS.2018.2852711`。完整摘要约154词。它是作者指定的默认语言风格起点，不要求其他研究具有同样组件或全文结构。

> This paper proposes an enhanced robot skill learning system considering both motion generation and trajectory tracking. During robot learning demonstrations, dynamic movement primitives (DMPs) are used to model robotic motion. Each DMP consists of a set of dynamic systems that enhances the stability of the generated motion toward the goal. A Gaussian mixture model and Gaussian mixture regression are integrated to improve the learning performance of the DMP, such that more features of the skill can be extracted from multiple demonstrations. The motion generated from the learned model can be scaled in space and time. Besides, a neural-network-based controller is designed for the robot to track the trajectories generated from the motion model. In this controller, a radial basis function neural network is used to compensate for the effect caused by the dynamic environments. The experiments have been performed using a Baxter robot and the results have confirmed the validity of the proposed methods.

**贡献与内容选择。** §I（PDF p.2／778）、§III.A–B（pp.3–5／779–781）和 §VI（p.10／786）支持两条设计及其系统整合：用 GMM 编码多示教数据、GMR 估计同一个 DMP 的非线性函数，使本文所比较的原始单示教方法无法整合的特征进入一个运动模型；为生成轨迹配备 RBFNN 自适应跟踪控制，补偿不确定动力学（正文以未知负载为例），使学习运动能够实际执行。DMP、GMM／GMR 和 RBFNN 是已有工具；多示教学习增强及生成—跟踪整合才是这里的贡献，时空缩放是所用表示的能力，不另算新算法。

**Logic skeleton.** The system and its two duties → the borrowed representation and why it is chosen → the improvement and what it enables → the capability of the learned model → the controller and the role of its learning part → experiments. The order is the order of the Method sections; borrowed tools get their role only, and no proof sentence appears because the stability analysis is reused from [24] (../sections/abstract.md; Theory in ../sections/method.md).

**组织与句法。** 首句的 `considering both motion generation and trajectory tracking`提出系统的两项职责。接着 `DMPs are used to model …`先建立表示对象，`Each DMP`说明趋向目标的稳定运动基础；这为使用 DMP 提供理由，并为 `are integrated to improve the learning performance of the DMP, such that …`交代改进对象。该句把 GMM／GMR 的组合设计接到多示教特征利用，保留足以解释优势的信息，不展开密度估计与回归步骤。`The motion generated from the learned model can be scaled …`承接学习输出的能力，随后 `is designed … to track the trajectories generated from the motion model`把同一输出交给控制器；`Besides`的科学联系在这次交接。`In this controller`再把 RBFNN 的 `is used to compensate for …`定位到刚命名的控制器，说明它为何能处理实际执行中的动力学影响。明确的对象重复和普通用途句法维持连续论述；`During`定位示教阶段，不用模糊代词替代不同方法对象。

**支持与范围。** §V（PDF pp.7–10／783–786）的两组 Baxter 实验分别检验负载下的神经控制与 DMP 模型的泛化、多示教学习，所以末句收束两条设计，保留平台而省去关节、负载数值和倾倒／画图流程。正文 §IV.C 有有界输入下闭环信号半全局一致有界、误差趋于不变集的分析，摘要未单列证明句；生成运动的稳定性质、实际跟踪分析和实机观察各有对象，不能由 `dynamic environments`推成任意扰动完全消除，也不能把实验当作无条件零误差保证。

**可迁移实现。** 从这些具体英文和对象交接开始，把用途、输入输出及可实现的能力完整替换成作者事实；单方法摘要同样可借鉴其普通主语—谓语和搭配，不必引入第二个问题或组件。若本文确有运动生成与跟踪，才借鉴系统功能分工。Polishing 核查生成性质、控制保证及执行观察是否混为一谈；不能将 motion can be scaled 写成任意实际任务均成功。选定合适句式后检查有意义的词组及前后关系，不按源文逐句填空。

**取舍与变体。** 学其主要语言习惯，不把每个源词都视为最优：`enhanced`、`more features` 和 `confirmed the validity` 未在摘要中给出具体比较或发现，本文有关键设计优势或结果时应直接表达它。源文每个组件的细节也不是配额；可从 A02 借鉴设计接保证、A04 借鉴估计与控制分工、A05 借鉴机制与比较的压缩。DMP、GMM／GMR、RBFNN、Baxter 和生成能力均属于来源事实，不自动迁入本稿。被动与主动、条件位置及必要句长均可按作者科学含义调整。

### A07｜核心模仿对象：明确命名对象，设计—作用—分析—验证推进

**功能／定位。** [P05] *Composite-Learning-Based Adaptive Neural Control for Dual-Arm Robots With Relative Motion*，PDF p.1／印刷页1010，Abstract 全段，首词 “This article presents”；下接 Index Terms。TNNLS 33(3)，2022，DOI `10.1109/TNNLS.2020.3037795`。作者认可其整段组织和具体英文；与 A06 默认语言锚点协同，不替换其他已认可主要参考。

> This article presents an adaptive control method for dual-arm robot systems to perform bimanual tasks under modeling uncertainties. Different from the traditional symmetric bimanual robot control, we study the dual-arm robot control with relative motions between robotic arms and a grasped object. The robot system is first divided into two subsystems: a settled manipulator system and a tool-used manipulator system. Then, a command filtered control technique is developed for trajectory tracking and contact force control. In addition, to deal with the inevitable dynamic uncertainties, a radial basis function neural network (RBFNN) is employed for the robot, with a novel composite learning law to update the NN weights. The composite learning is mainly based on an integration of the historic data of NN regression such that information of the estimate error can be utilized to improve the convergence. Moreover, a partial persistent excitation condition is employed to ensure estimation convergence. The stability analysis is performed by using the Lyapunov theorem. Numerical simulation results demonstrate the validity of the proposed control and learning algorithm.

**贡献与内容选择。** §I（PDF p.2／1011）明列三项：未知动力学下执行非对称相对运动任务的双臂神经控制框架；把权值估计误差信息引入更新律的复合学习，以改善估计性能；在该估计框架中引入 PPE，放宽传统 PE 要求。命令滤波、RBFNN、PPE 概念和局部激活性质都有既有来源，不因各占一句就成为本文发明的基础工具。§II.A 同页的一臂抓持物体、另一臂沿物体表面用工具运动，解释了相对运动区别及轨迹／接触力控制为何必要。

**Logic skeleton.** Method class, task and difficulty → the setting that differs from the usual one → the decomposition → the borrowed controller and its use → the new learner → one mechanism sentence on why it works → the condition borrowed for convergence → the stability tool → simulation, stated as validity because only simulation exists. It follows the order of the Method and gives the mechanism for the core construct only (../sections/abstract.md).

**组织与句法。** 首句用 `to perform … under modeling uncertainties`连接方法、对象、任务与难点；紧接的 `relative motions between … and …`把泛称双臂任务限定到真实区别。该区别决定 `The robot system is first divided into …`中的两种职责，继而由 `is developed for trajectory tracking and contact force control`交代实现目标，不展开坐标系、约束方程或滤波步骤。`to deal with … dynamic uncertainties`回接首句难点，RBFNN 的 `with … to update the NN weights`引出作者的学习律。下一句重复命名 `The composite learning`，用 `is mainly based on an integration of the historic data … such that information of the estimate error can be utilized …`把历史回归数据、估计误差信息和收敛作用连起来，兑现学习优势；§III.B（pp.6–7／1015–1016）的辅助误差构造及更新律(48)支持这条关系，摘要省去积分辅助量、遗忘因子和投影细节。随后 PPE 接到 `estimation convergence`，同时呈现条件放宽的贡献和估计结论的限定。最后 `The stability analysis is performed by using …`与 `Numerical simulation results demonstrate …`分别提供理论与数值支持；具体名词的重复维持对象身份，连接词不能替代这些技术关系。

**支持与范围。** Theorem 1（PDF p.6／1015）在 PPE 及相应控制条件下保证跟踪误差、受激励权值的估计误差趋于原点小邻域，接触力误差有界；`ensure estimation convergence`不能解读成全部权值无条件精确辨识。Lyapunov 工具名称也不能替代必要条件。§IV（pp.7–10／1016–1019）以 PID、普通神经学习控制和本文方法的数值比较支持控制与学习效果，所以末句明确这两个贡献对象，省去机器人参数、曲线编号和权值变化细节；它没有实机证据。

**可迁移实现。** 可直接借鉴方法／对象开篇、`is divided into …`、`is developed for …`、`is employed … to …`、`is based on … such that …` 及分析／验证的普通句法，把科学内容全部替换为作者自己的。写下一句前确定当前动作属于哪个系统、方法、学习过程或分析，必要时重复其名称；不能只用 learned 等状态修饰代替对象类别。摘要验证默认优选本段的 `Numerical simulation results demonstrate …` 和 A04 的 `Experimental studies are also carried out to …`，分别适配实际观察结论与研究目的；前者的结果不能由后者的目的推出。按证据命名结果对象和支持的性质，不统一套成 validity 结尾。

**取舍与变体。** 模仿其信息推进和普通英文，不把双臂分解、NN、历史数据、激励条件或 Lyapunov 分析迁入其他研究。原文的分系统冒号、长目的从句及多项并列不是必学形式；按通用核心拆解过载信息，保留条件的作用域。多个设计无需照抄本段的逐项篇幅，本文贡献及摘要目的决定取舍。`novel`、`inevitable`、`improve the convergence` 和 `validity` 需对应本稿自己的对象及支持；估计收敛、运动跟踪和闭环稳定不能互换。理论分析与数值模拟不自动成为实机实验，主动／被动及更具体的验证陈述均可保留。

**Author-approved realization (TCYB revision, abstract, 2026-11-23).** The
sentences on the core design imitate A07's "is employed ... with ... to
update" and "The composite learning is mainly based on ... such that":

> First, an ILC-informed Fast Adaptive Sparse Gaussian Process (fast-AGP) is developed as a data-driven model to predict the impedance parameters for each ILC update. This model serves as a recency-weighted time–iteration memory of the learned impedance and is iteratively updated during learning.

| Position | Function |
|---|---|
| s1 | Names the construct and gives its role for all readers: what it is (a data-driven model) and what it does for the base method (predicts the parameters for each ILC update) |
| s2 | "This model serves as" a descriptive phrase whose modifiers carry the properties of the memory; "and is iteratively updated during learning" says how it works |

The abstract tells all readers what the method is, how it works and what it
achieves; it compares only with "existing" methods and cites nothing. The
contribution list tells peers what is new relative to which work (K04 in
contributions.md). The same construct therefore appears at a
different level in each position, under one concept name:

| Position | Level | Realization in the same paper |
|---|---|---|
| Abstract | Role and a descriptive phrase with modifiers | "serves as a recency-weighted time–iteration memory of the learned impedance" |
| Contribution | Concept name and principle-level contrast with the closest work | "In contrast to the SOGP in [5], [6], which retains data by their novelty in the kernel space, an ILC-informed fast-AGP is developed to predict the impedance parameters for the ILC in [18] from a time–iteration memory." |
| Method opening | Insight and construction | "To avoid this accumulation, an ILC-informed fast-AGP is developed based on [26], which embeds the ILC recursion into the GP prediction through a time–iteration memory." (M05 in method.md) |
| Conclusion | Capability | "fast-AGP serves as a time–iteration memory of the learned impedance and provides real-time impedance prediction" |

### A08｜互补方法：从已有能力与难点到任务分工和信号组合

**功能／定位。** [RRL2019] *Residual Reinforcement Learning for Robot Control*，ICRA 2019，pp.6023–6029，DOI `10.1109/ICRA.2019.8794127`。采用本地出版版 PDF p.1／6023 的完整 Abstract，下接 §I；与作者 arXiv:1812.03201v2 的摘要经版面断词、连字及换行规范化后相同。正文页码以下均指出版版；核验文本为 `../../../analysis/reading/RRL2019.txt`，版本依据见 `../../../analysis/RRL2019-example-addition-2026-10-04/source-basis.md`。按需补充，不替换 A06 的默认语言锚点。

> Conventional feedback control methods can solve various types of robot control problems very efficiently by capturing the structure with explicit models, such as rigid body equations of motion. However, many control problems in modern manufacturing deal with contacts and friction, which are difficult to capture with first-order physical modeling. Hence, applying control design methodologies to these kinds of problems often results in brittle and inaccurate controllers, which have to be manually tuned for deployment. Reinforcement learning (RL) methods have been demonstrated to be capable of learning continuous robot controllers from interactions with the environment, even for problems that include friction and contacts. In this paper, we study how we can solve difficult control problems in the real world by decomposing them into a part that is solved efficiently by conventional feedback control methods, and the residual which is solved with RL. The final control policy is a superposition of both control signals. We demonstrate our approach by training an agent to successfully perform a real-world block assembly task involving contacts and unstable objects.

**贡献与内容选择。** §I（p.1／6023）、§III.A–B（p.3／6025）及 §VIII（p.6／6028）把主要贡献落实为固定反馈控制与可学习残差相加的控制方法：已有控制结构处理机器人几何目标，交互学习修正接触、摩擦及物体动力学。机器人与物体耦合，式(5)的组合输入仍须针对完整任务回报优化，不能把两项职责当作互不影响的优化问题。TD3、阻抗控制、神经网络和经验回放是已有工具；样本效率、错位适应及仿真到实机是该方法的支持，不另拆成多项基础算法发明。§VII（p.6／6028）明确有同期独立的 residual policy learning 工作，本文重心在真实接触任务训练，不能据标题宣称首创一切残差学习。

**整段与连续句。** S1 的 `by capturing the structure with explicit models`先给常规控制的能力与依据；S2 `However … contacts and friction, which are difficult to capture …`保持同一控制问题，指出何种任务成分超出简单建模。S3 的 `Hence`只把这个难点接到 `these kinds of problems`下的控制器性能和部署调节，并非所有反馈控制均不可靠。S4 用 `have been demonstrated to be capable of learning … from interactions …, even for …`引入已有 RL 的互补能力，仍回接接触／摩擦。因而 S5 `by decomposing them into …`提出本文的职责安排时，两部分已有选择理由；不是先列工具再自称融合创新。S6 的 `The final control policy is a superposition of both control signals`把概念分工落实为相加输入，`both`有明确的两个先行对象，不能替换成前一模块输出交给后一模块的串联关系。S7 `We demonstrate our approach by training an agent to …`接真实任务证据，`involving contacts and unstable objects`回到前述难点；`unstable`修饰物体，不是闭环控制器。

**支持与取舍。** 摘要为解释互补设计保留常规控制能力、接触难点、已有 RL 能力及组合关系，未展开 TD3、回放、奖励公式或调参步骤；也未列全部实验。§VI（pp.4–6／6026–6028）以样本／最终表现、错位插入、控制噪声及固定侧块迁移支持作用。出版摘要只说明成功任务，不报告具体对照数字；本文有关键比较时可以用准确结果替换这一概括。§III.A 的指数稳定论述限于忽略学习残差且子空间可稳定化的基准误差系统，不是完整学习闭环定理；实机噪声只测偏置，千步迁移只适用于固定侧块。不能从 `demonstrate`推出无条件稳定、安全或普适成功。

**可迁移实现与变体。** 当作者确有已有方法互补关系，可从整段的“能力依据—任务难点—另一能力—职责安排—具体组合—验证”及这些连续句法出发，替换作者自己的对象、动作、作用和证据。`by`须分别承担真实机制、设计方式或验证方式，`which`须指向正确对象；配合 B14 核查分工是否仍受耦合约束。若读者已知背景，可直接提出方法，保留必要作用和组合关系；不把前三句设为配额。`very efficiently`、`brittle and inaccurate`和`have been demonstrated`各需作者材料支撑；不为模仿制造既有工作的缺陷或引用。成熟表达适用时直接沿用，原文背景铺垫及泛称成功并非必须照搬的长度或结尾。
