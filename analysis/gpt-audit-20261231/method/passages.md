# 重点段落对读

整段改写按原段与候选并列，科学依据与取舍见 [审计](README.md)，公式见完整双语稿。原 D 的轴向标定边界保留在附录 A-D，初值前移至（27）前。

## A 任务与总览

**原文**

The objective is to generate the reference correction $u$ that maintains a desired contact force $F^\ast$ as the robot traverses the surface along different paths. In mesh iterative learning control [Xia23], the stiffness estimate and reference position are updated separately for each grid cell. We formulate spatial iterative learning as the reconstruction of a continuous-coordinate response field. Each contact measurement constrains the local response through the contact equation. These constraints recursively update the shared spatial response and its local conditional residuals. The controller then evaluates the predicted force error along the nominal path to revise the reference corrections over a rolling horizon.

目标是生成参考修正量，使机器人沿不同路径遍历表面时维持期望接触力。网格迭代学习分别更新每个网格中的刚度估计和参考位置。我们将空间迭代学习表述为重建连续坐标响应场。每次接触测量通过接触方程约束局部响应。这些约束递推更新共享空间响应及其局部条件残差。随后，控制器沿名义路径评价预测的力误差，在滚动时域中修订参考修正量。

**候选**

A correction learned for one grid cell [Xia23] does not specify how the force varies with displacement at a neighboring location. We therefore learn the force response as a function of both location and displacement. Each completed contact observation updates the response field. The controller uses the updated field to evaluate candidate displacements along the nominal path and revise the uncommitted corrections within the same pass.

在某一网格中学得的修正量 [Xia23] 无法给出相邻位置的力随位移变化的关系。因此，我们学习力响应与位置、位移的函数关系。每得到一条完整接触观测，就更新响应场。控制器利用更新后的场评价沿名义路径的候选位移，并在同一轮内修订尚未承诺的参考修正量。

## A (3) 后

**原文**

A single force measurement at a given axial displacement cannot determine both coefficients in (2). It does, however, constrain their joint values. This observation allows the robot to update its estimate of the contact response before the two coefficients can be identified separately.

在给定位移下，一次力测量无法确定（2）中的两个系数。但它确实对二者的联合取值构成约束。这使机器人能在分别辨识两个系数之前更新接触响应估计。

**候选**

A single force measurement cannot determine both coefficients in (3). It does constrain their linear combination at the measured displacement.

一次测力无法确定（3）中的两个系数，但能约束它们在实测位移下的线性组合。

## B (10) 后

**原文**

where $\mathbf B_g\in\mathbb R^{n_g\times2M}$ maps the anchor responses to the measured quantities.

其中，$\mathbf B_g\in\mathbb R^{n_g\times2M}$ 将锚点响应映射为测量量。

**候选**

where the subscript $g$ denotes $\mathbf X_g$ in kernel matrices. The matrix $\mathbf B_g\in\mathbb R^{n_g\times2M}$ maps the anchor responses to the conditional observation means.

核矩阵中的下标 $g$ 表示 $\mathbf X_g$。矩阵 $\mathbf B_g\in\mathbb R^{n_g\times2M}$ 将锚点响应映射为观测的条件均值。

## C (16) 前

**原文**

Let $[\,\mathbf E_n\ \mathbf y_n\,]$ denote the new rows of (15) obtained by extending the existing factor, as detailed in Appendix B. The update is

令 $[\,\mathbf E_n\ \mathbf y_n\,]$ 表示扩展已有因子后得到的（15）中的新增行，详见附录 B。更新为下式。

**候选**

Appending observations to the block leaves the old rows of (15) unchanged (Appendix B). Let $[\,\mathbf E_n\ \mathbf y_n\,]$ denote the appended rows. Starting from $(\mathbf J_0,\mathbf0)$, we update (13) by

向块中追加观测时，（15）的已有各行保持不变（附录 B）。以 $[\,\mathbf E_n\ \mathbf y_n\,]$ 表示新增行。以 $(\mathbf J_0,\mathbf0)$ 为初值，按下式更新（13）

## C (20) 后

**原文**

When the query block has not been visited, the local correction terms vanish, and the prediction is obtained from the anchor posterior and the prior conditional covariance. Upon subsequent visits, new measurements also correct the local residual. The conditional distribution in (18) uses the same likelihood as (13) without counting the block observations twice.

查询分块未访问时，局部修正项消失，预测来自锚点后验和先验条件协方差。随后复访时，新观测也修正局部残差。（18）的条件分布使用与（13）相同的似然，没有重复计算块内观测。

**候选**

In an unvisited block, $\mathbf D_\ast=\mathbf D_0$, $\mathbf c_\ast=\mathbf0$, and $\mathbf S_\ast=\mathbf S_{\ast0}$. Observations elsewhere can still change the prediction through $\mathbf m_f$ and $\mathbf V_f$. Once the block is visited, (18) also corrects the local residual conditional on the same anchors.

在尚未访问的块中，$\mathbf D_\ast=\mathbf D_0$、$\mathbf c_\ast=\mathbf0$、$\mathbf S_\ast=\mathbf S_{\ast0}$。其他位置的观测仍可通过 $\mathbf m_f$ 和 $\mathbf V_f$ 改变预测。该块获得观测后，（18）还在给定同一组锚点响应的条件下修正局部残差。

## C (22) 后

**原文**

This result concerns the unadjusted Gaussian posterior. Repeated measurements at the same location and axial displacement constrain only one linear combination of the two response coefficients. Separate identification of the local intercept and stiffness requires sufficient variation in the axial displacement at that location.

该结果针对未经调整的高斯后验。在同一位置以相同轴向位移反复测量，只能约束两个响应系数的一个线性组合。分别辨识局部截距和刚度要求该位置的轴向位移有充分变化。

**候选**

This result concerns the unadjusted posterior. Repeated measurements at the same location and displacement constrain only one linear combination in (4). Estimating both coefficients from measurements at that location alone requires variation in the axial displacement.

上述结果针对未经调整的后验。在相同位置、相同位移下重复测量只能约束（4）中的一个线性组合。仅凭该位置的测量分别估计两个系数，需要改变轴向位移。

## D (23) 后

**原文**

This criterion accounts for both the predicted force error and the uncertainty of the response coefficients.

这一准则同时计及预测的力误差和响应系数的不确定性。

**候选**

The coefficient of $z^2$ includes the stiffness variance, and the coefficient of $2z$ includes the covariance between the intercept and stiffness. Both can therefore affect the choice of displacement.

二次项系数包含刚度方差，$2z$ 的系数包含截距与刚度的协方差。因此，二者都可能影响位移的选择。

## D (27) 前

**原文**

Let $t$ be the current sampling instant, $N$ the number of samples in the current pass, $L_p$ the length of the committed command prefix, and $N_h$ the maximum prediction horizon. Using zero-based time indices, define

以 t 表示当前采样时刻，N 表示本轮的采样点数，L_p 表示已承诺的指令前缀长度，N_h 表示最大预测时域。用从零开始的时间索引定义以下各量。

**候选**

The controller retains the learned field across passes and clears the correction buffer at the start of each pass. In simulation, the axial servo proxy also starts each pass at zero displacement. For a pass of $N$ samples, the controller updates the buffer at $t=0,B,\ldots,N-B$ using only observations completed before $t$. Let $L_p$ denote the committed prefix length and $N_h$ the maximum horizon. The first revisable index and the number of planned samples are

控制器跨轮保留已学响应场，每轮开始时将修正量缓冲区清零。仿真中，轴向伺服代理模型每轮也从零位移开始。每轮共 $N$ 个采样点，控制器在 $t=0,B,\ldots,N-B$ 时刻仅用 $t$ 之前已完成的观测更新缓冲区。记 $L_p$ 为已承诺的前缀长度，$N_h$ 为最大预测时域。首个可修改的索引和规划采样点数分别为

## D (30) 后

**原文**

We use a fixed response fraction $\alpha=0.5$ and a two-sample alignment delay $\delta=2$. The propagated displacement $\zeta_t^q$ is held fixed when evaluating the candidate corrections within the window. This approximation describes the response to the correction $u$ relative to the nominal trajectory. It has not been independently calibrated for the force control axis and does not account for tracking errors induced by changes in $s_0(\mathbf x^p)$.

采用固定响应比例 0.5 和两个采样点的对齐延迟。在窗口内评价候选修正量时，传播后的位移保持不变。这一近似描述相对名义轨迹的修正响应，尚未在力控轴上独立标定，也不考虑由名义轨迹变化引起的跟踪误差。

**候选**

With $\alpha=0.5$ and $\delta=2$, each prediction lies halfway between the same propagated displacement and the corresponding candidate correction. The recursion in (29) stops at the end of the known queue. This approximation concerns motion relative to the nominal trajectory and omits tracking errors due to variations in $s_0(\mathbf x^p)$.

取 $\alpha=0.5$、$\delta=2$ 时，每个预测值均取同一个传播终值与相应候选修正量的中点。（29）的递推在已知队列末端停止。该近似描述相对名义轨迹的运动，忽略 $s_0(\mathbf x^p)$ 变化引起的跟踪误差。

## D (35) 后

**原文**

The controller replaces only the corrections in the uncommitted window with (35). Limits on the correction magnitude and rate are applied separately during execution. At each nominal location $\mathbf x^p$, the corresponding axial position reference is obtained by adding the correction to $s_0(\mathbf x^p)$. After the next group of $B$ samples has been collected, the measured planar positions, axial displacements, and forces are incorporated through (4) and (16). The updated field is then queried along the remaining nominal path, and (32) is solved again. At the beginning of a new pass, the controller retains the learned field and initializes the correction sequence for that pass.

控制器只用（35）替换未承诺窗口中的修正量。幅值与速率限制在执行时另行施加。在各名义位置，将修正量加到名义位置即可得到相应的轴向位置参考。收集下一组 B 个采样后，按（4）和（16）纳入实测平面位置、轴向位移和力。随后沿剩余的名义路径查询更新后的场，重新求解（32）。新一轮开始时，控制器保留所学的场并初始化该轮的修正序列。

**候选**

The controller writes (35) to buffer entries $a_t,\ldots,a_t+n_t-1$. For samples $t,\ldots,t+B-1$, the execution layer limits the magnitude and rate of the buffered corrections. Only these corrections drive the simulated servo. The $B$ position and force measurements yield one observation through (A1) and (4). After updating the field by (16), the controller can revise the part of the previous plan that overlaps the next uncommitted window.

控制器将（35）写入缓冲区的 $a_t,\ldots,a_t+n_t-1$ 项。对于 $t,\ldots,t+B-1$ 的采样指令，执行层限制缓冲中修正量的幅值和变化率。仿真伺服模型仅以限幅后的修正量为输入。由所得的 $B$ 组位置和力测量按（A1）和（4）生成一条观测。经（16）更新响应场后，控制器可修订前一计划与下一未承诺窗口重叠的部分。
