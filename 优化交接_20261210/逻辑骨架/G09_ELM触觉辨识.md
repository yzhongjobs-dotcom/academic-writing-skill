# G09 逻辑骨架：Haptic Identification by ELM-Controlled Uncertain Manipulator

## 0. 基本信息
- 期刊：IEEE Transactions on Systems, Man, and Cybernetics: Systems, vol. 47, no. 8, 2017。
- 贡献类型：新控制器（ELM 补偿的参考模型匹配控制）；新学习器（ELM 输出权值的有限时间学习律）；辨识器（逐次试验调整参考点与前馈力，用加权最小二乘辨识刚度与边界，主体沿用 [11]、[54]）。
- PDF：D:\桌面\论文\Haptic_Identification_by_ELM-Controlled_Uncertain_Manipulator.pdf
- 说明：该 PDF 第 3–7 页带有读者手写的中文批注，提取文本时已排除，不作为论文内容。

## 1. 摘要逻辑
推进顺序：方法与任务 → 构件作用（ELM 补偿非线性）→ 控制目标与辨识机制（跟随参考模型，逐次调整参考点和前馈力）→ 学习律及其对辨识的意义（有限时间 → 第一次试验后精确匹配）→ 仿真。没有背景句，没有与已有方法的比较，没有数值。

| 句 | 功能 | 写到哪一层 | 引文 |
|---|---|---|---|
| 1 | 方法 + 对象 + 任务 | 系统层 | "This paper presents an extreme learning machine (ELM)-based control scheme for uncertain robot manipulators to perform haptic identification."（p.1） |
| 2 | 构件作用 | 作用层 | "ELM is used to compensate for the unknown nonlinearity in the manipulator dynamics."（p.1） |
| 3 | 控制目标 + 辨识机制 | 机制层（说明调整什么、何时调整），无公式 | "in which the reference point as well as the feedforward force is adjusted after each trial for haptic identification of geometry and stiffness"（p.1） |
| 4 | 学习律 + 保证 + 对任务的意义 | 保证层 | "A neural learning law is designed to ensure finite-time convergence of the neural weight learning"（p.1）；"exact matching with the reference model can be achieved after the initial iteration"（p.1） |
| 5 | 验证 | 只说仿真 | "The usefulness of the proposed method is tested and demonstrated by extensive simulation studies."（p.1） |

要点：第 4 句把“有限时间”与“第一次试验后精确匹配”用 such that 连接，摘要里已经交代了为什么需要有限时间（为后续逐次辨识服务）。

## 2. 贡献逻辑
没有编号贡献列表。贡献写在引言最后一段，一句总述加三个“为什么”：
- 总述："In this paper, we develop an ELM enabled adaptive learning control with finite-time convergence for uncertain manipulator"（p.2）。
- 相对谁（一）：自己之前的自适应方法，换成 ELM。"Instead of the adaptive approach [54] we used before, in this paper, the ELM is employed to approximate the unknown manipulator's dynamic model."（p.3）。比较只说替换了什么，没有说明 [54] 的具体不足。
- 相对谁（二）：人类式学习控制器 [11]。指出它的前提是模型已知："with an assumption that the robot manipulator model was invariant and known. However, usually the dynamic model of a robot is unknown"（p.2）。这是假设层的比较：本文在 [11] 的辨识框架上去掉“模型已知”的假设。
- 为什么用 ELM 而不用一般 NN：引言逐级收窄，自适应控制 → 不可参数化时用 NN → NN 计算复杂 → ELM。"When the system model is unknown or the uncertainties could not be parameterized, neural network (NN) can be employed for approximation."（p.2）；"Although the NN control has extensive applications in many fields, it is limited by its inherent computational complexity."（p.2）；"In comparison with the traditional NN, the ELM has a number of advantages such as celerity of training speed"（p.2）。ELM 的优势引自 ELM 文献，比到性质层。
- 为什么要有限时间：由任务时序推出，是原理层的必要性论证。"Because the matching of the robot system to the reference model should be guaranteed before we update the model's reference point and feedforward force"（p.3）；"we design learning law for the ELM to approximate the dynamic model in finite time."（p.3）。
- 为什么第一次试验用周期参考轨迹：持续激励条件。"to satisfy the persistent excitation (PE) condition, a periodic reference trajectory in the first trial is employed."（p.3）。
- 证据：有限时间收敛在正文中推导证明；辨识效果用两个仿真场景（弹簧、三个圆形物体）展示估计值收敛到真值；没有与 [11]、[54] 或其他控制器的对比，也没有计算量数据。"There will be two scenarios with case: 1) interacting with a spring and 2) interacting with three circular objects"（p.7）。
- 与引言动机的关系：引言说不需要专用传感硬件，指的是不用触觉传感器："we will develop a method without requiring any dedicated sensing hardware."（p.1）；控制律仍使用外力测量值，并假设噪声有界且界已知："is the measurement of external force"（p.4）；"is bounded and the bound of the amplitude is known"（p.4）。
- 与摘要分工：摘要给“做什么 + 保证”；引言末段给“相对谁 + 为什么这样设计”（ELM 替换、有限时间的必要性、PE 条件），后者承担了贡献列表的功能。

## 3. Method 整节组织
- II. Preliminaries
  - A 运动学与动力学：关节空间 → 笛卡尔空间，理由是任务在笛卡尔空间："the recognition task is carried out in the Cartesian space, we perform transformation of the robot dynamics"（p.3）。
  - B 参考模型：沿用已有工作："The following desired reference model (Fig. 3) is defined to be followed by the actual manipulator as in [11], [54]"（p.3）；参数选取交给应用："The selection of Mm, Cm and Km depends on specific applications."（p.3）。
  - C 控制目标：定义匹配误差，要求有限时间为零，并写出整个方法的试次时序（第一次试验学 ELM，从第二次起更新参考模型）："After ELM learning in the first trial, i.e., w = 0, the controlled system matches the reference model (6) without need of further learning."（p.4）；"Thereafter, xd and fd in (6) will be updated from the second trial for haptic identification."（p.4）。
  - D 基于 ELM 的 SLFN：通用 ELM 及伪逆解，借用模块的背景知识，写到矩阵式。
- III. Robotic Learning Control（内层：让机器人精确匹配参考模型）：替代匹配误差 → 滤波匹配误差 z → 参考速度与加速度 → ELM 逼近 → 控制输入 (19) → 闭环 (20) → 有限时间的必要性 → 回归变形 (21)–(24) → 滤波变量 (25)(26) → P、Q (27) → 辅助向量 W (28)–(30) → 学习律 (31) → V1 证明 W 有限时间收敛 → PE 保证 P 正定 → V2 证明 z 有限时间为零 → 第二次试验起沿用权值。
- IV. Reference Model Adaptation（外层：逐次试验辨识）：A 参考点与前馈力的调整（单方向假设 → 环境模型 (39) → 参考轨迹形状 (40) → 闭环 (41) → 平衡点 (42) → 调整律 (43)(44)，其中两个因子暂不给出）→ B 几何与弹性学习（重参数化 (45) → 线性回归 (46) → 加权最小二乘 (47) → 恢复刚度与边界 (48) → 初值 → 物体移开时的处理 (49) → 权重序列 (50) → 用刚度估计算出两个因子 (51)）。
- 排序依据：前提依赖。第 III 节保证“实际系统 = 参考模型”，第 IV 节在这一等式成立的前提下才能用参考模型的平衡方程做辨识；第 IV-B 的辨识结果又回填第 IV-A 留空的因子。
- 理论位置：没有 Theorem、Lemma 或 Proposition 编号，所有证明都写在第 III 节的设计叙述中，引用 [16]、[49]、[50]、[51] 的已有结论完成关键步骤。Remark：全文没有。

## 4. 小节开头
- III：路线图加直接定义。"In the following, let us design the learning control step by step."（p.4）；"To facilitate the following design process, an alternative matching error is defined as"（p.4）。动机已在 II-C 交代，这里不再重复。
- 有限时间学习律这一段的开头是“任务需求 → 必要性”："Due to the requirement of updating xd and fd of the reference model in each trial, it is necessary to guarantee"（p.5），把引言里的理由在使用处重述一次。
- IV-A：以简化假设开头："For ease of computation but without loss of generality, we assume that the robot manipulator detects the object only in one direction"（p.6）。
- IV-B：直接借用已有定义："According to [11], let us define"（p.7）。辨识器整体沿用 [11]，所以不写“已有做法 → 局限”。

## 5. 新构造如何引出
- 滤波匹配误差 z：由便于设计引出（先给拉普拉斯形式，再为简化计算改写）："To simplify the calculation, we redesign the filtered matching error as"（p.4）。
- 有限时间学习律：由任务时序的必要性引出，构造按步骤描述（滤波变量 → P、Q 累积 → 辅助向量 W → 学习律），学习律形式注明来自 [16]："To guarantee the finite-time convergence of the estimation error"（p.5）。滤波变量这一步的目的只有一句："To derive the parameter learning law, let us define the filtered variables"（p.5）。
- 辨识器（观测类构造）如何引出：
  - 前提链：第 III 节使匹配误差为零 → 参考模型成立 → 每次试验足够长时达到平衡 → 平衡方程 (42)。"Assume that a finite time tf is taken by each trail, and it is sufficiently large so that at the end of each trial"（p.6）；"Since the error e no longer changes at the equilibrium point"（p.7）。
  - 调整律直接沿用："according to [11], [54] we use the adaptation law of reference point xd and feedforward force fd from one trial k to the next"（p.7）。
  - 辨识算法的选择理由是参数线性："Due to the linearity of parameters in (46), a weighted least square [53] can be employed for fast convergence"（p.7）。
  - 回归式的来源句指向闭环 (20)："Combining (45) with the closed-loop dynamics (20), we obtain"（p.7），而逻辑上它来自平衡方程 (42)，文字没有点明这一步。
- 辨识输出如何进入后续设计：刚度估计回填到调整律中的两个因子。调整律写出时先留空并前向引用："They both will be designed latter."（p.7）；辨识之后补上："we can acquire the compliance factor αk and the relaxing factor ζk"（p.7）。于是“调整参考点 → 新平衡 → 辨识 → 更新因子 → 再调整”形成逐次闭环。
- 初值选择用人类类比给理由："This is because when we humans explore the environment by hand without vision, we prefer to assume the unknown object hard and large."（p.7）。

## 6. 公式前后
- 公式前：多为一句目的（便于设计、简化计算、推导学习律、保证有限时间），或用 as in [x] 注明出处。
- 公式后：交代符号身份和各项作用。控制输入 (19) 之后逐项说明鲁棒项补偿什么："is employed to compensate for the ELM approximation error."（p.4）；学习律之后紧接收敛性推导。
- 核心构造（学习律链条、控制输入）写到实际计算式；借用模块（ELM 通用形式、加权最小二乘、五次多项式参考轨迹、调整律）也写到完整公式，但只注明出处，不讨论设计理由："the reference point changes in a manner as in [52] as follows"（p.6）。
- 省略：增益取值和 ELM 隐层规模放到仿真节；关键收敛步骤借用文献结论，例如 PE 条件："according to [49], with a periodic or periodic-like input for the ELM, the matrix H is persistently excited"（p.5）；有限时间判据："according to [50], the convergence of W can be ensured in a finite time"（p.6）。

## 7. 性质与 Remark
- 性质不用命题或定理，在设计叙述中直接推出，并用一句话总结："In a word, the filtered matching error z would converge to 0 in a finite time"（p.6）。性质紧跟构造（同一小节内），随后马上落到对任务的意义："From the second trial, there is no need to relearn the weight parameter"（p.6）。
- 辨识器（IV-B）没有给收敛性分析，只给算法和初值规则，收敛由仿真展示："the robot manipulator can estimate the stiffness and the rest position of the spring exactly."（p.9）。
- 没有 Remark，也没有写局限；结论只复述贡献并以仿真收尾："Extensive simulations have been carried out to examine and demonstrate the validity and effectiveness of our control design."（p.10）。

## 8. 可迁移的逻辑规律
1. 在 Preliminaries 的“控制目标”里写出整套方法的时间安排（第一次试验学模型，此后更新参考模型并辨识），后面的方法节都按这个安排展开；有限时间这类“强保证”的必要性因此可以由时间安排直接推出，而不只是为了性能更好。
2. 两层结构按前提排序：先写让“实际系统 = 参考模型”成立的控制层，再写依赖这一等式的辨识层；辨识层开头先交代平衡条件这个前提。
3. 辨识器沿用已有框架时，开头直接用 According to [11]，只在选择算法处给一句理由（参数线性 → 加权最小二乘），新意集中在控制层。
4. 辨识输出回填前面的更新律时，在更新律处先留空并前向引用，辨识之后补上，这样读者在第一次看到更新律时就知道还有一个闭环。
5. 无定理体例：证明嵌入设计叙述，每段推导结束时用一句话说明对任务的意义（第二次试验起不必再学）；适合推导短、强调任务时序的论文，但辨识层的收敛只能靠仿真支撑。
