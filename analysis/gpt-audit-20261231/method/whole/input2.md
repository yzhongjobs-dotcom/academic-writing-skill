# 方法部分事实材料

方括号为材料中的引文编号。以下为研究笔记与公式，按主题归类。

## (a) 任务、对象、已知与未知、假设、目标

**任务。** 六旋翼飞行器（hexacopter）刚性安装一个机器人接触装置（robotic contact device），与管道表面持续接触，做超声检测。环境的惯性、阻尼、刚度都不知道。要让飞行器既跟随给定的检测任务轨迹，又不产生过大的接触力，并且在外部力和力矩作用下仍能准确跟踪。

**对象。** 整机视为刚体。接触装置可在机体 $x$–$z$ 平面内相对飞行器转到指定倾角，检测时与机体一起运动。装置上有六维力/力矩传感器（force/torque sensor）和超声检测设备，弹簧用来保护超声设备免受大冲击。坐标系有三个：惯性系 $\mathcal F_w\{O_w x_w y_w z_w\}$、机体系 $\mathcal F_b\{O_b x_b y_b z_b\}$、环境系 $\mathcal F_e\{O_e x_e y_e z_e\}$。

**系统动力学（借用 [2],[12]，Newton–Euler 法）。** 令 $q=[p^{\rm T},\Phi^{\rm T}]^{\rm T}\in\mathbb R^6$，
$$H(q)\ddot q+C(q,\dot q)\dot q+G(q)=u-d_e,\qquad H=\mathrm{diag}\{mI_{3\times3},J\},$$
$$d_e=[f_w^{\rm T},\tau_w^{\rm T}]^{\rm T},\qquad f_w=f_{\rm dis}+f_e,\qquad f_e=[f_{e,x},f_{e,y},f_{e,z}]^{\rm T}.$$
$H$ 对称正定。外部力矢量既含扰动力 $f_{\rm dis}$，也含接触力 $f_e$。以下 $H(q),C(q,\dot q),G(q)$ 简记为 $H,C,G$。
符号约定（由公式可见）：$f_e$ 在 $p$ 越过 $p_e$ 时为正，是飞行器施加给环境的力，所以在动力学中以 $-d_e$ 出现，在导纳方程右端以 $-f_e$ 出现。

**静态环境模型（借用 [31]）。**
$$f_e=K_e(p-p_e)+D_e\dot p+M_e\ddot p .$$
$p_e$ 是飞行器刚好接触环境、尚未产生力时的飞行器位置；环境静止，故 $p_e$ 为常量。按 [32],[33]，也可简化为 $f_e=K_e(p-p_e)+D_e\dot p$ 或 $f_e=K_e(p-p_e)$。这个模型只用来说明轨迹和接触力由什么决定，学习律与控制器都不使用 $M_e,D_e,K_e,p_e$ 的数值。

**已知量。** $m,J$（从而 $H,C,G$）；任务轨迹 $p_t(t)$；每次运动的起止时刻 $t_0,t_f$；期望偏航角 $\psi_c$；代价权重 $\mathcal Q,\mathcal R$；导纳参数 $M_d,D_d,K_d$。

**可测量。** $p,v,\Phi,\Omega_b$（反馈给跟踪控制器）；接触力 $f_e$（力传感器，滤波后使用，供导纳滤波和代价计算）。

**未知量。** $M_e,D_e,K_e$、环境位置 $p_e$、扰动力 $f_{\rm dis}$、总外力矢量 $d_e$ 及其上界、最小代价 $W^*$ 与最优轨迹参数 $\zeta^*$、代价对轨迹参数的变化率。

**假设。** (1) 系统为刚体；(2) 环境静止；(3) $\lambda=\sup_{t\ge0}\|\Pi\|$ 有限，即外力矢量有界（原文未单列，由定义可见）；(4) 指令滤波误差有界，$\|\bar\alpha_2-\alpha_1\|\le a_0$；(5) 推导轨迹与参数的关系时，跟踪理想，即 $p\to p_c$。

**目标。** 两个相连的目标：
1. 不用环境知识，找到使交互代价最小的参考轨迹：$\zeta^*=\arg\min_\zeta W(\zeta)$；
2. 设计 $u$，使系统在外部力和力矩下仍有 $p\to p_c$（$t\to\infty$），相应地 $q$ 跟踪 $q_c$。

**信号关系。** 任务轨迹 $p_t$、实际位置 $p$、接触力 $f_e$ → 代价 $W$ → 更新参数 $\zeta$ → 参考轨迹 $p_r$ → 导纳滤波（同时接受 $f_e$）→ 指令轨迹 $p_c$ → 跟踪控制（同时接受 $\psi_c$ 与状态反馈）→ $u$ → 总推力 $f$、力矩 $\tau$ → 飞行器与环境。前一段每完成一次运动更新一次，后一段在运动中连续运行（由公式可见）。

## (b) 符号表

| 符号 | 含义 | 维数 |
|---|---|---|
| $p=[x,y,z]^{\rm T}$，$v$ | 飞行器在 $\mathcal F_w$ 中的位置、线速度 | $\mathbb R^3$ |
| $\Phi=[\phi,\theta,\psi]^{\rm T}$ | 滚转、俯仰、偏航欧拉角 | $\mathbb R^3$ |
| $\Omega_b$ | 机体系中表示的角速度 | $\mathbb R^3$ |
| $R_{b,w}$ | 由 $\mathcal F_b$ 到 $\mathcal F_w$ 的旋转矩阵，$R_{b,w}(3,3)$ 为其第 3 行第 3 列 | $SO(3)$ |
| $T_b$ | 欧拉角速率与 $\Omega_b$ 之间的变换矩阵 | $\mathbb R^{3\times3}$ |
| $q$，$q_c=[p_c^{\rm T},\Phi_c^{\rm T}]^{\rm T}$ | 状态、指令状态 | $\mathbb R^6$ |
| $m$，$J$ | 总质量、惯量张量 | 标量，$\mathbb R^{3\times3}$ |
| $H$，$C$，$G$ | 惯性矩阵、科氏矩阵、重力项 | $\mathbb R^{6\times6}$，$\mathbb R^{6\times6}$，$\mathbb R^6$ |
| $u$，$u(i)$ | 广义输入及其第 $i$ 个元素 | $\mathbb R^6$，标量 |
| $f$，$\tau$ | 总推力、输入力矩 | 标量，$\mathbb R^3$ |
| $d_e$ | 外部力矢量（external wrench） | $\mathbb R^6$ |
| $f_w,\tau_w,f_{\rm dis},f_e$ | 外力、外力矩、扰动力、接触力 | $\mathbb R^3$ |
| $M_e,D_e,K_e$ | 环境惯性、阻尼、刚度 | $\mathbb R^{3\times3}$ |
| $p_e$ | 刚接触而无力时的飞行器位置 | $\mathbb R^3$ |
| $M_d,D_d,K_d$ | 导纳滤波的惯性、阻尼、刚度 | $\mathbb R^{3\times3}$ |
| $p_t,p_r,p_c$ | 任务轨迹、参考轨迹、修正后的指令轨迹 | $\mathbb R^3$ |
| $\mathcal Q,\mathcal R$ | 代价权重，正定对角 | $\mathbb R^{3\times3}$ |
| $W$，$W^*$ | 代价及其最小值 | 标量 |
| $\zeta$，$\zeta^*$，$\zeta^j$ | 轨迹参数、最优值、第 $j$ 次迭代的值 | 标量（所给轨迹形式下） |
| $\varrho(t)$，$t_s$ | 最小加加速度曲线、归一化时间 | 标量 |
| $\bar\delta$，$\epsilon^j$，$\mu$ | 收敛率、学习率、步长系数 | 标量 |
| $g(\zeta^j)$，$\underline g$，$\bar g$ | 相邻迭代的代价变化率及其正的下、上界 | 标量 |
| $z_1,z_2$ | 位姿跟踪误差、速度误差 | $\mathbb R^6$ |
| $\alpha_1$，$\bar\alpha_1$，$\bar\alpha_2$，$\alpha_2$ | 虚拟控制；$\bar\alpha_1=q_c$；$\alpha_1$ 的滤波输出；$\alpha_2=u$ | $\mathbb R^6$ |
| $\sigma$ | 滤波时间常数，$>0$ | 标量 |
| $\chi_1,\chi_2$ | 补偿信号 | $\mathbb R^6$ |
| $s_1,s_2$ | 扣除补偿后的误差 | $\mathbb R^6$ |
| $K_1,K_2$ | 正定对角增益 | $\mathbb R^{6\times6}$ |
| $a_1,a_2,\eta_1,\eta_2,\gamma$ | 正常数 | 标量 |
| $\Pi$，$\Psi$ | 不确定量矩阵、可计算向量 | $\mathbb R^{18\times6}$，$\mathbb R^{18}$ |
| $\lambda,\hat\lambda,\tilde\lambda=\lambda-\hat\lambda$ | $\Pi$ 范数的上确界、估计、估计误差 | 标量 |
| $\varepsilon$，$\xi_2=\hat\lambda\varepsilon$ | 鲁棒项的方向信号 | $\mathbb R^6$ |
| $a_0$ | 滤波误差上界 | 标量 |
| $V_1,V_2,V$ | Lyapunov 函数 | 标量 |
| $N$ | 证明用的矩阵 | $\mathbb R^{2\times2}$ |
| $\mu_{\min}\{\cdot\}$ | 最小特征值（与步长系数 $\mu$ 不同） | 标量 |
| $\mathbf 1_6$ | 元素全为 1 的向量 | $\mathbb R^6$ |

注意区分 $\epsilon^j$（学习率）和 $\varepsilon$（控制器信号）；$G$（重力）、$g(\cdot)$（代价变化率）与重力加速度也不同。

## (c) 设计的各个组成部分（按拼音顺序）

### 补偿系统（compensation system）

- **输入**：滤波误差 $\bar\alpha_2-\alpha_1$（来自“虚拟控制律与一阶指令滤波”）。**输出**：$\chi_1,\chi_2$，以及补偿后的误差 $s_1,s_2$，供虚拟控制律和自适应控制律使用。
- **计算式**：
$$\dot\chi_1=-K_1\chi_1+(\bar\alpha_2-\alpha_1)+\chi_2-\frac{a_1\chi_1}{\sqrt{\|\chi_1\|^2+\eta_1^2}},\qquad \chi_1(0)=0_6,$$
$$\dot\chi_2=-H^{-1}K_2\chi_2-H^{-1}\frac{a_2\chi_2}{\sqrt{\|\chi_2\|^2+\eta_2^2}},\qquad \chi_2(0)=0_6,$$
$$s_1=z_1-\chi_1,\qquad s_2=z_2-\chi_2 .$$
- **参数条件**：$K_1,K_2$ 正定对角，且 $\mu_{\min}\{K_1\}\mu_{\min}\{K_2\}>\tfrac14$；$a_1>a_0$，$a_2>0$；$\eta_1,\eta_2>0$。
- **各项作用**：$\bar\alpha_2-\alpha_1$ 把滤波造成的误差引入 $\chi_1$，从 $z_1$ 中减去后，$\dot s_1$ 不再含这一误差（原文的目的就是处理它的影响）。$-K_1\chi_1$、$-H^{-1}K_2\chi_2$ 使补偿信号衰减。$\chi_2$ 项使 $\dot s_1$ 中恰好出现 $s_2$ 而不是 $z_2$（由公式可见）。末项是平滑的符号型项，$a_1$ 大于滤波误差上界时可压住滤波误差，$\eta_k$ 避免在零点不连续（由公式可见）。
- **推导所需**：
$$\dot s_1=s_2+\alpha_1-\dot q_c+K_1\chi_1+\frac{a_1\chi_1}{\sqrt{\|\chi_1\|^2+\eta_1^2}} .$$
- **来源**：指令滤波与补偿信号的思路见 [27]–[29]；这里的补偿式与外部力矢量下的自适应设计结合，是本文的设计。

### 参考轨迹参数化（reference parameterization）

- **输入**：任务轨迹的起点 $p_t(t_0)$、终点 $p_t(t_f)$，参数 $\zeta$（来自“参考轨迹迭代学习”）。**输出**：$p_r(t)$，供“导纳滤波器”使用。
- **为什么可以把代价写成参数的函数**：跟踪理想时 $p\to p_c$，导纳方程成为
$$M_d(\ddot p-\ddot p_r)+D_d(\dot p-\dot p_r)+K_d(p-p_r)=-f_e .$$
代入环境模型得
$$(M_d+M_e)\ddot p+(D_d+D_e)\dot p+(K_d+K_e)p=M_d\ddot p_r+D_d\dot p_r+K_dp_r+K_ep_e .$$
$p_e$ 是常量，因此同一环境下 $p$ 由 $p_r$ 决定，$f_e$ 也随之决定。把 $p_r$ 写成 $p_r(\zeta)$ 后，依次有 $p(\zeta)$、$f_e(\zeta)$、$W(\zeta)$，寻找整条最优轨迹便化为
$$\zeta^*=\arg\min_\zeta W(\zeta).$$
- **所用轨迹（最小加加速度形式，minimum jerk，借用 [35],[36]）**：
$$p_r(t)=p_t(t_0)+\big(p_t(t_f)-p_t(t_0)\big)\varrho(t)\,\zeta,$$
$$\varrho(t)=10t_s^3-15t_s^4+6t_s^5,\qquad t_s=\frac{t-t_0}{t_f-t_0}.$$
- **作用**：$\zeta$ 缩放从起点到终点的位移。任务轨迹取同样曲线时，$\zeta=1$ 即 $p_r=p_t$；$\zeta<1$ 时参考终点退向起点，压入环境的深度减小（由公式可见）。
- **适用范围**：学习方法不限于这条曲线，参考轨迹只要能参数化就能用。
- **本文的部分**：借助“导纳＋环境”的合成方程，把未知环境下的交互优化化为对 $\zeta$ 的迭代寻优。

### 参考轨迹迭代学习（iteration-based reference learning）

- **输入**：每次运动结束后的代价 $W(\zeta^j)$（来自“交互代价函数”）和以往的 $\zeta$、$W$。**输出**：下一次运动的 $\zeta^{j+1}$，交给“参考轨迹参数化”。
- **希望实现的映射**：令 $W^*=W(\zeta^*)$，
$$W^*-W(\zeta^{j+1})=\bar\delta\,\big(W^*-W(\zeta^j)\big).$$
$|\bar\delta|<1$ 时，$j\to\infty$ 有 $W(\zeta^j)\to W^*$（依据 [37]）。$W^*$ 未知，不能直接用于更新。
- **学习律**：
$$\zeta^{j+1}=\zeta^j-\epsilon^jW(\zeta^j).$$
- **相邻运动的代价关系**：定义 $g(\zeta^j)$ 为相邻两次的代价变化率，
$$W(\zeta^{j+1})=W(\zeta^j)+g(\zeta^j)(\zeta^{j+1}-\zeta^j),$$

- **学习率的选取**：
  1. $g$ 的符号和界都已知，$0<\underline g<g(\zeta^j)<\bar g$：取 $\epsilon^j=\mu\bar g^{-1}$，$\mu\in(0,1]$。
  2. 符号和界都未知：符号选错，代价会增大，可用附加试验定符号。若 $\epsilon^j$ 为 $k$ 维，需要 $2^k$ 组试验 [38]。
  3. 变化率的幅值由已完成的运动估计：
$$|g(\zeta^j)|=\left|\frac{W(\zeta^{j-1})-W(\zeta^{j-2})}{\zeta^{j-1}-\zeta^{j-2}}\right|,\qquad \epsilon^j=\mu\,|g(\zeta^j)^{-1}| .$$


- **来源**：迭代学习收敛条件取自 [37]，试验定符号取自 [38]；把它用于空中接触的参考轨迹，并以相邻代价差确定学习率，是本文采用的方案。[15]–[17] 有与未知环境交互的同类思路。

### 导纳滤波器（admittance filter）

- **输入**：$p_r$（来自“参考轨迹参数化”），测得的 $f_e$。**输出**：$p_c$ 及其导数，进入 $q_c$，供跟踪控制使用。
- **计算式（借用 [9]）**：
$$M_d(\ddot p_c-\ddot p_r)+D_d(\dot p_c-\dot p_r)+K_d(p_c-p_r)=-f_e .$$
求解形式（由公式可见）：$\ddot p_c=\ddot p_r+M_d^{-1}\big[-f_e-D_d(\dot p_c-\dot p_r)-K_d(p_c-p_r)\big]$，积分得到 $\dot p_c,p_c$。
- **参数**：$M_d,D_d,K_d$ 为固定的惯性、阻尼、刚度矩阵，实际均取正定对角。
- **作用**：把接触力转换为对参考轨迹的修正。无接触力时，$p_c$ 趋于 $p_r$；有接触力时，$p_c$ 朝减小压入的方向偏离 $p_r$，$K_d$ 决定稳态偏离量（由公式可见）。
- **依据**：只用固定导纳参数和固定参考轨迹时，交互过于保守，应当考虑环境动力学；本文保持导纳参数不变，改为优化 $p_r$。

### 交互代价函数（cost function）

- **输入**：$p_t$、实测 $p$、实测 $f_e$。**输出**：每次运动的代价 $W$，供“参考轨迹迭代学习”使用。
- **计算式**：
$$W=\int_{t_0}^{t_f}\Big((p-p_t)^{\rm T}\mathcal Q(p-p_t)+f_e^{\rm T}\mathcal Rf_e\Big)dt .$$
- **参数条件**：$\mathcal Q,\mathcal R$ 正定对角。$t_0,t_f$ 为每次运动的起止时刻。
- **作用**：第一项度量对任务轨迹的偏离，第二项度量接触力，两者权衡得到期望的交互性能。$\mathcal Q$ 相对大时偏重跟踪，接触力较大；$\mathcal R$ 相对大时偏重小接触力。注意误差相对任务轨迹 $p_t$，不是相对 $p_r$ 或 $p_c$。
- **依据**：人与柔顺环境接触时会修正原来的运动 [34]；环境较硬时，人会调整轨迹以减小接触力，参考轨迹逐渐变形而贴向环境表面。这个现象可表示为跟踪误差与接触力之间的平衡。二次型代价与线性二次调节器相似，用代价表示轨迹跟踪与接触力折中的做法见 [14]。
- **好处**：代价式不含环境模型，不需要环境知识；环境改变时，也不需要预先规定反馈增益便可保持期望的交互性能。

### 控制量分配与姿态指令（actuator inputs and commanded attitude）

- **输入**：$u$（来自“自适应控制律”）、当前姿态、给定 $\psi_c$。**输出**：总推力 $f$、力矩 $\tau$；$\Phi_c=[\phi_c,\theta_c,\psi_c]^{\rm T}$，与导纳滤波的 $p_c$ 合成 $q_c=[p_c^{\rm T},\Phi_c^{\rm T}]^{\rm T}$。
- **计算式（借用 [12],[30]）**：
$$\begin{bmatrix}f\\ \tau\end{bmatrix}=\begin{bmatrix}R_{b,w}(3,3)&0_{1\times3}\\0_{3\times1}&T_b^{\rm T}\end{bmatrix}^{-1}\begin{bmatrix}u(3)\\u(4)\\u(5)\\u(6)\end{bmatrix},$$
$$\begin{bmatrix}\phi_c\\\theta_c\end{bmatrix}=\begin{bmatrix}\sin^{-1}\!\Big[\dfrac1f\big(u(1)\sin\psi_c-u(2)\cos\psi_c\big)\Big]\\[2mm]\tan^{-1}\!\Big[\dfrac1{u(3)}\big(u(1)\cos\psi_c+u(2)\sin\psi_c\big)\Big]\end{bmatrix}.$$
- **作用**：飞行器只有一个总推力和三个力矩可用，因此竖直分量定推力，后三个分量定力矩，水平两个分量通过倾斜姿态实现（由公式可见）。
- **条件（由公式可见）**：$R_{b,w}(3,3)\ne0$，$T_b$ 可逆，$u(3)\ne0$，$\sin^{-1}$ 的自变量绝对值不超过 1。

### 虚拟控制律与一阶指令滤波（virtual control and first-order command filter）

- **输入**：$q,\dot q$；$q_c,\dot q_c$（来自“导纳滤波器”和“控制量分配与姿态指令”）；$\chi_1$（来自“补偿系统”）。**输出**：$\alpha_1,\bar\alpha_2,\dot{\bar\alpha}_2$ 和误差 $z_1,z_2$，供补偿系统与自适应控制律使用。
- **误差定义**：
$$z_1=q-\bar\alpha_1,\quad \bar\alpha_1=q_c;\qquad z_2=\dot q-\bar\alpha_2 .$$
- **虚拟控制**：
$$\alpha_1=-K_1z_1-\frac{a_1\chi_1}{\sqrt{\|\chi_1\|^2+\eta_1^2}}+\dot q_c .$$
- **滤波**：
$$\sigma\dot{\bar\alpha}_2+\bar\alpha_2=\alpha_1,\qquad \bar\alpha_2(0)=\alpha_1(0),\qquad \sigma>0 .$$
- **推导**：
$$\dot z_1=z_2+(\bar\alpha_2-\alpha_1)+\alpha_1-\dot q_c .$$
取 $V_1=\frac12s_1^{\rm T}s_1$，代入 $\dot s_1$（见“补偿系统”）与 $\alpha_1$，得
$$\dot V_1=-s_1^{\rm T}K_1s_1+s_1^{\rm T}s_2 .$$
第二项留给自适应控制律处理。
- **作用**：$-K_1z_1$ 反馈位姿误差；$\dot q_c$ 前馈指令速度；中间一项抵消 $\dot s_1$ 中补偿系统带来的平滑项（由公式可见）。滤波直接给出 $\dot{\bar\alpha}_2=(\alpha_1-\bar\alpha_2)/\sigma$，不需要对 $\alpha_1$ 作解析求导，从而避免传统反步法反复对虚拟控制求导引起的复杂度爆炸（explosion of complexity，[26]），减少计算。$\bar\alpha_2(0)=\alpha_1(0)$ 使初始滤波误差为零（由公式可见）。
- **来源**：反步法 [24],[25] 与指令滤波 [27]–[29] 是已有技术。

### 自适应控制律（adaptive control law）

- **输入**：$z_2$、$\dot q$、$s_1,s_2,\chi_2$（来自“补偿系统”与“虚拟控制律与一阶指令滤波”）、$\dot{\bar\alpha}_2$。**输出**：$u$，交给“控制量分配与姿态指令”。
- **误差动力学**：
$$\dot z_2=H^{-1}(u-d_e-C\dot q-G)-\dot{\bar\alpha}_2,$$
$$\dot s_2=H^{-1}(u-d_e-C\dot q-G)-\dot{\bar\alpha}_2+H^{-1}K_2\chi_2+H^{-1}\frac{a_2\chi_2}{\sqrt{\|\chi_2\|^2+\eta_2^2}} .$$
- **把未知项合成一个标量**：
$$\Pi=[\,I_{6\times6},\ \mathrm{diag}\{d_e\},\ H\,]^{\rm T}\in\mathbb R^{18\times6},\qquad \Psi=[\,s_1^{\rm T},\ -\mathbf 1_6^{\rm T},\ -\dot{\bar\alpha}_2^{\rm T}\,]^{\rm T}\in\mathbb R^{18},$$
所以 $\Pi^{\rm T}\Psi=s_1-d_e-H\dot{\bar\alpha}_2$。令 $\lambda=\sup_{t\ge0}\|\Pi\|$，只需在线估计这一个标量，不必逐分量估计 $d_e$（由公式可见）。
- **Lyapunov 函数及导数**：
$$V_2=V_1+\frac12s_2^{\rm T}Hs_2+\frac1{2\gamma}\tilde\lambda^2,$$
$$\dot V_2=-s_1^{\rm T}K_1s_1+s_2^{\rm T}\Big(u-C\dot q-G+K_2\chi_2+\frac{a_2\chi_2}{\sqrt{\|\chi_2\|^2+\eta_2^2}}\Big)+s_2^{\rm T}\Pi^{\rm T}\Psi-\frac1\gamma\tilde\lambda\dot{\hat\lambda}.$$
- **处理未知项的界**：
$$s_2^{\rm T}\Pi^{\rm T}\Psi\le\lambda s_2^{\rm T}\varepsilon+\eta_2\lambda,\qquad \varepsilon=\frac{s_2\Psi^{\rm T}\Psi}{\sqrt{\|s_2\|^2\|\Psi\|^2+\eta_2^2}} .$$
由 $\lambda=\hat\lambda+\tilde\lambda$，
$$\dot V_2\le-s_1^{\rm T}K_1s_1+s_2^{\rm T}\Big(u-C\dot q-G+K_2\chi_2+\frac{a_2\chi_2}{\sqrt{\|\chi_2\|^2+\eta_2^2}}\Big)+\hat\lambda s_2^{\rm T}\varepsilon+\tilde\lambda\Big(s_2^{\rm T}\varepsilon-\frac1\gamma\dot{\hat\lambda}\Big)+\eta_2\lambda .$$
- **控制律与自适应律**：
$$u=\alpha_2=-K_2z_2+C\dot q+G-\frac{a_2\chi_2}{\sqrt{\|\chi_2\|^2+\eta_2^2}}-\frac{s_2\,\xi_2^{\rm T}\xi_2}{\sqrt{\|s_2\|^2\|\xi_2\|^2+\eta_2^2}},\qquad \xi_2=\hat\lambda\varepsilon,$$
$$\dot{\hat\lambda}=\gamma s_2^{\rm T}\varepsilon-\gamma\eta_2\hat\lambda .$$
- **参数条件**：$K_2$ 正定对角，$\gamma,a_2,\eta_2>0$。
- **各项作用（由公式可见）**：$-K_2z_2$ 反馈速度误差，与 $K_2\chi_2$ 合成 $-K_2s_2$；$C\dot q+G$ 抵消已知动力学；第四项抵消补偿系统的平滑项；末项抵消 $\hat\lambda s_2^{\rm T}\varepsilon$，对付外部力矢量、$s_1$ 交叉项和 $H\dot{\bar\alpha}_2$，平滑后只剩不超过 $\eta_2$ 的余量。自适应律第一项随误差增大估计值，第二项使估计衰减，防止无限增长，并在 $\dot V_2$ 中产生 $\eta_2\tilde\lambda\hat\lambda$。
- **代入后的结果**：
$$\dot V_2\le-s_1^{\rm T}K_1s_1-s_2^{\rm T}K_2s_2+\eta_2(1+\lambda)+\eta_2\tilde\lambda\hat\lambda .$$
- **本文的部分**：指令滤波、误差补偿和单参数自适应结合，在外部力和力矩存在时跟踪位姿。跟踪控制器不直接使用 $f_e$ 的测量值（由公式可见）。

### 各部分的调用关系汇总

交互代价函数 → 参考轨迹迭代学习 → 参考轨迹参数化 → 导纳滤波器 → 虚拟控制律与一阶指令滤波 ⇄ 补偿系统 → 自适应控制律 → 控制量分配与姿态指令；最后一部分产生的 $\Phi_c$ 又进入 $q_c$。实测 $p,f_e$ 回到交互代价函数，$f_e$ 同时进入导纳滤波器。

## (d) 定理、引理、性质

**性质 1（学习收敛）。** 条件：$|1-g(\zeta^j)\epsilon^j|<1$。结论：代价逐次收缩到最小值。

**性质 2（未知项的界）。** 对任意 $s_2,\Psi$ 和 $\eta_2>0$，$s_2^{\rm T}\Pi^{\rm T}\Psi\le\lambda s_2^{\rm T}\varepsilon+\eta_2\lambda$。思路：先用范数不等式得到 $s_2^{\rm T}\Pi^{\rm T}\Psi\le\lambda\|s_2\|\|\Psi\|$。记 $r=\|s_2\|\|\Psi\|$，有
$$r-\frac{r^2}{r+\eta_2}=\frac{\eta_2r}{r+\eta_2}<\eta_2,\qquad \sqrt{r^2+\eta_2^2}\le r+\eta_2,$$
所以 $r<\dfrac{r^2}{\sqrt{r^2+\eta_2^2}}+\eta_2=s_2^{\rm T}\varepsilon+\eta_2$，两边乘 $\lambda$ 即得。

**定理 1（闭环稳定）。** 条件：上述系统动力学，采用所给 $u$ 与 $\dot{\hat\lambda}$；$\|\bar\alpha_2-\alpha_1\|\le a_0$，$a_1>a_0$，$\mu_{\min}\{K_1\}\mu_{\min}\{K_2\}>\frac14$。原文结论：对任意初值，在外部力和力矩下闭环状态有界，$q$ 收敛到 $q_c$。

证明分两部分。
- *$s_1,s_2,\tilde\lambda$ 有界。* 用 $V_2$ 与
$$\tilde\lambda\hat\lambda=\tilde\lambda(\lambda-\tilde\lambda)\le-\tfrac12\tilde\lambda^2+\tfrac12\lambda^2$$
得
$$\dot V_2\le-k_VV_2+c_V,\quad k_V=\min\{\mu_{\min}\{2K_1\},\mu_{\min}\{2H^{-1}K_2\},\gamma\eta_2\},\quad c_V=\eta_2\Big(1+\lambda+\frac{\lambda^2}2\Big),$$
$$V_2(t)\le\Big(V_2(0)-\frac{c_V}{k_V}\Big)e^{-k_Vt}+\frac{c_V}{k_V},\quad\forall t\ge0$$
（分析方式同 [12]）。
- *$\chi_1,\chi_2$ 有界。* 用 $V=\frac12\chi_1^{\rm T}\chi_1+\frac12\chi_2^{\rm T}H\chi_2$，
$$\dot V=-\chi_1^{\rm T}K_1\chi_1+\chi_1^{\rm T}(\bar\alpha_2-\alpha_1)+\chi_1^{\rm T}\chi_2-\frac{a_1\chi_1^{\rm T}\chi_1}{\sqrt{\|\chi_1\|^2+\eta_1^2}}-\chi_2^{\rm T}K_2\chi_2-\frac{a_2\chi_2^{\rm T}\chi_2}{\sqrt{\|\chi_2\|^2+\eta_2^2}}.$$
与性质 2 同理，$\|\chi_k\|-\dfrac{\chi_k^{\rm T}\chi_k}{\sqrt{\|\chi_k\|^2+\eta_k^2}}\le\eta_k$（$k=1,2$），故
$$\dot V\le-\chi_1^{\rm T}K_1\chi_1-\chi_2^{\rm T}K_2\chi_2+\chi_1^{\rm T}\chi_2-(a_1-a_0)\|\chi_1\|-a_2\|\chi_2\|+a_1\eta_1+a_2\eta_2$$
$$\le-\mu_{\min}\{N\}\big(\|\chi_1\|^2+\|\chi_2\|^2\big)+a_1\eta_1+a_2\eta_2,\qquad N=\begin{bmatrix}\mu_{\min}\{K_1\}&-\frac12\\-\frac12&\mu_{\min}\{K_2\}\end{bmatrix}.$$
增益条件保证 $N$ 正定。
- *合并。* $z_1=s_1+\chi_1$，$z_2=s_2+\chi_2$，因此两者有界，得到系统状态的结论。

## (e) 与方法有关的取舍

- **交互控制方式**：力/位混合控制（hybrid position/force control）[4] 与阻抗控制 [5]–[8] 都常用于空中接触。阻抗控制更鲁棒，在自由空间与受约束空间之间的过渡更平稳，因此用导纳形式。
- **固定还是调整**：[9],[10] 用固定阻抗调节接触力与末端位置的关系；环境未知时，阻抗与参考轨迹都固定偏于保守 [8]。可调阻抗 [11],[12]，也可调参考轨迹 [6],[13]；这些方法做到了稳定、柔顺，但较少研究最优交互。本文固定导纳参数，优化参考轨迹。
- **怎样求最优**：[14] 通过最小化代价得到导纳模型，但要求环境已知。[15]–[17] 将代价与迭代学习结合，用于未知环境。本文沿后一思路，把学习引入空中接触的导纳滤波器。
- **环境模型**：完整的质量–阻尼–刚度模型 [31] 与简化模型 [32],[33] 均可；方法不依赖模型数值，仿真用纯刚度模型。
- **学习率符号**：逐组试验 [38] 在 $k$ 维时需 $2^k$ 组；改用幅值估计并取正学习率，可以不判断符号。
- **跟踪控制**：可选 PID [18]、自适应 [19]、模糊 [20],[21]、迭代 [22]、预测 [23]、反步 [24]。反步法设计思路简单，与自适应结合能抵抗外部力和力矩 [25]，但反复求导造成复杂度爆炸 [26]。
- **指令滤波反步**：[27] 避免解析计算稳定函数的偏导；[28] 用改进的误差补偿信号，做已知非线性系统的有限时间控制；[29] 推广到不确定非线性系统的有限时间自适应控制。不足是假设虚拟控制系数有已知下界，且没有考虑外部力和力矩。本文针对后者加入自适应鲁棒项。

## (f) 实现细节和取值

**硬件与软件。** 总质量约 4.422 kg，轴距约 0.96 m，六个 KV330 无刷电机，15×5.5 桨。Pixhawk 做底层处理，Intel NUC-i7 做高层处理；Ubuntu 20.04、ROS-Noetic，经 MavLink 通信；控制频率 100 Hz。力传感器 SRI-M3713A。接触装置用碳纤维件、3D 打印连接件和铝合金制成；主体是带 360° 内齿槽的大齿轮，由 Dynamixel XH540-W270-R 电机上的小齿轮带动，传动比约 1:4.9。装置朝向与机体 $x$ 轴正向一致时为 0°，顺时针为正。检测值经无线传输显示在电脑上。

**以下取值原文放在仿真或实验中。**

仿真：
- $m=2.5$ kg，$J=\mathrm{diag}\{0.0820,0.0845,0.1377\}$ kg·m²，重力加速度 9.81 m/s²。
- $M_d=2.5I_3$，$D_d=25I_3$，$K_d=15I_3$。
- $K_1=\mathrm{diag}\{2.5,3,3,2.5,3,3\}$，$K_2=I_6$，$a_1=a_2=0.01$，$\eta_1=\eta_2=0.005$，$\sigma=0.05$，$\gamma=0.1$，$\psi_c=0$。这组增益满足 $\mu_{\min}\{K_1\}\mu_{\min}\{K_2\}=2.5>\frac14$。
- 任务轨迹 $p_t(t)=p_t(t_0)+(p_t(t_f)-p_t(t_0))\varrho(t)$，$t_0=0$，$t_f=30$ s，$p_t(t_0)=[0,0,1]^{\rm T}$，$p_t(t_f)=[0.2,0,1]^{\rm T}$（m）；初始 $\zeta=1$，画出的迭代编号为 0–12。
- $\mathcal Q=\mathcal R=0.1I_3$；另比较 $\mathcal Q=I_3$，$\mathcal R=0.1I_3$。
- 环境 $f_e=K_e(p-p_e)$，$K_e=300I_3$（另试 $100I_3$、$500I_3$），$x$ 向接触位置 $p_e(1)=0.1$ m。

实验：
- OptiTrack 提供位姿；管道 $\varnothing0.76\times1.50$ m；$M_d=mI_3$，$D_d=30I_3$，$K_d=10I_3$，$\mathcal Q=\mathcal R=I_3$。
- 装置倾角 90° 时只考虑 $z$ 向接触：历时 30 s，$p_t(t_0)=[0.918,0,2.398]^{\rm T}$，$p_t(t_f)=[0.918,0,1.998]^{\rm T}$（m）；第 8 次迭代的交互效果最好。
- 倾角 $\delta=30°,45°,60°,75°$ 时同时考虑 $x$、$z$ 向：0–20 s 用上述曲线，20–30 s 任务位置固定，相对接触点在 $x$、$z$ 向偏移 $0.1\cos\delta$ m、$-0.1\sin\delta$ m。
