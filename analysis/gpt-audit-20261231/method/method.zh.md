# II. 方法

## A. 问题描述与接触响应

考虑机器人沿不同路径逐轮扫描同一固定表面的任务。目标是通过调整工具的轴向位置参考，维持恒定接触力 $F^\ast$。粗略几何模型给出各平面位置 $\mathbf x\in\Omega\subset\mathbb R^2$ 的名义轴向位置 $s_0(\mathbf x)$，其中可包含给定的预压量。局部几何偏差和接触刚度未知。

以 $s$ 表示工件坐标系下的实际轴向位置，规定在工作范围内使接触力增大的方向为正。在实测平面位置 $\mathbf x$ 处，相对名义位置的轴向位移为

$$
z=s-s_0(\mathbf x).
$$

在计划位置 $\mathbf x^p$，修正量 $u$ 给出轴向位置参考

$$
s^{\mathrm{ref}}=s_0(\mathbf x^p)+u.
$$

两个位置均采用附录 A 的坐标表示。前方名义路径已知，各位置实际达到的位移则取决于工具对参考的跟踪情况。

网格迭代学习控制（MILC）[Xia23] 分别为每个网格单元更新刚度估计和参考位置。一个单元内的接触因而不会改变相邻单元的参考位置。为了利用这次接触规划后续扫描，我们预测前方各位置在不同轴向位移下的力。每条新观测都用于更新空间响应模型，控制器据此在同一轮扫描内修订尚未提交的参考。

以 $F$ 和 $F^m$ 分别表示实际接触力和测量接触力。设测量噪声为 $\nu_F$，则相应的力误差为

$$
e=F-F^\ast,\qquad
e^{m}=F^{m}-F^\ast=e+\nu_F.
\tag{1}
$$

对于局部弹性接触 [Xia23]，在工作范围内将力误差近似为

$$
f_e(\mathbf x,z)=a(\mathbf x)+k(\mathbf x)z,
\tag{2}
$$

其中，$a$ 为模型在名义位置处给出的力误差，$k$ 为等效接触刚度。例如，若从 $s_c$ 开始接触，令 $h=s_c-s_0$，由弹性关系 $F=k(z-h)$ 得 $a=-kh-F^\ast$。因此，截距同时取决于刚度和起始接触位置相对名义位置的偏移。若两个系数均已知且 $k>0$，达到 $F^\ast$ 所需的位移为

$$
z^\ast(\mathbf x)=-\frac{a(\mathbf x)}{k(\mathbf x)}.
\tag{3}
$$

一次接触只能约束 $a$ 和 $k$ 的一个线性组合。以 $k_0$ 表示名义刚度，从第 $i$ 条观测的实测力误差中减去 $k_0z_i$，得到

$$
\begin{aligned}
\boldsymbol{\theta}(\mathbf{x})
&=
\begin{bmatrix}
a(\mathbf{x})\\
k(\mathbf{x})-k_0
\end{bmatrix},\\
\mathbf h_i&=[1,\ z_i]^{\mathsf T},\\
r_i&=F_i^{m}-F^\ast-k_0z_i\\
&=\mathbf h_i^{\mathsf T}
\boldsymbol{\theta}(\mathbf{x}_i)+\varepsilon_i .
\end{aligned}
\tag{4}
$$

（4）的每一行汇总连续 $B$ 个采样点，仿真中 $B=8$。按（A1）对实测平面位置的均值作坐标变换，并对同一时段的位移和力分别取均值。误差 $\varepsilon_i$ 包括测量噪声和用一个位置代表该时段产生的误差。

当 $z_i=0$ 时，除噪声和聚合误差外，（4）测得的是截距。位移非零时，信号还包含按该位移加权的刚度偏差。相同位置和位移下的重复接触只能约束 $\boldsymbol\theta$ 的一个投影。仅凭该处数据分离两个系数，需要取得不同位移下的观测。

## B. 接触响应的空间表示

为比较前方某位置的候选位移，我们计算力误差的平方期望。由（2）可知，这需要求 $a^2$、$ak$ 和 $k^2$ 的期望。我们对截距和刚度偏差建立联合高斯过程（GP）先验，

$$
\boldsymbol{\theta}(\mathbf{x})
\sim\mathcal{GP}\left(
\mathbf 0,\,
\kappa(\mathbf{x},\mathbf{x}')\mathbf P
\right),
\tag{5}
$$

其中，归一化核 $\kappa$ 描述位置之间的相关性，$\mathbf P\succ0$ 为同一位置处截距与刚度偏差的 $2\times2$ 协方差矩阵。我们给定 $\kappa$，用仿真测力数据离线估计 $\mathbf P$（附录 A）。二者在扫描过程中均固定。

借鉴利用间接观测对场进行条件推断的思想 [Gu23]，我们用（4）中的接触关系更新响应场。给定位置和位移，假设误差 $\varepsilon_i\sim\mathcal N(0,R)$ 相互独立，且与响应场独立，其中 $R>0$。于是，线性观测与查询位置的系数联合服从高斯分布。每条新观测都可用于更新该处系数的均值和协方差。即使局部数据不足以分别辨识两个系数，这些矩也足以计算力误差的平方期望。

直接条件推断通过不断增大的稠密协方差矩阵关联全部历史观测。各区域独立拟合又会丢弃查询区域外的接触信息。因此，我们通过固定空间锚点共享信息，在局部保留其余相关性。

### 1）共享空间响应与局部条件残差

我们将响应场分解为根据锚点得到的预测和残差 [Katzfuss17]，采用部分条件独立（PIC）近似 [Snelson07]，将不同块的残差视为相互独立。

设 $\mathbf U=\{\mathbf u_1,\ldots,\mathbf u_M\}$ 为固定空间锚点集，$\mathbf f\in\mathbb R^{2M}$ 按锚点依次排列每个锚点的两个响应系数。对于位置集合 $\mathbf X,\mathbf Y$，用 $\mathbf K_{XY}$ 表示两两位置间的核值矩阵。锚点响应满足

$$
\mathbf f\sim\mathcal N
\left(\mathbf0,\mathbf K_{UU}\otimes\mathbf P\right),
\tag{6}
$$

其中 $\otimes$ 表示 Kronecker 积。对于 $\mathbf K_{UU}\succ0$，定义

$$
\begin{aligned}
\mathbf w(\mathbf x)
&=\mathbf k_{xU}\mathbf K_{UU}^{-1},\\
\mathbf D_0(\mathbf x)
&=\mathbf w(\mathbf x)\otimes\mathbf I_2,\\
c(\mathbf x,\mathbf x')
&=\kappa(\mathbf x,\mathbf x')
-\mathbf k_{xU}\mathbf K_{UU}^{-1}\mathbf k_{Ux'},
\end{aligned}
\tag{7}
$$

其中，$\mathbf k_{xU}$ 为位置 $\mathbf x$ 与各锚点间核值构成的行向量。

将每一位置分配给最近锚点所在的分块，即 $g(\mathbf x)=\arg\min_j\|\mathbf x-\mathbf u_j\|^2$，等距时取索引最小的锚点。响应场表示为

$$
\boldsymbol{\theta}(\mathbf x)
=
\mathbf D_0(\mathbf x)\mathbf f+
\boldsymbol{\eta}_{g(\mathbf x)}(\mathbf x),
\tag{8}
$$

其中，零均值高斯残差与 $\mathbf f$ 相互独立，其协方差为

$$
\begin{aligned}
&\operatorname{Cov}\left[
\boldsymbol{\eta}_{g}(\mathbf x),
\boldsymbol{\eta}_{g'}(\mathbf x')
\right]\\
&\qquad =
\mathbf1_{\{g=g'\}}c(\mathbf x,\mathbf x')\mathbf P.
\end{aligned}
\tag{9}
$$

在同一块内，残差与共享预测的协方差相加可恢复（5）中的协方差。不同块之间的协方差仅来自公共锚点。模型可在任意坐标处查询，但预测在分块边界处不一定连续。

### 2）接触观测的似然

将块 $g$ 内的 $n_g$ 个接触位置和观测分别记为 $\mathbf X_g$ 和 $\mathbf r_g$。矩阵 $\mathbf H_g\in\mathbb R^{n_g\times2}$ 由相应的行向量 $\mathbf h_i^{\mathsf T}$ 构成。按块内行号定义

$$
\begin{aligned}
\mathbf W_g&=\mathbf K_{gU}\mathbf K_{UU}^{-1},\\
[\mathbf B_g]_{i,:}
&=[\mathbf W_g]_{i,:}\otimes\mathbf h_i^{\mathsf T},
\end{aligned}
\tag{10}
$$

核矩阵中的下标 $g$ 表示 $\mathbf X_g$。矩阵 $\mathbf B_g\in\mathbb R^{n_g\times2M}$ 将锚点响应映射为观测的条件均值。

将（8）代入（4），得到块内观测的似然

$$
\begin{aligned}
\mathbf r_g\mid\mathbf f
&\sim\mathcal N(\mathbf B_g\mathbf f,\mathbf S_g),\\
\mathbf S_g
&=\left(\mathbf K_{gg}-\mathbf W_g\mathbf K_{Ug}\right)
\odot\left(\mathbf H_g\mathbf P\mathbf H_g^{\mathsf T}\right)
+R\mathbf I_{n_g},
\end{aligned}
\tag{11}
$$

其中 $\odot$ 表示 Hadamard 积。对于观测 $i$ 和 $j$，残差协方差 $c(\mathbf x_i,\mathbf x_j)\mathbf P$ 经观测方向 $\mathbf h_i$ 和 $\mathbf h_j$ 投影后进入（11）。

给定观测位置和位移，由（9）可将全部数据 $\mathcal D$ 的似然按块分解为

$$
p(\mathcal D\mid\mathbf f)
=\prod_g p(\mathbf r_g\mid\mathbf f).
\tag{12}
$$

## C. 根据接触观测递推重建响应

### 1）更新共享响应

（12）中各块对锚点响应的信息矩阵 $\mathbf J$ 和信息向量 $\mathbf b_f$ 的贡献可以相加。由（6）得到初值

$$
\mathbf J=\mathbf J_0=\mathbf K_{UU}^{-1}\otimes\mathbf P^{-1},
\qquad \mathbf b_f=\mathbf0.
\tag{13}
$$

每次更新后，锚点响应的协方差和均值由下式给出

$$
\mathbf V_f=\mathbf J^{-1},
\qquad
\mathbf m_f=\mathbf V_f\mathbf b_f.
\tag{14}
$$

同一块内的连续观测共享一个残差过程。为计及其相关性，我们保存 $\mathbf S_g=\mathbf L_g\mathbf L_g^{\mathsf T}$ 的下三角 Cholesky 因子 $\mathbf L_g$ 和白化后的各行

$$
\mathbf A_g
=\mathbf L_g^{-1}
\begin{bmatrix}\mathbf B_g&\mathbf r_g\end{bmatrix}.
\tag{15}
$$

追加观测不会改变（15）的已有行（附录 B）。更新时只需加入新增行 $[\,\mathbf E_n\ \mathbf y_n\,]$ 的贡献，

$$
\begin{aligned}
\mathbf J^+&=\mathbf J+\mathbf E_n^{\mathsf T}\mathbf E_n,\\
\mathbf b_f^+&=\mathbf b_f+\mathbf E_n^{\mathsf T}\mathbf y_n.
\end{aligned}
\tag{16}
$$

我们跨轮保留锚点信息及各块的位置、观测方向、插值权重和分解结果。共享矩阵的维度保持为 $2M\times2M$，各局部因子的规模随所在块的观测数增长。

当锚点、协方差参数、分块归属和观测行固定时，（16）得到的后验与 PIC 模型下的批量条件推断一致（附录 B）。

### 2）局部修正预测响应

在块 $g$ 内的查询位置 $\mathbf x_\ast$，我们用块内测量与锚点预测之间的偏差估计（8）的残差。

令 $\boldsymbol\theta_\ast=\boldsymbol\theta(\mathbf x_\ast)$、$\mathbf D_0=\mathbf D_0(\mathbf x_\ast)$、$\mathbf S_{\ast0}=c(\mathbf x_\ast,\mathbf x_\ast)\mathbf P$。给定 $\mathbf f$，$\mathbf r_g$ 与 $\boldsymbol\theta_\ast$ 的交叉协方差为

$$
\mathbf C_{g\ast}
=
\operatorname{diag}
\left(\mathbf k_{g\ast}-\mathbf W_g\mathbf k_{U\ast}\right)
\mathbf H_g\mathbf P.
\tag{17}
$$

令 $\mathbf G_\ast=\mathbf C_{g\ast}^{\mathsf T}\mathbf S_g^{-1}$，则条件均值为

$$
\begin{aligned}
\mathbb E[\boldsymbol{\theta}_\ast\mid\mathbf f,\mathbf r_g]
={}&\mathbf D_0\mathbf f\\
&+\mathbf G_\ast
(\mathbf r_g-\mathbf B_g\mathbf f).
\end{aligned}
\tag{18}
$$

（18）的均值是 $\mathbf f$ 的仿射函数。其系数和条件协方差分别为

$$
\begin{aligned}
\mathbf D_\ast&=\mathbf D_0-
\mathbf G_\ast\mathbf B_g,\\
\mathbf c_\ast&=\mathbf G_\ast\mathbf r_g,\\
\mathbf S_\ast&=\mathbf S_{\ast0}-
\mathbf G_\ast\mathbf C_{g\ast}.
\end{aligned}
\tag{19}
$$

按（14）对 $\mathbf D_\ast\mathbf f+\mathbf c_\ast$ 取期望，并计入 $\mathbf f$ 的不确定性，得到

$$
\boxed{
\begin{aligned}
\boldsymbol{\mu}_\ast
&=\mathbf D_\ast\mathbf m_f+\mathbf c_\ast,\\
\boldsymbol{\Sigma}_\ast
&=\mathbf S_\ast+
\mathbf D_\ast\mathbf V_f\mathbf D_\ast^{\mathsf T}.
\end{aligned}}
\tag{20}
$$

未访问的块满足 $\mathbf D_\ast=\mathbf D_0$、$\mathbf c_\ast=\mathbf0$、$\mathbf S_\ast=\mathbf S_{\ast0}$。其他块中的接触仍可通过锚点响应的均值和协方差影响（20）。

### 3）新增接触对预测不确定性的影响

固定（4）–（12）的模型及观测位置与位移。用 $\boldsymbol\Sigma_\ast^-$ 和 $\boldsymbol\Sigma_\ast^+$ 表示加入新观测 $\mathbf r_n$ 前后（20）的协方差。给定已有数据，记 $\mathbf r_n$ 的条件协方差为 $\mathbf S_{n\mid o}$，$\boldsymbol\theta_\ast$ 与 $\mathbf r_n$ 的条件交叉协方差为 $\mathbf C_{\ast n\mid o}$。由高斯条件分布得到

$$
\boldsymbol\Sigma_\ast^+
=
\boldsymbol\Sigma_\ast^-
-
\mathbf C_{\ast n\mid o}
\mathbf S_{n\mid o}^{-1}
\mathbf C_{\ast n\mid o}^{\mathsf T}.
\tag{21}
$$

对候选位移 $z$，令 $\mathbf h=[1,z]^{\mathsf T}$。由于 $R>0$ 可得 $\mathbf S_{n\mid o}\succ0$，模型力误差的后验方差减少量为

$$
\begin{aligned}
&\mathbf h^{\mathsf T}
(\boldsymbol\Sigma_\ast^--\boldsymbol\Sigma_\ast^+)
\mathbf h\\
&\qquad =
\left\|
\mathbf S_{n\mid o}^{-1/2}
\mathbf C_{\ast n\mid o}^{\mathsf T}\mathbf h
\right\|^2\geq0 .
\end{aligned}
\tag{22}
$$

当且仅当 $\mathbf C_{\ast n\mid o}^{\mathsf T}\mathbf h\ne\mathbf0$ 时，方差严格减小。特别地，另一块中的接触可通过共享锚点降低力预测的不确定性。

## D. 由响应后验矩生成滚动时域参考

### 1）给定位移下的力误差风险

在计划位置，由（2）和未经调整的后验（20）得到力误差的平方期望

$$
\begin{aligned}
\mathcal R(z)
&=\mathbb E[(a+kz)^2\mid\mathcal D]\\
&=\mathbb E[k^2\mid\mathcal D]z^2
+2\mathbb E[ak\mid\mathcal D]z
+\mathbb E[a^2\mid\mathcal D].
\end{aligned}
\tag{23}
$$

刚度方差进入二次项，截距与刚度的协方差进入一次项。截距方差只影响常数项。

为生成参考，将预测刚度均值限制在给定的正值区间内。令 $\boldsymbol\mu=[\mu_a,\mu_{\delta k}]^{\mathsf T}$，用 $\sigma_{aa},\sigma_{ak},\sigma_{kk}$ 表示（20）中 $\boldsymbol\Sigma$ 的元素。调整后的均值为

$$
\begin{aligned}
\bar k&=k_0+
\operatorname{clip}(\mu_{\delta k},-\Delta k,\Delta k),\\
\bar a&=\mu_a+
\frac{\sigma_{ak}}{\max(\epsilon_v,\sigma_{kk})}
(\bar k-k_0-\mu_{\delta k}),
\end{aligned}
\tag{24}
$$

其中 $0<\Delta k<k_0$，$\epsilon_v>0$ 防止分母过小。当 $\sigma_{kk}\ge\epsilon_v$ 时，截距调整遵循截距对刚度的线性回归关系。保留（20）的协方差，调整后的均值仅用于生成参考。

利用调整后的矩，控制器计算二次型准则

$$
\begin{aligned}
\widetilde{\mathcal R}(z)&=qz^2+2bz+\bar a^2+\sigma_{aa},\\
q&=\bar k^2+\sigma_{kk},\\
b&=\bar a\bar k+\sigma_{ak}.
\end{aligned}
\tag{25}
$$

刚度投影未起作用时，该准则与（23）一致。由于 $q>0$，不考虑执行约束时，使该准则最小的轴向位移为

$$
z^{\mathrm{stat}}=-\frac{b}{q}.
\tag{26}
$$

没有不确定性且投影未起作用时，（26）退化为（3）的理想位移。

### 2）沿已知名义路径生成参考修正量

令 $u=z^{\mathrm{stat}}$ 通常不能使工具达到（26）的位移。工具对参考的响应存在延迟，且接下来的若干指令已经提交。因此，我们在滚动时域内优化仍可修改的修正量。

控制器跨轮保留响应场，每轮开始时将修正量缓冲区清零。仿真轴向伺服模型每轮从零位移开始。每轮共 $N$ 个采样点，按每组 $B$ 个采样点完整分组。在 $t=0,B,\ldots,N-B$ 时刻，控制器仅使用 $t$ 之前已完成的观测。给定已提交的前 $L_p$ 个采样点指令和最大预测时域 $N_h$，首个可修改的索引和窗口长度分别为

$$
a_t=t+L_p,\qquad
n_t=\min(N-a_t,N_h).
\tag{27}
$$

保留 $t,\ldots,a_t-1$ 的缓冲值。在各名义位置 $\mathbf x^p_{a_t+j-1}$ 处，按（20）及（24）–（25）计算 $q_j,b_j$，其中 $j=1,\ldots,n_t$。接近每轮末尾时窗口缩短。

为使新参考修正量与最后一个已提交指令 $c_0=u_{a_t-1}$ 衔接，以间隔 $B$ 个采样周期的 $K_t=\lceil n_t/B\rceil$ 个新结点参数化修正轨迹。令 $\mathbf c=[c_1,\ldots,c_{K_t}]^{\mathsf T}$，定义插值矩阵为

$$
\begin{aligned}
\Psi_{j\ell}
&=\max\{1-|j/B-\ell|,0\},\\
\boldsymbol\Psi&=[\,\mathbf p\ \mathbf P_u\,],\\
\mathbf u&=\mathbf p c_0+\mathbf P_u\mathbf c,
\end{aligned}
\tag{28}
$$

其中 $j=1,\ldots,n_t$，$\ell=0,\ldots,K_t$。$\mathbf u$ 的第 $j$ 个元素是在 $a_t+j-1$ 时刻的候选轴向参考修正量。

### 3）候选参考下的预测位移

预测初值取最近一次采样的位移，$t>0$ 时令 $\zeta_0=z_{t-1}$，每轮开始时取零。为计及假定的 $\delta=2$ 个采样周期延迟，在两条已提交但尚未执行的修正量之前，再计入至多两条已施加的修正量。对于有序队列

$$
\mathcal Q_t=
\left(u_{\max(t-2,0)},\ldots,u_{a_t-1}\right),
$$

采用递推关系

$$
\zeta_{\ell+1}
=d\zeta_\ell+(1-d)\mathcal Q_t[\ell],
\qquad
d=\exp(-T_s/\tau),
\tag{29}
$$

其中 $T_s$ 为名义采样周期，$\tau$ 为假定时间常数。递推到最后一个已提交的修正量为止，所得位移记为 $\zeta_t^q$。

在整个窗口内固定 $\zeta_t^q$。对于 $[\mathbf u]_j$，用下列有效位移评价 $\delta$ 个采样周期后对应位置的力误差风险，

$$
\widehat z_{j+\delta\mid t}
=(1-\alpha)\zeta_t^q+\alpha[\mathbf u]_j,
\qquad j=1,\ldots,n_t-\delta.
\tag{30}
$$

我们用启发式取值 $\alpha=1/2$ 表示部分响应。该比例是规划中使用的固定增益，与（29）的单步增益 $1-d$ 无关。这个近似忽略了 $s_0(\mathbf x^p)$ 变化引起的跟踪误差。响应比例和延迟均未经实机轴向驱动系统标定。

考虑不受约束的单个修正量 $u$，暂不考虑插值和光滑惩罚。在延迟后对应的位置最小化（25），得到 $(\zeta_t^q+u)/2=z^{\mathrm{stat}}$，即 $u^\ast=2z^{\mathrm{stat}}-\zeta_t^q$。因此，静态目标恰好位于 $\zeta_t^q$ 与指令的中点。为补偿所假定的部分响应，指令相对 $\zeta_t^q$ 的变化量加倍，可能触发执行限幅。

在完整窗口内，各修正量通过结点相互耦合。将（28）代入（30），得

$$
\begin{aligned}
\widehat{\mathbf z}&=\mathbf A\mathbf c+\mathbf v,\\
\mathbf A&=\alpha\mathbf P_u^{(r)},\\
\mathbf v&=(1-\alpha)\zeta_t^q\mathbf1+
\alpha\mathbf p^{(r)}c_0,
\end{aligned}
\tag{31}
$$

其中 $(r)$ 表示选取前 $n_t-\delta$ 行，与窗口内第 $\delta+1,\ldots,n_t$ 个位置的风险配对。规划时前 $\delta$ 项风险已不受新指令影响，最后 $\delta$ 个修正量在该窗口内没有直接对应的风险项。

### 4）参考优化与执行

令 $\mathbf Q=\operatorname{diag}(q_{\delta+1},\ldots,q_{n_t})$、$\mathbf b=[b_{\delta+1},\ldots,b_{n_t}]^{\mathsf T}$。定义一阶差分矩阵 $[\,\mathbf d_0\ \mathbf D\,]$，使得

$$
\mathbf D\mathbf c+\mathbf d_0c_0
=
[c_1-c_0,\ldots,c_{K_t}-c_{K_t-1}]^{\mathsf T}.
$$

为计及预测力误差并抑制参考结点间的突变，求解

$$
\begin{aligned}
\min_{\mathbf c}\quad
\mathcal J_t(\mathbf c)
={}&(\mathbf A\mathbf c+\mathbf v)^{\mathsf T}
\mathbf Q(\mathbf A\mathbf c+\mathbf v)\\
&+2\mathbf b^{\mathsf T}(\mathbf A\mathbf c+\mathbf v)\\
&+\lambda\|\mathbf D\mathbf c+\mathbf d_0c_0\|^2,
\end{aligned}
\tag{32}
$$

其中 $\lambda>0$。前两项由（25）的调整后风险得到，已省去与决策变量无关的项。最优解满足

$$
\begin{aligned}
\mathbf M_t
&=\mathbf A^{\mathsf T}\mathbf Q\mathbf A+
\lambda\mathbf D^{\mathsf T}\mathbf D,\\
\mathbf M_t\mathbf c^\ast
&=-\mathbf A^{\mathsf T}(\mathbf b+\mathbf Q\mathbf v)
-\lambda\mathbf D^{\mathsf T}\mathbf d_0c_0 .
\end{aligned}
\tag{33}
$$

固定 $c_0$ 时，矩阵 $\mathbf D$ 列满秩。由于 $\mathbf Q\succeq0$，对任意非零向量 $\mathbf y\in\mathbb R^{K_t}$，均有

$$
\mathbf y^{\mathsf T}\mathbf M_t\mathbf y
=
\|\mathbf Q^{1/2}\mathbf A\mathbf y\|^2+
\lambda\|\mathbf D\mathbf y\|^2>0.
\tag{34}
$$

因此，给定响应预测与执行近似时，（32）存在唯一最优解。相应的参考修正序列为

$$
\boxed{\mathbf u^\ast=\mathbf p c_0+\mathbf P_u\mathbf c^\ast.}
\tag{35}
$$

控制器将（35）写入缓冲区的 $a_t,\ldots,a_t+n_t-1$ 项。从 $t$ 到 $t+B-1$，执行层逐点将缓冲中的修正量裁剪至幅值限制和速率限制所允许区间的交集。相对上一次已施加修正量（初值为零）的最大允许变化量等于速率上限乘以实际采样间隔。实际施加的修正量写回原缓冲位置，并驱动仿真伺服模型。

这 $B$ 个采样点的位置和力测量按（A1）和（4）生成一条观测。经（16）更新响应场后，控制器可修订前一计划与下一窗口中尚未提交部分重叠的指令。

（22）的方差缩减针对未经调整的高斯后验。（34）的唯一性结论仅针对施加执行限幅前的单次优化。二者均不能证明闭环力误差收敛。

---

# 附录 A. 空间坐标、协方差函数与先验参数

## A. 观测聚合与坐标转换

令 $\mathcal I_i$ 为第 $i$ 条观测所对应的连续 $B$ 个主机采样点。用 $\mathbf p_\ell^{m}$ 和 $s_\ell^{m}$ 分别表示工件坐标系下测得的平面位置和轴向位置，单位均为毫米。每次采样时，以实测平面位置对应的名义轴向位置为基准计算轴向位移。输入（4）的观测为

$$
\begin{aligned}
\mathbf x_i
&=\mathcal T\left(
B^{-1}\sum_{\ell\in\mathcal I_i}\mathbf p_\ell^{m}
\right),\\
z_i
&=B^{-1}\sum_{\ell\in\mathcal I_i}z_\ell,\\
z_\ell
&=s_\ell^{m}-s_0\!\left(\mathcal T(\mathbf p_\ell^{m})\right),\\
F_i^{m}
&=B^{-1}\sum_{\ell\in\mathcal I_i}F_\ell^{m}.
\end{aligned}
\tag{A1}
$$

仿真中，$z_\ell$ 直接取自修正量伺服代理模型的输出。对实测位置及名义路径使用相同的空间变换

$$
\mathcal T(\mathbf p)
=
\left(
\frac{\mathbf p}{0.96}
+
\begin{bmatrix}200\\125\end{bmatrix}
\right)
\odot
\begin{bmatrix}108/400\\72/250\end{bmatrix}.
\tag{A2}
$$

（A1）用代表位置处的一次测量近似短时间区间内的响应。

（6）中的 40 个锚点为

$$
\mathbf u_{ij}=
\begin{bmatrix}
108(50i+25)/400\\
72(50j+25)/250
\end{bmatrix},
\quad
\begin{aligned}
&i=0,\ldots,7,\\
&j=0,\ldots,4.
\end{aligned}
\tag{A3}
$$

锚点固定，与遍历顺序无关。编号先沿第一坐标递增，再沿第二坐标递增。

## B. 空间协方差函数

给定的协方差函数由四个空间核和八个方向谱核组成。令 $\Delta\mathbf x=\mathbf x-\mathbf x'$，$\mathbf L=[108,72]^{\mathsf T}$。前三个核为

$$
\kappa_j^{G}(\Delta\mathbf x)
=
\exp\left(-\frac{\|\Delta\mathbf x\|^2}{2\ell_j^2}\right),
\quad j=1,2,3.
\tag{A4}
$$

第四个核为

$$
\kappa_4^{G}(\Delta\mathbf x)
=
\exp\left[
-\frac{1}{2\ell_4^2}
\sum_{d=1}^{2}
\left(
\frac{L_d}{\pi}
\sin\frac{\pi\Delta x_d}{L_d}
\right)^2
\right].
\tag{A5}
$$

方向核由下列频率集合构造

$$
\begin{aligned}
\mathcal W=\{\mathbf0\}\cup
\bigg\{2\pi
\begin{bmatrix}
m/L_1\\n/L_2
\end{bmatrix}
:\ &0\le m\le10,\ -7\le n\le7,\\
&m>0\ \text{or}\ n>0\bigg\},
\end{aligned}
\tag{A6}
$$

其中，$m,n$ 为整数。对于方向 $\varphi_j=j\pi/8$，$j=0,\ldots,7$，定义

$$
\widetilde{\boldsymbol\omega}_j=
\begin{bmatrix}
\cos\varphi_j&\sin\varphi_j\\
-\sin\varphi_j&\cos\varphi_j
\end{bmatrix}\boldsymbol\omega .
$$

谱权重和相应的核为

$$
\begin{aligned}
s_j(\boldsymbol\omega)
&=\exp\left[
-\frac12\left(
\ell_\parallel^2\widetilde\omega_{j,1}^2+
\ell_\perp^2\widetilde\omega_{j,2}^2
\right)\right],\\
\pi_j(\boldsymbol\omega)
&=\frac{s_j(\boldsymbol\omega)}
{\sum_{\boldsymbol\nu\in\mathcal W}s_j(\boldsymbol\nu)},\\
\kappa_j^S(\Delta\mathbf x)
&=\sum_{\boldsymbol\omega\in\mathcal W}
\pi_j(\boldsymbol\omega)
\cos(\boldsymbol\omega^{\mathsf T}\Delta\mathbf x).
\end{aligned}
\tag{A7}
$$

（5）中的归一化空间协方差函数为

$$
\kappa(\mathbf x,\mathbf x')=
\frac{
\displaystyle\sum_{j=1}^4\kappa_j^G(\Delta\mathbf x)
+\displaystyle\sum_{j=0}^7\kappa_j^S(\Delta\mathbf x)
+\rho\mathbf1_{\{\mathbf x=\mathbf x'\}}
}{12+\rho}.
\tag{A8}
$$

最后一项表示位置特有的协方差分量，在坐标完全相同的重复观测间共享。独立观测噪声由（11）另行计入。归一化后有 $\kappa(\mathbf x,\mathbf x)=1$。

## C. 响应系数的先验协方差

利用离线仿真测力数据估计协方差 $\mathbf P$。在每个采样位置，相对名义位置取两个轴向位移 $0$ 和 $\Delta z$。记相应的带噪力误差为 $Y_0$ 和 $Y_\Delta$，定义

$$
A_o=Y_0,\qquad
B_o=\frac{Y_\Delta-Y_0}{\Delta z}-k_0.
$$

假设两个位置处的测量噪声独立，方差均为 $\sigma_{\rm off}^2$，得到经噪声修正的二阶矩

$$
\begin{aligned}
P_{aa}&=\overline{A_o^2}-\sigma_{\rm off}^2,\\
P_{ak}&=\overline{A_o B_o}
+\frac{\sigma_{\rm off}^2}{\Delta z},\\
P_{kk}&=\overline{B_o^2}
-\frac{2\sigma_{\rm off}^2}{\Delta z^2},
\end{aligned}
\tag{A9}
$$

其中，上横线表示对离线测量求平均。（5）的零均值先验所用协方差为

$$
\mathbf P=
\begin{bmatrix}
0.9479228791&0.3034855287\\
0.3034855287&0.1719820094
\end{bmatrix}.
\tag{A10}
$$

$P_{aa},P_{ak},P_{kk}$ 的单位依次为 $\mathrm N^2$、$\mathrm N^2/\mathrm{mm}$、$\mathrm N^2/\mathrm{mm}^2$。离线测量为在线推断提供先验，不能据此视为已对待扫描表面进行了标定。

## D. 当前实现的参数

| 物理量或参数 | 符号 | 数值 |
|---|---|---:|
| 目标接触力 | $F^\ast$ | $5\ \mathrm N$ |
| 名义刚度 | $k_0$ | $2\ \mathrm{N/mm}$ |
| 刚度偏差投影界 | $\Delta k$ | $0.8\ \mathrm{N/mm}$ |
| 锚点数 | $M$ | 40 |
| 空间核尺度 | $(\ell_1,\ell_2,\ell_3,\ell_4)$ | $(6,12,17,12)$ |
| 方向核尺度 | $(\ell_\parallel,\ell_\perp)$ | $(24,6.6)$ |
| 位置特有协方差权重 | $\rho$ | 0.457 |
| 离线两次探测的位移差 | $\Delta z$ | $0.8\ \mathrm{mm}$ |
| 离线测量噪声标准差 | $\sigma_{\rm off}$ | $0.055\ \mathrm N$ |
| 假定观测噪声方差 | $R$ | $0.055^2\ \mathrm N^2$ |
| 方差下限 | $\epsilon_v$ | $10^{-12}\ (\mathrm{N/mm})^2$ |
| 名义采样周期 | $T_s$ | $20\ \mathrm{ms}$ |
| 每次更新的采样点数及结点间隔 | $B$ | 8 |
| 已提交前缀长度 | $L_p$ | 2 个采样点 |
| 最大预测时域 | $N_h$ | 48 个采样点 |
| 队列传播时间常数 | $\tau$ | $0.4035\ \mathrm s$ |
| 响应比例 | $\alpha$ | 0.5 |
| 预测对齐延迟 | $\delta$ | 2 个采样点 |
| 结点增量权重 | $\lambda$ | $4\ \mathrm N^2/\mathrm{mm}^2$ |

空间核尺度采用（A2）中变换后的坐标。假定观测方差为学习模型的参数。传播时间常数借用横向轴已有的伺服辨识结果。该常数对轴向参考修正量和沿名义轨迹的完整轴向运动是否适用，仍需验证。

---

# 附录 B. 条件似然的增量更新

考虑已有条件协方差为 $\mathbf S_o=\mathbf L_o\mathbf L_o^{\mathsf T}$ 的一个分块。令 $\mathbf S_n$ 表示新观测的条件协方差，$\mathbf C_{on}$ 表示已有观测与新观测的交叉协方差，二者均由（11）计算。扩充后的协方差为

$$
\mathbf S_+=
\begin{bmatrix}
\mathbf S_o&\mathbf C_{on}\\
\mathbf C_{on}^{\mathsf T}&\mathbf S_n
\end{bmatrix}.
\tag{B1}
$$

定义

$$
\begin{aligned}
\mathbf T&=\mathbf L_o^{-1}\mathbf C_{on},\\
\mathbf L_n&=\operatorname{chol}
(\mathbf S_n-\mathbf T^{\mathsf T}\mathbf T).
\end{aligned}
\tag{B2}
$$

令 $\mathbf E_o=\mathbf L_o^{-1}\mathbf B_o$，$\mathbf y_o=\mathbf L_o^{-1}\mathbf r_o$。扩充后的 Cholesky 因子与新增白化行分别为

$$
\begin{aligned}
\mathbf L_+
&=
\begin{bmatrix}
\mathbf L_o&\mathbf0\\
\mathbf T^{\mathsf T}&\mathbf L_n
\end{bmatrix},\\
\mathbf E_n
&=\mathbf L_n^{-1}
(\mathbf B_n-\mathbf T^{\mathsf T}\mathbf E_o),\\
\mathbf y_n
&=\mathbf L_n^{-1}
(\mathbf r_n-\mathbf T^{\mathsf T}\mathbf y_o).
\end{aligned}
\tag{B3}
$$

对于空分块，略去涉及已有观测的各项。由分块前代得到

$$
\mathbf L_+^{-1}
\begin{bmatrix}
\mathbf B_o&\mathbf r_o\\
\mathbf B_n&\mathbf r_n
\end{bmatrix}
=
\begin{bmatrix}
\mathbf E_o&\mathbf y_o\\
\mathbf E_n&\mathbf y_n
\end{bmatrix}.
\tag{B4}
$$

记 $\mathbf B_+=[\,\mathbf B_o^{\mathsf T}\ \mathbf B_n^{\mathsf T}\,]^{\mathsf T}$，$\mathbf r_+=[\,\mathbf r_o^{\mathsf T}\ \mathbf r_n^{\mathsf T}\,]^{\mathsf T}$，则有

$$
\begin{aligned}
\mathbf B_+^{\mathsf T}\mathbf S_+^{-1}\mathbf B_+
&=\mathbf E_o^{\mathsf T}\mathbf E_o+
\mathbf E_n^{\mathsf T}\mathbf E_n,\\
\mathbf B_+^{\mathsf T}\mathbf S_+^{-1}\mathbf r_+
&=\mathbf E_o^{\mathsf T}\mathbf y_o+
\mathbf E_n^{\mathsf T}\mathbf y_n .
\end{aligned}
\tag{B5}
$$

由（6）和（12）得到 PIC 模型下批量计算的信息矩阵和向量，

$$
\begin{aligned}
\mathbf J
&=\mathbf J_0+
\sum_g\mathbf B_g^{\mathsf T}
\mathbf S_g^{-1}\mathbf B_g,\\
\mathbf b_f
&=\sum_g\mathbf B_g^{\mathsf T}
\mathbf S_g^{-1}\mathbf r_g.
\end{aligned}
\tag{B6}
$$

（B5）两个等式中的第一项已计入先前数据对应的（B6）。因此，仅加入各自的第二项即得到（16），再按（14）计算所得后验矩与批量计算一致。

---

# 参考文献

**[Xia23]** J. Xia, K. N. D. Widanage, R. Zhang, R. Parween, H. Godaba, N. Herzig, R. P. Glovnea, D. Huang, and Y. Li, “[Human-Robot Collaboration for Unknown Flexible Surface Exploration and Treatment Based on Mesh Iterative Learning Control](https://doi.org/10.1109/IROS55552.2023.10341612),” in *Proc. IEEE/RSJ Int. Conf. Intell. Robots Syst. (IROS)*, 2023, pp. 7923–7930.

**[Gu23]** J. Gu, K.-C. Wang, and S. Yeung, “[Generalizable Neural Fields as Partially Observed Neural Processes](https://openaccess.thecvf.com/content/ICCV2023/papers/Gu_Generalizable_Neural_Fields_as_Partially_Observed_Neural_Processes_ICCV_2023_paper.pdf),” in *Proc. IEEE/CVF Int. Conf. Comput. Vis. (ICCV)*, 2023.

**[Katzfuss17]** M. Katzfuss, “[A Multi-Resolution Approximation for Massive Spatial Datasets](https://doi.org/10.1080/01621459.2015.1123632),” *J. Amer. Stat. Assoc.*, vol. 112, no. 517, pp. 201–214, 2017.

**[Snelson07]** E. Snelson and Z. Ghahramani, “[Local and Global Sparse Gaussian Process Approximations](https://proceedings.mlr.press/v2/snelson07a.html),” in *Proc. 11th Int. Conf. Artif. Intell. Statist. (AISTATS)*, vol. 2, 2007, pp. 524–531.
