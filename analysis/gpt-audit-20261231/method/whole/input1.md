# 方法部分事实材料

方括号为材料中的引文编号。以下为研究笔记与公式，按主题归类。

## (a) 任务、对象、已知量、未知量与目标

**对象。** 一台或两台 $n$ 自由度串联机械臂（实验为 $n=7$），腕部装六维力/力矩传感器（force-torque sensor），末端装随臂运动的 RGB 相机（eye-in-hand camera）。

**任务。** 接触丰富的装配（contact-rich assembly）：轴孔装配（peg-in-hole）和插头插座装配（plug-socket）。单臂时，机械臂把手中的零件装到环境中的配合件上；双臂时，两个零件分别固定在两臂末端，由两臂配合完成。零件和关节的初始位置在一定范围内随机。

**可测量。** RGB 图像 $\boldsymbol o_t$，关节位置和速度 $\boldsymbol q_t,\dot{\boldsymbol q}_t$，末端位姿和速度 $\boldsymbol x_t,\dot{\boldsymbol x}_t$，末端接触力 $\boldsymbol F_{xyz}$ 与力矩 $\boldsymbol\tau_{xyz}$。

**事先给定。** 任务完成时的目标图像 $\boldsymbol o^{*}$（单臂一张视图，双臂为两臂相机各一张视图）；期望惯量 $\boldsymbol M_d$、基准刚度 $\boldsymbol K_d$ 和基准阻尼 $\boldsymbol B_d$；奖励的权重和阈值；阻抗调整量的允许范围。

**未知或难以准确得到。** 正运动学、雅可比矩阵、惯量矩阵、重力和摩擦的准确参数；接触状态的转移概率；末端加速度的准确测量；各装配阶段合适的刚度和阻尼。

**假设与简化。**
1. 装配过程可写成有限时域离散马尔可夫决策过程（finite-horizon discrete MDP）。
2. 每个高层周期结束时，期望末端线速度为零。
3. 装配速度低，$\dot{\hat{\boldsymbol J}}\dot{\boldsymbol q}$ 可以忽略。
4. 用于训练深度模型的数据覆盖装配所需的工作空间；模型离线训练好后，在线直接使用，不频繁更新。

**问题形式。** MDP 为 $[\mathcal S,\mathcal A,P(\boldsymbol s_{t+1}\mid\boldsymbol s_t,\boldsymbol a_t),r(\boldsymbol s_t,\boldsymbol a_t),\gamma]$，$\boldsymbol s_t\in\mathcal S$，$\boldsymbol a_t\in\mathcal A$，$r:\mathcal S\times\mathcal A\to\mathbb R$，$\gamma\in[0,1]$。寻找策略 $\pi:\mathcal S\to\mathcal A$，使折扣累计奖励的期望最大：
$$\eta(\pi)=\mathbb E_{\pi}\Big[\sum_{t=0}^{N}\gamma^{t}r(\boldsymbol s_t,\boldsymbol a_t)\Big].$$

**直接这样建模的难处（原文所述三点）。** 状态是高维多模态的；接触交互带有不确定性；任务条件变化时控制要随之调整。

**要达到的目标。** 由视觉、力觉和机器人状态在线决定末端如何运动、末端有多硬，并把这一决定变成平滑、接触力受限的关节力矩，在零件间隙、形状和初始位置变化时仍能完成装配。

## (b) 符号表

| 符号 | 含义 | 维数 |
|---|---|---|
| $t$；$N$ | 高层决策时刻；任务时域长度 | 标量 |
| $T$；$k$ | 相邻两次高层动作的时间间隔；该间隔内的低层时刻，$k\in[t,t+T]$ | 标量 |
| $\boldsymbol s_t,\boldsymbol a_t$ | 高层状态、动作 | 见 (c) |
| $P,\ r,\ \gamma$ | 转移概率、奖励、折扣因子 | — |
| $\pi,\ \Pi$ | 策略、可选策略集合 | — |
| $\rho_\pi$ | 策略 $\pi$ 引起的状态-动作分布 | — |
| $\mathcal H,\ \kappa$ | 策略熵、温度参数（原文温度记作 $\alpha$，与四元数相混，此处改为 $\kappa$） | 标量 |
| $Q^\pi,\ V_s^\pi,\ Z^{\pi}$ | 软动作值函数、软状态值函数、归一化函数 | 标量 |
| $\boldsymbol o,\hat{\boldsymbol o},\boldsymbol o^{*}$ | 输入图像、重建图像、目标图像 | RGB 图像 |
| $\boldsymbol z;\ \boldsymbol\mu,\boldsymbol\sigma$ | 图像潜变量；其均值和标准差 | $\mathbb R^{d_z}$ |
| $q_\phi(\boldsymbol z\mid\boldsymbol o),\ p_\psi(\boldsymbol o\mid\boldsymbol z),\ p(\boldsymbol z)$ | 编码器分布、解码器分布、先验 | — |
| $\boldsymbol y_t$ | 拼接后、滤波前的多模态观测 | 各分量维数之和 |
| $\boldsymbol q,\dot{\boldsymbol q},\ddot{\boldsymbol q}$ | 关节位置、速度、加速度 | $\mathbb R^n$ |
| $\boldsymbol x=[\boldsymbol p^\top\ \boldsymbol\alpha^\top]^\top$ | 末端位姿 | $\mathbb R^m$ |
| $\boldsymbol p$；$\boldsymbol\alpha$；$\boldsymbol\omega$ | 末端位置；单位四元数姿态；角速度 | $\mathbb R^3$；$\mathbb R^4$；$\mathbb R^3$ |
| $\Delta\boldsymbol p,\Delta\boldsymbol\alpha$；$\Delta\boldsymbol x$ | 位置、姿态变化量；二者合写 | $\mathbb R^3,\mathbb R^4$；同 $\boldsymbol x$ |
| $\boldsymbol p_{\rm des},\boldsymbol\alpha_{\rm des}$ | 本周期末的期望位置、姿态 | $\mathbb R^3,\mathbb R^4$ |
| $\boldsymbol S_p(k),\boldsymbol S_\alpha(k)$ | 位置、姿态插值轨迹 | $\mathbb R^3,\mathbb R^4$ |
| $\boldsymbol x_d,\dot{\boldsymbol x}_d,\ddot{\boldsymbol x}_d$ | 低层使用的期望位姿、速度、加速度 | $\mathbb R^m$ |
| $\boldsymbol e=\boldsymbol x_d-\boldsymbol x$，$\dot{\boldsymbol e}$ | 位姿、速度跟踪误差 | $\mathbb R^m$ |
| $\hat{\boldsymbol f},\hat{\boldsymbol J}$ | 学到的正运动学、雅可比矩阵 | $\mathbb R^m$，$\mathbb R^{m\times n}$ |
| $\hat{\boldsymbol M},\hat{\boldsymbol C}$ | 学到的惯量矩阵、离心力与科氏力矩阵 | $\mathbb R^{n\times n}$ |
| $\hat V,\ \hat{\boldsymbol G}=\partial\hat V/\partial\boldsymbol q$ | 势能、重力项 | 标量，$\mathbb R^n$ |
| $\hat{\boldsymbol U},\hat{\boldsymbol U}_d,\hat{\boldsymbol U}_o$ | 惯量矩阵的下三角因子、其对角元、非对角元 | $\mathbb R^{n\times n}$，$\mathbb R^n$，$\mathbb R^{n(n-1)/2}$ |
| $\hat{\boldsymbol\tau}_f$ | 学到的关节摩擦力矩（取作用于关节的方向） | $\mathbb R^n$ |
| $\boldsymbol\tau_M;\ \boldsymbol\tau$ | 动力学模型中的关节输出力矩；控制器给出的力矩指令 | $\mathbb R^n$ |
| $\boldsymbol\tau_{\rm ext}$ | 外力折算到关节的力矩 | $\mathbb R^n$ |
| $\boldsymbol M_d,\boldsymbol B_d,\boldsymbol K_d$ | 期望惯量、基准阻尼、基准刚度 | $m\times m$ |
| $\Delta\boldsymbol B_d,\Delta\boldsymbol K_d;\ \hat{\boldsymbol B}_d,\hat{\boldsymbol K}_d$ | 策略给出的调整量；调整后的阻尼、刚度 | $m\times m$ |
| $\boldsymbol F_{\rm ext},\boldsymbol F_{xyz},\boldsymbol\tau_{xyz}$ | 操作空间外力；测得的力；测得的力矩 | $6$；$3$；$3$ |
| $\boldsymbol T(\boldsymbol\alpha)$ | 由姿态决定的力矩变换矩阵（原文记作 $\boldsymbol B(\boldsymbol\alpha)$，与阻尼相近，改名） | $3\times3$ |
| $\boldsymbol e_d,\boldsymbol e_o,\boldsymbol e_z,\boldsymbol e_{\rm img}$ | 奖励中的位置、姿态、竖直位置、图像编码误差 | 前三者按位姿分量；$\mathbb R^{d_z}$ |
| $W_d,W_o,W_z,W_{\rm img}$；$\varepsilon_1,\varepsilon_2,\varepsilon_3$ | 奖励权重；力、竖直误差、图像误差的阈值 | 正标量 |
| $\otimes$；$\cdot$ | 四元数乘法；四元数作为四维向量的内积 | — |

## (c) 各组成部分（按名称拼音顺序）

### 变阻抗控制器（variable impedance controller）
- **输入**：轨迹插值给出的 $\boldsymbol x_d,\dot{\boldsymbol x}_d,\ddot{\boldsymbol x}_d$；策略给出的 $\Delta\boldsymbol K_d,\Delta\boldsymbol B_d$；两个深度模型给出的 $\hat{\boldsymbol J},\hat{\boldsymbol M},\hat{\boldsymbol C}\dot{\boldsymbol q},\hat{\boldsymbol G},\hat{\boldsymbol\tau}_f$；测得的 $\boldsymbol q,\dot{\boldsymbol q},\boldsymbol x,\dot{\boldsymbol x}$ 和力。
- **输出**：关节力矩 $\boldsymbol\tau$，直接作用于机械臂。

**期望的交互关系**（阻抗控制原理借自 [16]）：
$$\boldsymbol M_d(\ddot{\boldsymbol x}_d-\ddot{\boldsymbol x})+\boldsymbol B_d(\dot{\boldsymbol x}_d-\dot{\boldsymbol x})+\boldsymbol K_d(\boldsymbol x_d-\boldsymbol x)=\boldsymbol F_{\rm ext}.$$
由符号可见，$\boldsymbol F_{\rm ext}$ 是末端作用于环境的力：静止接触时，$\boldsymbol x_d$ 超过 $\boldsymbol x$ 多少，末端就以相应的力压向环境，$\boldsymbol K_d$ 决定比例。

**外力的变换**：
$$\boldsymbol F_{\rm ext}=\begin{bmatrix}\boldsymbol I_3&\boldsymbol 0\\ \boldsymbol 0&\boldsymbol T(\boldsymbol\alpha)\end{bmatrix}\begin{bmatrix}\boldsymbol F_{xyz}\\ \boldsymbol\tau_{xyz}\end{bmatrix}\in\mathbb R^6.$$
力分量原样保留，力矩分量按当前姿态变换，使测得的力和力矩能用于阻抗关系。$\boldsymbol T(\boldsymbol\alpha)$ 的具体式子原文没有给。它对关节的作用为
$$\boldsymbol\tau_{\rm ext}=\hat{\boldsymbol J}^{\top}\boldsymbol F_{\rm ext}.$$

**加速度难以测准时的简化**：原文略去实际加速度 $\ddot{\boldsymbol x}$，把阻抗关系写成
$$\boldsymbol M_d\ddot{\boldsymbol x}_d+\boldsymbol B_d\dot{\boldsymbol e}+\boldsymbol K_d\boldsymbol e=\boldsymbol F_{\rm ext}.$$

**在线调整阻抗**：
$$\hat{\boldsymbol K}_d=\boldsymbol K_d+\Delta\boldsymbol K_d,\qquad \hat{\boldsymbol B}_d=\boldsymbol B_d+\Delta\boldsymbol B_d .$$
$\boldsymbol M_d$ 不调整。调整量限制在预定范围内；基准值过大或过小，会限制策略能探索到的阻抗，使最终成功率下降，所以基准值按对机器人力学特性和任务要求的经验选取。

$$\hat{\boldsymbol M}\ddot{\boldsymbol q}+\hat{\boldsymbol C}\dot{\boldsymbol q}+\hat{\boldsymbol G}=\boldsymbol\tau+\hat{\boldsymbol\tau}_f-\hat{\boldsymbol J}^{\top}\boldsymbol F_{\rm ext}.$$

低速近似下，$\dot{\boldsymbol x}=\hat{\boldsymbol J}\dot{\boldsymbol q}$，略去 $\dot{\hat{\boldsymbol J}}\dot{\boldsymbol q}$。材料给出模型准确时实现期望阻抗的主张。

**所用控制律**
$$\boldsymbol\tau=\hat{\boldsymbol C}(\boldsymbol q,\dot{\boldsymbol q})\dot{\boldsymbol q}+\hat{\boldsymbol G}(\boldsymbol q)+\big(\hat{\boldsymbol J}^{\top}-\hat{\boldsymbol M}(\boldsymbol q)\hat{\boldsymbol J}^{-1}\boldsymbol M_d^{-1}\big)\boldsymbol F_{\rm ext}+\hat{\boldsymbol M}(\boldsymbol q)\hat{\boldsymbol J}^{-1}\boldsymbol M_d^{-1}\big(\boldsymbol M_d\ddot{\boldsymbol x}_d+\hat{\boldsymbol B}_d\dot{\boldsymbol e}+\hat{\boldsymbol K}_d\boldsymbol e\big)-\hat{\boldsymbol\tau}_f .$$

- **来源**：阻抗控制 [16] 为借用；把阻抗参数放入强化学习动作的已有做法见 [5]；把学到的运动学和动力学模型与策略调整的阻抗合在一个力矩控制律中，是本文的组合。

### 多模态状态构建（multimodal state representation）
- **输入**：图像特征提取给出的图像特征；力/力矩数据；机器人状态 $(\boldsymbol q_t,\dot{\boldsymbol q}_t,\boldsymbol x_t,\dot{\boldsymbol x}_t)$。
- **输出**：滤波后的状态 $\boldsymbol s_t$，供在线策略学习选动作、奖励函数算奖励。

力/力矩和机器人状态本身维数低，不再提取特征，直接与图像特征拼接（按文字写成式子，（补））：
$$\boldsymbol y_t=\big[\boldsymbol z_t^{\top}\ \ \boldsymbol F_{xyz}^{\top}\ \ \boldsymbol\tau_{xyz}^{\top}\ \ \boldsymbol q_t^{\top}\ \ \dot{\boldsymbol q}_t^{\top}\ \ \boldsymbol x_t^{\top}\ \ \dot{\boldsymbol x}_t^{\top}\big]^{\top}.$$
再用卡尔曼滤波（Kalman filter）把当前测量与上一时刻的预测合成：
$$\boldsymbol s_t=\boldsymbol s_{t|t-1}+\boldsymbol L_t\big(\boldsymbol y_t-\boldsymbol H\boldsymbol s_{t|t-1}\big)\quad\text{（补）},$$
其中 $\boldsymbol s_{t|t-1}$ 是由上一时刻得到的预测，$\boldsymbol L_t$ 是卡尔曼增益，$\boldsymbol H$ 是观测矩阵。原文只用文字描述，没有给预测模型、$\boldsymbol H$ 和噪声协方差。
- **作用与依据**：视觉给出全局信息（目标在哪里、姿态如何），力觉给出接触后的局部信息，二者互补；滤波降低传感噪声，提高状态估计的准确度。力觉和机器人状态还弥补只依赖视觉注意力的不足：CBAM 的计算方式固定，在很不规则的环境中适应性有限。
- **来源**：卡尔曼滤波是通用方法；把它放在潜变量、力觉和本体状态拼接之后、强化学习之前，是本文的安排。

### 轨迹插值（trajectory interpolation）
- **输入**：策略给出的 $\Delta\boldsymbol p,\Delta\boldsymbol\alpha$；当前 $\boldsymbol p_t,\dot{\boldsymbol p}_t,\boldsymbol\alpha_t$。
- **输出**：$\{\boldsymbol x_k,\dot{\boldsymbol x}_k,\ddot{\boldsymbol x}_k\}_{k=t}^{t+T}$，作为变阻抗控制器的 $\boldsymbol x_d,\dot{\boldsymbol x}_d,\ddot{\boldsymbol x}_d$。

高层动作频率低，若直接作为目标，每次更新都会产生跳变；插值把一次动作变成一段平滑轨迹。

**位置**用三次样条（cubic spline）。目标 $\boldsymbol p_{\rm des}=\boldsymbol p_t+\Delta\boldsymbol p$。边界条件：
$$\boldsymbol S_p(t)=\boldsymbol p_t,\quad \dot{\boldsymbol S}_p(t)=\dot{\boldsymbol p}_t,\quad \boldsymbol S_p(t+T)=\boldsymbol p_t+\Delta\boldsymbol p,\quad \dot{\boldsymbol S}_p(t+T)=\boldsymbol 0 .$$
四个条件唯一确定三次多项式：
$$\boldsymbol S_p(k)=\frac1{T^3}\Big[T^3\boldsymbol p_t+T^3\dot{\boldsymbol p}_t(k-t)+T(k-t)^2\big(3\Delta\boldsymbol p-2T\dot{\boldsymbol p}_t\big)+(k-t)^3\big(-2\Delta\boldsymbol p+T\dot{\boldsymbol p}_t\big)\Big],\quad k\in[t,t+T].$$
求导可得速度和加速度（补）：
$$\dot{\boldsymbol S}_p=\dot{\boldsymbol p}_t+\tfrac{2(k-t)}{T^2}(3\Delta\boldsymbol p-2T\dot{\boldsymbol p}_t)+\tfrac{3(k-t)^2}{T^3}(-2\Delta\boldsymbol p+T\dot{\boldsymbol p}_t),$$
$$\ddot{\boldsymbol S}_p=\tfrac{2}{T^2}(3\Delta\boldsymbol p-2T\dot{\boldsymbol p}_t)+\tfrac{6(k-t)}{T^3}(-2\Delta\boldsymbol p+T\dot{\boldsymbol p}_t).$$
起点速度取当前实际速度，所以更换目标时期望速度从实际速度起步，不产生跳变（由公式可见）；终点速度取零（原文假设）。

**姿态**用球面线性插值（spherical linear interpolation, SLERP）。目标 $\boldsymbol\alpha_{\rm des}=\boldsymbol\alpha_t\otimes\Delta\boldsymbol\alpha$，
$$\boldsymbol S_\alpha(k)=\frac{\sin\!\big((1-\frac{k-t}{T})\theta\big)}{\sin\theta}\boldsymbol\alpha_t+\frac{\sin\!\big(\frac{k-t}{T}\theta\big)}{\sin\theta}\boldsymbol\alpha_{\rm des},\qquad \cos\theta=\boldsymbol\alpha_t\cdot\boldsymbol\alpha_{\rm des}.$$
由公式可见，插值结果始终是单位四元数，且在两姿态间匀速转动。
- **参数条件**：$T$ 等于高层周期；$\Delta\boldsymbol\alpha$ 须为单位四元数，$\sin\theta\neq0$（（补），原文未提）。
- **来源**：两种插值都是通用方法，原文没有引用文献。

### 奖励函数（reward function）
- **输入**：滤波后的状态，其中有末端位姿、力和当前图像特征；目标图像 $\boldsymbol o^{*}$ 经同一编码器得到的特征。
- **输出**：每步奖励 $r$，供在线策略学习使用。

$$\begin{aligned}r(\boldsymbol s_t)=&\ \exp(-W_d\|\boldsymbol e_d\|_2)+\exp(-W_o\|\boldsymbol e_o\|_2)+\exp(-W_{\rm img}\|\boldsymbol e_{\rm img}\|_2)+\exp(-W_z\|\boldsymbol e_z\|_2)\\&-\mathbb 1\big(\|\boldsymbol F_{\rm ext}\|_2>\varepsilon_1\big)+2\cdot\mathbb 1\big(\|\boldsymbol e_z\|_2<\varepsilon_2,\ \|\boldsymbol e_{\rm img}\|_2<\varepsilon_3\big).\end{aligned}$$
$\mathbb 1(\cdot)$ 在条件成立时为 1，否则为 0。图像编码误差是当前图像与目标图像在编码空间中的差；原文只有文字，按其含义写为（补）
$$\boldsymbol e_{\rm img}=\boldsymbol z(\boldsymbol o_t)-\boldsymbol z(\boldsymbol o^{*}).$$

**各项作用。**
- 位置误差项和姿态误差项引导末端到位、对正。
- 图像误差项用学到的特征判断任务进展。与手工特征或逐像素比较相比，对视觉条件变化和杂乱场景更稳健，也更能推广到不同任务设置。
- 竖直误差项针对插入深度，插入是否到位要靠它判断。
- 接触力超过 $\varepsilon_1$ 时扣 1，约束不安全的接触。
- 竖直误差和图像误差同时低于阈值时加 2，表示任务完成；两个条件一起用，深度到了而视觉不吻合时不会判为完成（后半句由公式可见）。
- 由公式可见，每个指数项都在 $(0,1]$ 内，误差越小越接近 1，远离目标时也有连续的引导；单步奖励上限为 6。

**权重选取。** 先对每个权重试一个宽的范围，看它对成功率、稳定性和效率的影响，再按任务取值：配合间隙小、精度要求高的轴孔装配加大 $W_d,W_o$；要求柔顺、对力敏感的插入加大 $W_z$。权重凭经验确定，没有自动调整的算法。
- **来源**：用目标图像的编码距离作为奖励的一部分是本文提出的。

### 上下层接口与动作空间（action space and interface）
- **输入**：在线策略学习输出的动作。**输出**：位姿变化量给轨迹插值，阻抗调整量给变阻抗控制器。

$$\boldsymbol a_t=(\Delta\boldsymbol x,\Delta\boldsymbol K_d,\Delta\boldsymbol B_d),\qquad \Delta\boldsymbol x=[\Delta\boldsymbol p^{\top}\ \Delta\boldsymbol\alpha^{\top}]^{\top}.$$
高层以 20 Hz 决定去哪里和有多硬，低层以 100 Hz 算出关节力矩，两层以插值衔接；由两个频率得 $T=0.05$ s，每个高层动作对应 5 个低层周期（由两频率推得）。
- **依据**：把复杂任务分到不同层次，可降低总体复杂度，让探索集中在相关的状态和动作范围内；阻抗作为动作，可使同一策略在接近、对准、插入各阶段采用不同的刚度和阻尼。
- **来源**：分层思想见 [14]、[15]；把阻抗参数放入动作空间见 [5]；与两层框架及学到的模型结合是本文的。

### 深度动力学模型（deep dynamic model）
- **输入**：$\boldsymbol q,\dot{\boldsymbol q},\ddot{\boldsymbol q}$（训练时）。**输出**：$\hat{\boldsymbol M},\hat{\boldsymbol C}\dot{\boldsymbol q},\hat{\boldsymbol G},\hat{\boldsymbol\tau}_f$，供变阻抗控制器使用；训练时还输出预测的关节力矩 $\boldsymbol\tau_M$。

由拉格朗日力学 $L=\tfrac12\dot{\boldsymbol q}^{\top}\hat{\boldsymbol M}\dot{\boldsymbol q}-\hat V$（补），无接触时
$$\hat{\boldsymbol M}(\boldsymbol q)\ddot{\boldsymbol q}+\dot{\hat{\boldsymbol M}}(\boldsymbol q)\dot{\boldsymbol q}-\frac12\frac{\partial}{\partial\boldsymbol q}\big(\dot{\boldsymbol q}^{\top}\hat{\boldsymbol M}(\boldsymbol q)\dot{\boldsymbol q}\big)+\frac{\partial\hat V}{\partial\boldsymbol q}=\boldsymbol\tau_M+\hat{\boldsymbol\tau}_f,$$
$$\hat{\boldsymbol C}(\boldsymbol q,\dot{\boldsymbol q})\dot{\boldsymbol q}\triangleq\dot{\hat{\boldsymbol M}}(\boldsymbol q)\dot{\boldsymbol q}-\frac12\frac{\partial}{\partial\boldsymbol q}\big(\dot{\boldsymbol q}^{\top}\hat{\boldsymbol M}(\boldsymbol q)\dot{\boldsymbol q}\big).$$
惯量矩阵用 Cholesky 形式构造：
$$\hat{\boldsymbol M}(\boldsymbol q)=\hat{\boldsymbol U}(\boldsymbol q)\hat{\boldsymbol U}(\boldsymbol q)^{\top},$$
$\hat{\boldsymbol U}$ 为下三角矩阵，对角元取自 $\hat{\boldsymbol U}_d(\boldsymbol q)$ 且非负，其余取自 $\hat{\boldsymbol U}_o(\boldsymbol q)$。这样 $\hat{\boldsymbol M}$ 由构造保证对称，并保持正定。

网络只学习 $\hat{\boldsymbol U}_d,\hat{\boldsymbol U}_o,\hat V$（输入 $\boldsymbol q$）和 $\hat{\boldsymbol\tau}_f$（框图中输入 $\dot{\boldsymbol q}$）；科氏力和重力由上式求导得到，不另设网络，因此各项之间保持拉格朗日方程规定的关系（后半句由公式可见）。摩擦视为库仑（Coulomb）、黏性（viscous）和 Stribeck 三种摩擦的组合。
- **来源**：总体做法借自 [25]，拉格朗日网络见 [23]、[24]。在本文中的作用是为接触任务的变阻抗控制提供模型。

### 深度运动学模型（deep kinematic model）
- **输入**：$\boldsymbol q$（及 $\dot{\boldsymbol q}$）。**输出**：$\hat{\boldsymbol f}(\boldsymbol q)$ 和 $\hat{\boldsymbol J}(\boldsymbol q)$，供变阻抗控制器使用。

$$\boldsymbol x=\hat{\boldsymbol f}(\boldsymbol q),\qquad \dot{\boldsymbol x}=\hat{\boldsymbol J}(\boldsymbol q)\dot{\boldsymbol q},\qquad \hat{\boldsymbol J}(\boldsymbol q)=\frac{\partial\hat{\boldsymbol f}(\boldsymbol q)}{\partial\boldsymbol q}.$$
雅可比矩阵由正运动学网络求导得到，位姿和速度因此来自同一个模型（后半句由公式可见）。姿态用四元数表示，与角速度的关系为
$$\dot{\boldsymbol\alpha}=\tfrac12\,\boldsymbol\alpha\otimes\boldsymbol\omega,$$
其中 $\boldsymbol\omega$ 在乘法中视为实部为零的四元数。由乘在右侧可见，这里的 $\boldsymbol\omega$ 表示在末端坐标系中。
- **网络**：全连接网络（FC-DNN），Swish 激活；选用这一结构是为了逐层求导方便（Swish 处处可导，由函数可见）。
- **来源**：借自 [25]。

### 图像特征提取（visual feature extraction）
- **输入**：RGB 图像 $\boldsymbol o$。**输出**：潜变量 $\boldsymbol z\sim\mathcal N(\boldsymbol\mu,\boldsymbol\sigma^2)$，供多模态状态构建使用；目标图像经同一编码器得到的特征供奖励函数使用。

变分自编码器（variational autoencoder, VAE）的编码器给出 $\boldsymbol\mu,\boldsymbol\sigma$，解码器由 $\boldsymbol z$ 重建 $\hat{\boldsymbol o}$。训练损失：
$$\mathcal L(\boldsymbol o,\hat{\boldsymbol o},\boldsymbol\mu,\boldsymbol\sigma)=-\mathbb E_{q_\phi(\boldsymbol z\mid\boldsymbol o)}\big[\log p_\psi(\boldsymbol o\mid\boldsymbol z)\big]+D_{\rm KL}\big(q_\phi(\boldsymbol z\mid\boldsymbol o)\,\|\,p(\boldsymbol z)\big),\qquad p(\boldsymbol z)=\mathcal N(\boldsymbol 0,\boldsymbol I).$$
第一项使潜变量保留重建图像所需的信息；第二项使后验分布靠近标准正态先验。
- **编码器**：ResNet-18 [26] 加卷积块注意力模块（convolutional block attention module, CBAM）[8]，使特征集中在与任务有关的图像区域。解码器在框图中为 ResNet，不含 CBAM。
- **应对 CBAM 的局限**：其计算方式固定，在很不规则的环境中可能适应不足；因此用不同环境条件下采集的多样数据训练，并在状态中加入力觉和机器人状态。
- **来源**：VAE、ResNet、CBAM 均为借用；本文把同一编码空间同时用于状态和奖励。

### 在线策略学习（online policy learning）
- **输入**：$\boldsymbol s_t$（多模态状态构建）和 $r$（奖励函数）。**输出**：动作 $\boldsymbol a_t$，经上下层接口送到低层。

采用软演员-评论家算法（soft actor-critic, SAC）。目标在累计奖励之外加入策略熵：
$$\eta_{\rm SAC}(\pi)=\sum_{t=0}^{N}\mathbb E_{(\boldsymbol s_t,\boldsymbol a_t)\sim\rho_\pi}\big[r(\boldsymbol s_t,\boldsymbol a_t)+\kappa\,\mathcal H(\pi(\cdot\mid\boldsymbol s_t))\big].$$
软动作值函数：
$$Q^{\pi}(\boldsymbol s_t,\boldsymbol a_t)=r(\boldsymbol s_t,\boldsymbol a_t)+\mathbb E_{\boldsymbol s_{t+1}\sim P}\big[\gamma V_s^{\pi}(\boldsymbol s_{t+1})\big],$$
$$V_s^{\pi}(\boldsymbol s_t)=\mathbb E_{\boldsymbol a_t\sim\pi}\big[Q^{\pi}(\boldsymbol s_t,\boldsymbol a_t)-\kappa\log\pi(\boldsymbol a_t\mid\boldsymbol s_t)\big]\quad\text{（补）}.$$
策略更新：
$$\pi_{\rm new}=\arg\min_{\pi'\in\Pi}D_{\rm KL}\!\left(\pi'(\cdot\mid\boldsymbol s_t)\,\Big\|\,\frac{\exp\big(\frac1\kappa Q^{\pi_{\rm old}}(\boldsymbol s_t,\cdot)\big)}{Z^{\pi_{\rm old}}(\boldsymbol s_t)}\right).$$
由公式可见，$Q$ 值高的动作得到较大概率，$\kappa$ 越大分布越平、探索越多；$Z$ 只起归一化作用。

**每步的过程**：滤波得到 $\boldsymbol s_t$；策略选 $\boldsymbol a_t$；低层在 $T$ 内执行；得到 $r$ 和 $\boldsymbol s_{t+1}$；收集一批转移后，更新两个评论家和演员。选动作、算奖励和更新都使用滤波后的状态。
- **作用**：两个 $Q$ 函数减轻过高估计；熵项鼓励探索；温度自适应，并采用软更新。
- **来源**：SAC 为借用，原文没有给出处；在滤波后的多模态状态和含阻抗的动作上使用它，是本文的安排。

**谁用谁的输出（汇总）**：图像特征提取 → 多模态状态构建、奖励函数；多模态状态构建 → 奖励函数、在线策略学习；奖励函数 → 在线策略学习；在线策略学习 → 上下层接口 → 轨迹插值、变阻抗控制器；轨迹插值、深度运动学模型、深度动力学模型 → 变阻抗控制器；变阻抗控制器 → 机械臂，新的测量再回到图像特征提取和多模态状态构建。

## (d) 定理、引理、性质

未提供闭环稳定性与学习收敛证明。

## (e) 与方法有关的取舍

- **状态的获取**：端到端地由图像直接输出控制力矩 [9]；由多模态输入做自监督表示，再用于强化学习 [12]。本文用 VAE 把图像压到低维潜空间，这类做法可提高样本效率 [3]–[6]；注意力机制能使编码集中于关键特征 [7]、[8]。原文没有逐一指出 [9]、[12] 的不足。
- **奖励中的视觉项**：手工特征和逐像素比较对视觉条件变化不够稳健，改用学到的特征空间中的距离。
- **固定阻抗**：动作维数少，早期探索快；但不能随装配阶段调整，后期成功率低。
- **阻抗参数的来源**：逆强化学习求变阻抗 [18]，或把阻抗参数放入强化学习的动作 [5]；[19] 把这类设计用于超声扫查。本文取后一种思路，并在低层加入学到的模型。
- **建模方法**：传统建模随机器人复杂程度增加而困难；数据驱动的做法有高斯过程学习运动学结构 [20]、神经网络实时逆运动学 [21]、SE(3) 中的位姿估计网络 [22]、深度拉格朗日模型 [23]、[24]。本文沿用结合机器人先验知识的 [25]。
- **离线训练还是在线更新深度模型**：在线更新可能收敛慢，并给控制回路带来延迟；故离线训练后直接使用。
- **仿真到实物**：[13] 用迁移学习处理这一差距；本文认为仿真与实物的光照、纹理、相机特性差异大，VAE 编码空间也随之不同，所以在实物上重新训练策略。
- **骨干网络**：ResNet-18、34、50 的精度相近，选 ResNet-18 是因为计算快。
- **潜变量维数**：16 维信息不足，难以精确定位；256 维损失更低，但冗余特征会削弱力觉和机器人状态的分量，训练也慢；原文认为 128 维最合适。
- **加速度测量**：难以测准，故控制律中不用测得的末端加速度。

## (f) 实现细节和取值

方法叙述中给出的：
- 高层 20 Hz，低层 100 Hz。
- 运动学网络 $4\times128$，Swish 激活；动力学网络 $\hat{\boldsymbol U}_o,\hat{\boldsymbol U}_d,\hat{\boldsymbol\tau}_f,\hat V$ 各为 $2\times128$，Swish 激活。
- 奖励中的惩罚为 1，完成奖励为 2。

以下出自论文的实验部分：
- 平台为双臂机器人，每臂 7 自由度，仿真用 MuJoCo；力/力矩采样 100 Hz。
- 深度模型数据：每臂 50 条轨迹，每条 20 s，100 Hz，共 $1\times10^5$ 个样本。激励轨迹取正余弦级数，处处可导，并通过参数覆盖所需工作空间：
$$q_i^{\rm ref}(t)=q_{0}^{i}+\sum_{l=1}^{N_l}\big[a_l^{i}\cos(\omega_f l t)+b_l^{i}\sin(\omega_f l t)\big],$$
$q_0^i$ 为初始偏置，$N_l$ 为项数，$a_l^i,b_l^i$ 为幅值，$\omega_f$ 为基频；参数在预定安全范围内随机选取。
- 运动学模型在 100 个均匀采样的关节位形上检验，位置误差均方根约 2.6–3.1 mm。
- VAE 数据：末端相机采集的 12000 张图像（每个任务 20 min，10 Hz），含仿真和实物、单臂和双臂。
- 高层策略、VAE 和加入 CBAM 的 ResNet 在 Apple M1 Pro 上运行，每帧少于 20 ms。
- 策略训练：仿真曲线画到 $1\times10^6$ 步；实物每个策略约 6 h、$5\times10^5$ 步。实物噪声大，初始随机范围缩小，以稳定早期学习。
- 训练间隙 2 mm，测试间隙 1–3 mm，并更换棱柱、圆柱和插头形状。
- 学到的行为：接近阶段刚度增大，对准和插入阶段阻尼增大。阻抗动作的曲线在 $[-1,1]$ 内，看来是归一化后的量，原文没有说明换算。

原文没有给的取值：$\gamma,\kappa$ 的初值，SAC 网络结构、学习率、批量、软更新系数，四个奖励权重和三个阈值，$\boldsymbol M_d,\boldsymbol K_d,\boldsymbol B_d$ 及调整范围，卡尔曼滤波参数，图像尺寸，深度模型的训练损失和优化器，$N_l,\omega_f$。
