# 负责人独立复核记录

固定基准 `0af9f4506aca2fdbe87ceb2c09186ecdb344efdc`。两个新的试写对话仅接收事实与指南路径；自报未识别论文、未事先接触答案。装配试写独立检出七维位姿与六维力旋量维数、惯量正定性、实际加速度关系、折扣约定；空中接触试写独立检出代价下降不等于向正最小值收敛、差分符号、最终有界不等于渐近收敛等问题。这是基准指南在这两题科学正确性方面的正面证据，不是语言质量或全量封存验收。保留基准指南。

两个新开的终审对话交换 A/B 顺序，均选 `5216abd`，均未判整体达标，共同发现半响应近似解释缺口；据此开展第 3 轮改稿。以下为实际输出，未编辑。第 3 轮候选另行检查。


## 无提示基准试写 1：装配控制

# Method｜方法

## A. Problem Formulation and Control Architecture  
## A. 问题描述与控制架构

Consider the assembly of two mating parts with one or two \(n\)-degree-of-freedom serial manipulators. In single-arm assembly, the manipulator carries one part toward its counterpart in the environment. In dual-arm assembly, each manipulator holds one of the two parts. The initial joint positions and part positions vary within prescribed ranges. The objective is to align and insert the parts while limiting the contact force as the initial positions, part geometries, and assembly clearances vary.

考虑由一台或两台 \(n\) 自由度串联机械臂完成两个配合零件的装配。单臂装配时，机械臂携带一个零件向环境中的配合件运动。双臂装配时，两台机械臂各持一个零件。关节初始位置和零件初始位置在预定范围内变化。控制目标是在初始位置、零件几何形状和装配间隙变化的情况下，实现零件的对准与插入，同时限制接触力。

Each manipulator is equipped with an eye-in-hand RGB camera and a six-axis wrist force–torque sensor. At decision step \(t\), the available measurements comprise the image \(\boldsymbol o_t\), the contact force \(\boldsymbol F_{xyz}\) and moment \(\boldsymbol\tau_{xyz}\), the joint position and velocity \(\boldsymbol q_t,\dot{\boldsymbol q}_t\), and the end-effector pose and velocity \(\boldsymbol x_t,\dot{\boldsymbol x}_t\). A goal image \(\boldsymbol o^*\) of the completed assembly is given for each camera. The contact transition probabilities and the stiffness and damping required at different stages of assembly are unknown. Moreover, accurate kinematic and dynamic parameters of the manipulators are difficult to obtain.

每台机械臂均配备眼在手上的 RGB 相机和腕部六维力/力矩传感器。在决策时刻 \(t\)，可获得的测量量包括图像 \(\boldsymbol o_t\)、接触力 \(\boldsymbol F_{xyz}\) 和力矩 \(\boldsymbol\tau_{xyz}\)、关节位置与速度 \(\boldsymbol q_t,\dot{\boldsymbol q}_t\)，以及末端位姿与速度 \(\boldsymbol x_t,\dot{\boldsymbol x}_t\)。每个相机均给定一张装配完成时的目标图像 \(\boldsymbol o^*\)。接触状态的转移概率以及不同装配阶段所需的刚度和阻尼均未知。此外，机械臂的运动学和动力学参数难以准确获得。

We formulate assembly as a finite-horizon Markov decision process with state space \(\mathcal S\), action space \(\mathcal A\), transition probability \(P(\boldsymbol s_{t+1}\mid\boldsymbol s_t,\boldsymbol a_t)\), reward \(r:\mathcal S\times\mathcal A\rightarrow\mathbb R\), and discount factor \(\gamma\in[0,1]\). The objective is to find a policy \(\pi\) that maximizes the expected discounted return over the horizon \(N\),

将装配过程表述为有限时域马尔可夫决策过程，其状态空间为 \(\mathcal S\)，动作空间为 \(\mathcal A\)，转移概率为 \(P(\boldsymbol s_{t+1}\mid\boldsymbol s_t,\boldsymbol a_t)\)，奖励函数为 \(r:\mathcal S\times\mathcal A\rightarrow\mathbb R\)，折扣因子为 \(\gamma\in[0,1]\)。目标是寻找策略 \(\pi\)，使时域 \(N\) 内的期望折扣累计奖励最大，

\[
\eta(\pi)=
\mathbb E_{\pi}\left[
\sum_{t=0}^{N}\gamma^t
r(\boldsymbol s_t,\boldsymbol a_t)
\right].
\tag{1}
\]

Following the hierarchical control principle in [14], [15], we separate the selection of end-effector motion and impedance from the computation of joint torques. At 20 Hz, a high-level policy selects a pose increment and adjusts the stiffness and damping from visual, force, and proprioceptive measurements. A trajectory interpolator converts the pose increment into a reference trajectory. At 100 Hz, a variable impedance controller uses this trajectory, the adjusted gains, and learned models of the manipulator to compute the joint torques. Thus, each policy action specifies the motion and impedance for five control cycles.

遵循文献 [14]、[15] 的分层控制思想，将末端运动与阻抗的选择和关节力矩的计算分开。高层策略以 20 Hz 的频率，根据视觉、力觉和本体感知测量选择位姿增量并调整刚度与阻尼。轨迹插值器将位姿增量转换为参考轨迹。变阻抗控制器以 100 Hz 的频率，利用该轨迹、调整后的增益以及学习得到的机械臂模型计算关节力矩。因此，每个策略动作确定五个控制周期内的运动与阻抗。

## B. Joint Selection of Motion and Impedance  
## B. 运动与阻抗的联合决策

Let \(\boldsymbol x_d\) denote the desired end-effector pose and \(\boldsymbol e=\boldsymbol x_d-\boldsymbol x\) the tracking error in the coordinates used for impedance control. For a prescribed inertia \(\boldsymbol M_d\), damping \(\boldsymbol B_d\), and stiffness \(\boldsymbol K_d\), the desired interaction dynamics [16] are

令 \(\boldsymbol x_d\) 表示期望末端位姿，\(\boldsymbol e=\boldsymbol x_d-\boldsymbol x\) 表示阻抗控制所用坐标下的跟踪误差。对于给定的惯量 \(\boldsymbol M_d\)、阻尼 \(\boldsymbol B_d\) 和刚度 \(\boldsymbol K_d\)，期望交互动力学 [16] 为

\[
\boldsymbol M_d\ddot{\boldsymbol e}
+\boldsymbol B_d\dot{\boldsymbol e}
+\boldsymbol K_d\boldsymbol e
=\boldsymbol F_{\rm ext},
\tag{2}
\]

where \(\boldsymbol F_{\rm ext}\) denotes the wrench exerted by the end effector on the environment. At static contact, (2) reduces to \(\boldsymbol F_{\rm ext}=\boldsymbol K_d\boldsymbol e\). Consequently, the contact wrench associated with a given displacement error depends on the stiffness. A fixed stiffness imposes the same relation throughout approach, alignment, and insertion, although the constraints on end-effector motion change as the parts come into contact.

其中，\(\boldsymbol F_{\rm ext}\) 表示末端施加于环境的力旋量。静止接触时，式 (2) 简化为 \(\boldsymbol F_{\rm ext}=\boldsymbol K_d\boldsymbol e\)。因此，给定位移误差所对应的接触力旋量取决于刚度。随着零件发生接触，末端运动受到的约束随之改变，而固定刚度使接近、对准和插入阶段始终遵循相同的位移误差与接触力关系。

To adapt this relation to the observed contact conditions, we include impedance adjustments in the policy action [5]. The action at step \(t\) is

为使这一关系能够随观测到的接触条件调整，按照文献 [5] 的思路，将阻抗调整量纳入策略动作。时刻 \(t\) 的动作为

\[
\begin{aligned}
\boldsymbol a_t
&=(\Delta\boldsymbol x,\Delta\boldsymbol K_d,
                         \Delta\boldsymbol B_d),\\
\Delta\boldsymbol x
&=[\Delta\boldsymbol p^\top\
   \Delta\boldsymbol\alpha^\top]^\top ,
\end{aligned}
\tag{3}
\]

where \(\Delta\boldsymbol p\in\mathbb R^3\) is the position increment and \(\Delta\boldsymbol\alpha\) is a unit quaternion specifying the incremental rotation. The controller gains are

其中，\(\Delta\boldsymbol p\in\mathbb R^3\) 为位置增量，\(\Delta\boldsymbol\alpha\) 为表示增量旋转的单位四元数。控制器增益为

\[
\hat{\boldsymbol K}_d
=\boldsymbol K_d+\Delta\boldsymbol K_d,\qquad
\hat{\boldsymbol B}_d
=\boldsymbol B_d+\Delta\boldsymbol B_d.
\tag{4}
\]

The desired inertia remains fixed. The stiffness adjustment changes the wrench associated with a displacement error, whereas the damping adjustment changes the response to a velocity error. Both adjustments are restricted to prescribed ranges. These ranges and the nominal gains jointly determine the impedances available to the policy. We select the nominal gains according to the mechanical characteristics of the manipulator and the requirements of the assembly task.

期望惯量保持不变。刚度调整改变位移误差所对应的力旋量，阻尼调整改变系统对速度误差的响应。两种调整量均限制在预定范围内。调整范围与基准增益共同决定策略能够选取的阻抗。基准增益根据机械臂的力学特性和装配任务要求选取。

## C. Multimodal State Representation and Policy Learning  
## C. 多模态状态表示与策略学习

### 1) Visual representation and state estimation  
### 1）视觉表示与状态估计

The camera provides information on the location and orientation of the mating parts, whereas the wrist sensor measures their local interaction after contact. To retain the visual information in a compact state representation [3]–[6], we encode the RGB image with a variational autoencoder (VAE). The same encoder maps the current and goal images into a common latent space, which allows the policy to observe the current scene and the reward function to evaluate its proximity to the completed assembly.

相机提供配合零件的位置与姿态信息，腕部传感器则测量零件接触后的局部交互。为在紧凑的状态表示中保留视觉信息 [3]–[6]，采用变分自编码器（VAE）对 RGB 图像进行编码。同一编码器将当前图像和目标图像映射到共同的潜空间，使策略能够观测当前场景，并使奖励函数能够评价当前场景与装配完成状态的接近程度。

The encoder consists of a ResNet-18 backbone [26] and a convolutional block attention module (CBAM) [8]. The attention module emphasizes image features relevant to assembly. Given an image \(\boldsymbol o\), the encoder produces the mean \(\boldsymbol\mu\) and standard deviation \(\boldsymbol\sigma\) of the latent distribution \(q_\phi(\boldsymbol z\mid\boldsymbol o)\). A ResNet decoder reconstructs the image from a sample \(\boldsymbol z\) drawn from this distribution. The VAE is trained by minimizing

编码器由 ResNet-18 骨干网络 [26] 和卷积块注意力模块（CBAM）[8] 构成。注意力模块突出与装配有关的图像特征。给定图像 \(\boldsymbol o\)，编码器输出潜变量分布 \(q_\phi(\boldsymbol z\mid\boldsymbol o)\) 的均值 \(\boldsymbol\mu\) 和标准差 \(\boldsymbol\sigma\)。ResNet 解码器由该分布中采样得到的潜变量 \(\boldsymbol z\) 重建图像。VAE 通过最小化下式进行训练，

\[
\begin{aligned}
\mathcal L
={}&-\mathbb E_{q_\phi(\boldsymbol z\mid\boldsymbol o)}
       [\log p_\psi(\boldsymbol o\mid\boldsymbol z)]\\
&+D_{\rm KL}\!\left(
q_\phi(\boldsymbol z\mid\boldsymbol o)
\,\|\,p(\boldsymbol z)\right),
\qquad
p(\boldsymbol z)=\mathcal N(\boldsymbol0,\boldsymbol I).
\end{aligned}
\tag{5}
\]

The reconstruction term encourages the latent representation to retain information about the input image. The Kullback–Leibler divergence regularizes the posterior distribution toward the standard normal prior. We train the encoder with images acquired under different environmental conditions to account for variations in the appearance of the assembly scene.

重建项促使潜变量表示保留输入图像的信息。Kullback–Leibler 散度使后验分布向标准正态先验分布靠近。采用不同环境条件下采集的图像训练编码器，以适应装配场景外观的变化。

The visual features alone provide limited information about the forces that develop during insertion. We therefore concatenate the image encoding with the measured wrench and robot state. For each arm, the resulting observation is

仅凭视觉特征难以充分反映插入过程中产生的作用力。因此，将图像编码与测得的力旋量及机器人状态直接拼接。对于每台机械臂，得到的观测为

\[
\boldsymbol y_t=
\left[
\begin{array}{ccccccc}
\boldsymbol z_t^\top&
\boldsymbol F_{xyz}^\top&
\boldsymbol\tau_{xyz}^\top&
\boldsymbol q_t^\top&
\dot{\boldsymbol q}_t^\top&
\boldsymbol x_t^\top&
\dot{\boldsymbol x}_t^\top
\end{array}
\right]^\top .
\tag{6}
\]

A Kalman filter combines the observation with the predicted state to attenuate measurement noise,

卡尔曼滤波器将观测与预测状态结合，以减弱测量噪声的影响，

\[
\boldsymbol s_t
=\boldsymbol s_{t|t-1}
+\boldsymbol L_t
 \left(\boldsymbol y_t-
       \boldsymbol H\boldsymbol s_{t|t-1}\right),
\tag{7}
\]

where \(\boldsymbol s_{t|t-1}\) is the state predicted from the preceding step, \(\boldsymbol H\) is the observation matrix, and \(\boldsymbol L_t\) is the Kalman gain. The filtered state is used for both action selection and reward evaluation.

其中，\(\boldsymbol s_{t|t-1}\) 为由上一时刻得到的预测状态，\(\boldsymbol H\) 为观测矩阵，\(\boldsymbol L_t\) 为卡尔曼增益。滤波后的状态同时用于动作选择和奖励计算。

### 2) Reward for alignment and insertion  
### 2）对准与插入奖励

The end-effector position and orientation indicate how closely the robot approaches the desired pose. During insertion, the vertical position also indicates the insertion depth. To evaluate whether the observed arrangement of the parts agrees with the completed assembly, we introduce an image error in the latent space of (5),

末端位置和姿态反映机器人接近期望位姿的程度。在插入过程中，竖直位置还反映插入深度。为判断观测到的零件相对布置是否与装配完成状态一致，在式 (5) 的潜空间中引入图像误差，

\[
\boldsymbol e_{\rm img}
=\boldsymbol z(\boldsymbol o_t)
-\boldsymbol z(\boldsymbol o^*).
\tag{8}
\]

The two encodings are obtained with the same encoder. Their distance measures the discrepancy between the learned features of the two views without requiring hand-crafted image features or pixelwise correspondence.

两个编码均由同一编码器获得。其距离度量两个视图在学习所得特征上的差异，无须手工设计图像特征或建立逐像素对应关系。

Let \(\boldsymbol e_d\), \(\boldsymbol e_o\), and \(\boldsymbol e_z\) denote the position, orientation, and vertical position errors, respectively. We define the state-dependent reward as

令 \(\boldsymbol e_d\)、\(\boldsymbol e_o\) 和 \(\boldsymbol e_z\) 分别表示位置误差、姿态误差和竖直位置误差。定义依赖于状态的奖励函数为

\[
\begin{aligned}
r(\boldsymbol s_t)={}&
 \exp(-W_d\|\boldsymbol e_d\|_2)
+\exp(-W_o\|\boldsymbol e_o\|_2)\\
&+\exp(-W_{\rm img}\|\boldsymbol e_{\rm img}\|_2)
+\exp(-W_z\|\boldsymbol e_z\|_2)\\
&-\mathbb 1\!\left(
 \|\boldsymbol F_{\rm ext}\|_2>\varepsilon_1
 \right)\\
&+2\mathbb 1\!\left(
 \|\boldsymbol e_z\|_2<\varepsilon_2,\
 \|\boldsymbol e_{\rm img}\|_2<\varepsilon_3
 \right),
\end{aligned}
\tag{9}
\]

where \(W_d,W_o,W_{\rm img},W_z>0\) are the error weights, \(\varepsilon_1,\varepsilon_2,\varepsilon_3>0\) are prescribed thresholds, and \(\mathbb 1(\cdot)\) is the indicator function.

其中，\(W_d,W_o,W_{\rm img},W_z>0\) 为误差权重，\(\varepsilon_1,\varepsilon_2,\varepsilon_3>0\) 为预定阈值，\(\mathbb 1(\cdot)\) 为示性函数。

Each exponential term increases toward unity as the corresponding error decreases. The first two terms guide alignment, and the next two evaluate the appearance of the assembly and the insertion depth. The completion bonus requires both the depth and image errors to fall below their respective thresholds. Thus, reaching the prescribed depth alone does not earn the bonus if the observed configuration differs from the goal. The unit penalty discourages actions that produce an excessive contact wrench.

随着相应误差减小，各指数项均向 1 增大。前两项引导零件对准，随后两项分别评价装配场景的外观和插入深度。只有深度误差和图像误差同时低于各自的阈值，策略才能获得完成奖励。因此，如果观测到的零件布置与目标不符，仅达到规定深度无法获得该奖励。单位惩罚用于抑制产生过大接触力旋量的动作。

### 3) Online policy learning  
### 3）在线策略学习

We use soft actor–critic (SAC) to learn the continuous action in (3) from the filtered state in (7). The entropy term encourages exploration of both motion and impedance. The maximum-entropy objective is

采用软演员–评论家算法（SAC），根据式 (7) 的滤波状态学习式 (3) 中的连续动作。熵项鼓励策略同时探索运动与阻抗。最大熵目标为

\[
\eta_{\rm SAC}(\pi)
=\sum_{t=0}^{N}
\mathbb E_{(\boldsymbol s_t,\boldsymbol a_t)\sim\rho_\pi}
\left[
r(\boldsymbol s_t,\boldsymbol a_t)
+\kappa\mathcal H\big(\pi(\cdot\mid\boldsymbol s_t)\big)
\right],
\tag{10}
\]

where \(\rho_\pi\) is the state–action distribution induced by \(\pi\), \(\mathcal H\) denotes the policy entropy, and \(\kappa\) is the temperature parameter. The soft action and state values satisfy

其中，\(\rho_\pi\) 为策略 \(\pi\) 所诱导的状态–动作分布，\(\mathcal H\) 表示策略熵，\(\kappa\) 为温度参数。软动作值函数和软状态值函数满足

\[
\begin{aligned}
Q^\pi(\boldsymbol s_t,\boldsymbol a_t)
={}&r(\boldsymbol s_t,\boldsymbol a_t)\\
&+\gamma\mathbb E_{\boldsymbol s_{t+1}\sim P}
  [V_s^\pi(\boldsymbol s_{t+1})],\\
V_s^\pi(\boldsymbol s_t)
={}&\mathbb E_{\boldsymbol a_t\sim\pi}
\left[
Q^\pi(\boldsymbol s_t,\boldsymbol a_t)
-\kappa\log\pi(\boldsymbol a_t\mid\boldsymbol s_t)
\right].
\end{aligned}
\tag{11}
\]

The policy update minimizes the divergence between the new policy and the distribution induced by the current soft action value,

策略更新通过最小化新策略与当前软动作值函数所诱导分布之间的散度实现，

\[
\pi_{\rm new}
=\arg\min_{\pi'\in\Pi}
D_{\rm KL}\!\left(
\pi'(\cdot\mid\boldsymbol s_t)
\,\Bigg\|\,
\frac{\exp\!\left(
Q^{\pi_{\rm old}}(\boldsymbol s_t,\cdot)/\kappa
\right)}
{Z^{\pi_{\rm old}}(\boldsymbol s_t)}
\right),
\tag{12}
\]

where \(\Pi\) is the policy class and \(Z^{\pi_{\rm old}}\) is the normalization factor. For a given temperature, actions with higher soft action values receive greater probability under the target distribution.

其中，\(\Pi\) 为可选策略集合，\(Z^{\pi_{\rm old}}\) 为归一化因子。对于给定温度，软动作值较高的动作在目标分布中具有较大的概率。

At each decision step, the actor samples an action from the filtered state. The low-level controller executes the action over the next interval \(T\), after which the reward and the next filtered state are obtained. The resulting transitions are collected in batches to update the actor and two critics. The two critics mitigate overestimation of the action values. We use adaptive temperature adjustment and soft target updates.

在每个决策时刻，演员网络根据滤波状态采样动作。低层控制器在随后的时间间隔 \(T\) 内执行该动作，随后获得奖励和下一时刻的滤波状态。将得到的状态转移按批次收集，用于更新演员网络和两个评论家网络。两个评论家网络用于减轻动作值的高估。训练过程中采用自适应温度调整和目标网络软更新。

## D. Reference Trajectory Generation  
## D. 参考轨迹生成

The policy specifies the desired change in pose over \(T=0.05\) s. Applying the resulting terminal pose directly as the reference would introduce a step in the position command at each policy update. We interpolate the position and orientation between successive decisions to obtain the references required by the torque controller.

策略给出 \(T=0.05\) s 内的期望位姿变化。若直接将由此得到的终点位姿作为参考，每次策略更新都会使位置指令发生阶跃。为获得力矩控制器所需的参考量，在相邻两次决策之间对位置和姿态进行插值。

Let \(k\in[t,t+T]\) denote the time within a decision interval and \(u=(k-t)/T\) the normalized time. The desired terminal position is \(\boldsymbol p_{\rm des}=\boldsymbol p_t+\Delta\boldsymbol p\). We construct a cubic position trajectory \(\boldsymbol S_p\) that starts at the measured position and velocity and reaches the terminal position with zero linear velocity,

令 \(k\in[t,t+T]\) 表示决策间隔内的时刻，\(u=(k-t)/T\) 表示归一化时间。期望终点位置为 \(\boldsymbol p_{\rm des}=\boldsymbol p_t+\Delta\boldsymbol p\)。构造三次位置轨迹 \(\boldsymbol S_p\)，使其从测得的位置和速度出发，并以零线速度到达终点位置，

\[
\begin{aligned}
\boldsymbol S_p(t)&=\boldsymbol p_t,
&
\dot{\boldsymbol S}_p(t)&=\dot{\boldsymbol p}_t,\\
\boldsymbol S_p(t+T)&=\boldsymbol p_{\rm des},
&
\dot{\boldsymbol S}_p(t+T)&=\boldsymbol0.
\end{aligned}
\tag{13}
\]

These four conditions uniquely determine the cubic polynomial

上述四个条件唯一确定三次多项式

\[
\begin{aligned}
\boldsymbol S_p(k)
={}&\boldsymbol p_t
+(3u^2-2u^3)\Delta\boldsymbol p\\
&+T(u-2u^2+u^3)\dot{\boldsymbol p}_t.
\end{aligned}
\tag{14}
\]

The initial slope in (14) is the measured end-effector velocity. Hence, a new position increment can be applied from the current motion of the manipulator. Differentiating (14) gives the desired linear velocity and acceleration at each control instant.

式 (14) 的初始斜率为测得的末端速度。因此，新的位置增量能够以机械臂当前的运动状态为起点施加。对式 (14) 求导，即可获得各控制时刻的期望线速度和线加速度。

The terminal orientation is given by the quaternion product \(\boldsymbol\alpha_{\rm des}=\boldsymbol\alpha_t\otimes\Delta\boldsymbol\alpha\). We use spherical linear interpolation (SLERP) to generate the orientation trajectory,

终点姿态由四元数乘积 \(\boldsymbol\alpha_{\rm des}=\boldsymbol\alpha_t\otimes\Delta\boldsymbol\alpha\) 给出。采用球面线性插值（SLERP）生成姿态轨迹，

\[
\begin{aligned}
\boldsymbol S_\alpha(k)
={}&\frac{\sin((1-u)\theta)}{\sin\theta}
       \boldsymbol\alpha_t
+\frac{\sin(u\theta)}{\sin\theta}
       \boldsymbol\alpha_{\rm des},\\
\cos\theta
={}&\boldsymbol\alpha_t\cdot
          \boldsymbol\alpha_{\rm des}.
\end{aligned}
\tag{15}
\]

For unit quaternion endpoints and \(\sin\theta\ne0\), (15) preserves the unit norm and gives a constant angular speed along the interpolated arc. The interpolated position and orientation and their time derivatives provide the desired pose, velocity, and acceleration for the variable impedance controller.

当两个端点均为单位四元数且 \(\sin\theta\ne0\) 时，式 (15) 保持四元数的单位范数，并沿插值圆弧产生恒定的角速度大小。插值得到的位置、姿态及其时间导数为变阻抗控制器提供期望位姿、速度和加速度。

## E. Learning the Manipulator Models  
## E. 机械臂模型学习

The reference trajectory and impedance gains specify the desired interaction at the end effector. Computing the corresponding joint torques requires the manipulator Jacobian, inertia, velocity-dependent forces, gravity, and friction. Following [25], we learn the kinematic and dynamic models offline from trajectories covering the workspace required for assembly. The trained models are evaluated directly in the control loop to avoid the delay associated with online model updates.

参考轨迹和阻抗增益确定末端的期望交互行为。计算相应的关节力矩还需要机械臂的雅可比矩阵、惯量、速度相关力、重力和摩擦。遵循文献 [25] 的方法，利用覆盖装配所需工作空间的轨迹离线学习运动学和动力学模型。训练完成后，在控制回路中直接计算模型输出，以避免在线更新模型所引入的延迟。

### 1) Kinematic model  
### 1）运动学模型

A fully connected neural network with Swish activations approximates the forward kinematics \(\hat{\boldsymbol f}\). Differentiating the network with respect to the joint position gives the Jacobian,

采用具有 Swish 激活函数的全连接神经网络逼近正运动学映射 \(\hat{\boldsymbol f}\)。对网络关于关节位置求导，得到雅可比矩阵，

\[
\begin{aligned}
\hat{\boldsymbol x}
&=\hat{\boldsymbol f}(\boldsymbol q),\\
\hat{\boldsymbol J}(\boldsymbol q)
&=\frac{\partial\hat{\boldsymbol f}(\boldsymbol q)}
        {\partial\boldsymbol q},\\
\dot{\hat{\boldsymbol x}}
&=\hat{\boldsymbol J}(\boldsymbol q)\dot{\boldsymbol q}.
\end{aligned}
\tag{16}
\]

Thus, the pose and velocity predictions follow from the same learned mapping. For the pose representation \(\boldsymbol x=[\boldsymbol p^\top\ \boldsymbol\alpha^\top]^\top\), the quaternion derivative is related to the angular velocity \(\boldsymbol\omega\) by

因此，位姿预测和速度预测均来自同一学习映射。对于位姿表示 \(\boldsymbol x=[\boldsymbol p^\top\ \boldsymbol\alpha^\top]^\top\)，四元数导数与角速度 \(\boldsymbol\omega\) 的关系为

\[
\dot{\boldsymbol\alpha}
=\frac12\boldsymbol\alpha\otimes
 [0,\boldsymbol\omega^\top]^\top ,
\tag{17}
\]

where the angular velocity is expressed in the end-effector frame and represented as a pure quaternion.

其中，角速度在末端坐标系下表示，并写成纯四元数形式。

### 2) Dynamic model  
### 2）动力学模型

The dynamic model retains the Lagrangian structure of the manipulator [23]–[25]. We parameterize the inertia matrix and potential energy by

动力学模型保留机械臂的拉格朗日结构 [23]–[25]。将惯量矩阵和势能参数化为

\[
\begin{aligned}
\hat{\boldsymbol M}(\boldsymbol q)
&=\hat{\boldsymbol U}(\boldsymbol q)
  \hat{\boldsymbol U}^{\top}(\boldsymbol q),\\
\hat L(\boldsymbol q,\dot{\boldsymbol q})
&=\tfrac12\dot{\boldsymbol q}^{\top}
  \hat{\boldsymbol M}(\boldsymbol q)\dot{\boldsymbol q}
  -\hat V(\boldsymbol q),
\end{aligned}
\tag{18}
\]

where \(\hat{\boldsymbol U}\) is a lower triangular matrix. Two networks predict its nonnegative diagonal entries \(\hat{\boldsymbol U}_d\) and its strictly lower triangular entries \(\hat{\boldsymbol U}_o\) from \(\boldsymbol q\). A third network predicts the potential energy \(\hat V\). The factorization in (18) ensures symmetry and positive semidefiniteness of the inertia matrix. The matrix is positive definite when all diagonal entries of \(\hat{\boldsymbol U}\) are nonzero.

其中，\(\hat{\boldsymbol U}\) 为下三角矩阵。两个网络分别根据 \(\boldsymbol q\) 预测其非负对角元素 \(\hat{\boldsymbol U}_d\) 和严格下三角元素 \(\hat{\boldsymbol U}_o\)。第三个网络预测势能 \(\hat V\)。式 (18) 的分解保证惯量矩阵对称且半正定。当 \(\hat{\boldsymbol U}\) 的所有对角元素均非零时，该矩阵正定。

The Coriolis and centrifugal terms and the gravity term follow from the derivatives of (18),

由式 (18) 求导，得到科氏力项、离心力项和重力项，

\[
\begin{aligned}
\hat{\boldsymbol C}\dot{\boldsymbol q}
&=\dot{\hat{\boldsymbol M}}\dot{\boldsymbol q}
-\frac12\frac{\partial}{\partial\boldsymbol q}
\left(
\dot{\boldsymbol q}^{\top}
\hat{\boldsymbol M}\dot{\boldsymbol q}
\right),\\
\hat{\boldsymbol G}
&=\frac{\partial\hat V}{\partial\boldsymbol q}.
\end{aligned}
\tag{19}
\]

This construction ties the velocity-dependent terms to the learned inertia and the gravity term to the learned potential energy. A separate network takes \(\dot{\boldsymbol q}\) as input and estimates the joint friction torque \(\hat{\boldsymbol\tau}_f\), which accounts for Coulomb, viscous, and Stribeck friction. With the friction torque defined in the direction in which it acts on the joints, the predicted actuator torque in the absence of contact is

这一构造使速度相关项由学习得到的惯量决定，重力项由学习得到的势能决定。另一个网络以 \(\dot{\boldsymbol q}\) 为输入，估计关节摩擦力矩 \(\hat{\boldsymbol\tau}_f\)，其中考虑库仑摩擦、黏性摩擦和 Stribeck 摩擦。按照摩擦力矩实际作用于关节的方向定义其符号，则无接触时预测的驱动力矩为

\[
\boldsymbol\tau_M
=\hat{\boldsymbol M}\ddot{\boldsymbol q}
+\hat{\boldsymbol C}\dot{\boldsymbol q}
+\hat{\boldsymbol G}
-\hat{\boldsymbol\tau}_f.
\tag{20}
\]

Joint acceleration enters the torque prediction during model training. During assembly, the controller evaluates the individual model terms in (19) and (20) from the joint position and velocity.

关节加速度参与模型训练阶段的力矩预测。装配过程中，控制器根据关节位置和速度计算式 (19)、(20) 中所需的各个模型项。

## F. Variable Impedance Control With Learned Models  
## F. 基于学习模型的变阻抗控制

The low-level controller combines the reference trajectory in (14) and (15) with the impedance gains in (4). The measured force and moment are expressed as the interaction wrench

低层控制器将式 (14)、(15) 中的参考轨迹与式 (4) 中的阻抗增益结合。将测得的力和力矩表示为交互力旋量

\[
\boldsymbol F_{\rm ext}
=
\begin{bmatrix}
\boldsymbol I_3&\boldsymbol0\\
\boldsymbol0&\boldsymbol T(\boldsymbol\alpha)
\end{bmatrix}
\begin{bmatrix}
\boldsymbol F_{xyz}\\
\boldsymbol\tau_{xyz}
\end{bmatrix},
\tag{21}
\]

where \(\boldsymbol T(\boldsymbol\alpha)\in\mathbb R^{3\times3}\) transforms the measured moment according to the current orientation. With the wrench convention in (2), the reaction of the environment enters the joint dynamics with a negative sign,

其中，\(\boldsymbol T(\boldsymbol\alpha)\in\mathbb R^{3\times3}\) 根据当前姿态变换测得的力矩。按照式 (2) 中的力旋量方向约定，环境反作用力以负号进入关节动力学方程，

\[
\hat{\boldsymbol M}\ddot{\boldsymbol q}
+\hat{\boldsymbol C}\dot{\boldsymbol q}
+\hat{\boldsymbol G}
=\boldsymbol\tau+\hat{\boldsymbol\tau}_f
-\hat{\boldsymbol J}^{\top}\boldsymbol F_{\rm ext}.
\tag{22}
\]

In (22) and the following control law, the Jacobian and tracking errors must be expressed in task coordinates compatible with the six-dimensional wrench.

在式 (22) 及以下控制律中，雅可比矩阵和跟踪误差须采用与六维力旋量相容的任务空间坐标表示。

**[Evidence needed: Specify the mapping from the quaternion-based pose and its Jacobian in (16) to the task-space errors and Jacobian used in (22), and define the inverse used for a redundant manipulator.]**

**［待补充依据：给出式 (16) 中四元数位姿及其雅可比矩阵到式 (22) 所用任务空间误差和雅可比矩阵的映射，并明确冗余机械臂所用的逆映射。］**

Accurate measurements of the end-effector acceleration are difficult to obtain during contact. Rearranging the desired impedance relation with the adjusted gains gives the commanded task-space acceleration

接触过程中，末端加速度难以准确测量。将采用调整后增益的期望阻抗关系重新整理，得到任务空间指令加速度

\[
\boldsymbol a_c
=\ddot{\boldsymbol x}_d+
\boldsymbol M_d^{-1}
\left(
\hat{\boldsymbol B}_d\dot{\boldsymbol e}
+\hat{\boldsymbol K}_d\boldsymbol e
-\boldsymbol F_{\rm ext}
\right).
\tag{23}
\]

All terms in (23) are obtained from the interpolated reference, the measured pose, velocity and wrench, and the policy action. In particular, the acceleration in the feedforward term is the desired acceleration computed by interpolation.

式 (23) 中各项均由插值参考轨迹、测得的位姿、速度和力旋量以及策略动作获得。其中，前馈项中的加速度为通过插值计算得到的期望加速度。

At the low velocities considered in assembly, we neglect \(\dot{\hat{\boldsymbol J}}\dot{\boldsymbol q}\) in the acceleration kinematics. The joint acceleration associated with (23) is then approximated by \(\hat{\boldsymbol J}^{-1}\boldsymbol a_c\). Substituting this expression into (22) yields the torque command

在所考虑的低速装配条件下，忽略加速度运动学关系中的 \(\dot{\hat{\boldsymbol J}}\dot{\boldsymbol q}\) 项。于是，与式 (23) 对应的关节加速度近似为 \(\hat{\boldsymbol J}^{-1}\boldsymbol a_c\)。将该表达式代入式 (22)，得到力矩指令

\[
\boxed{
\begin{aligned}
\boldsymbol\tau
={}&\hat{\boldsymbol C}\dot{\boldsymbol q}
+\hat{\boldsymbol G}
-\hat{\boldsymbol\tau}_f\\
&+\left(
\hat{\boldsymbol J}^{\top}
-\hat{\boldsymbol M}\hat{\boldsymbol J}^{-1}
 \boldsymbol M_d^{-1}
\right)\boldsymbol F_{\rm ext}\\
&+\hat{\boldsymbol M}\hat{\boldsymbol J}^{-1}
 \boldsymbol M_d^{-1}
\big(
\boldsymbol M_d\ddot{\boldsymbol x}_d
+\hat{\boldsymbol B}_d\dot{\boldsymbol e}
+\hat{\boldsymbol K}_d\boldsymbol e
\big).
\end{aligned}}
\tag{24}
\]

The term \(\hat{\boldsymbol J}^{\top}\boldsymbol F_{\rm ext}\) compensates for the reaction wrench in the joint dynamics. The remaining wrench-dependent term modifies the commanded acceleration according to the desired inertia. Consequently, the measured interaction enters the torque command through both the joint dynamics and the desired task-space response.

\(\hat{\boldsymbol J}^{\top}\boldsymbol F_{\rm ext}\) 项补偿关节动力学中的环境反作用力矩。其余与力旋量有关的项根据期望惯量调整指令加速度。因此，测得的交互作用分别通过关节动力学和期望任务空间响应进入力矩指令。

For exact manipulator models, a compatible Jacobian inverse satisfying \(\hat{\boldsymbol J}\hat{\boldsymbol J}^{-1}=\boldsymbol I\), and negligible \(\dot{\hat{\boldsymbol J}}\dot{\boldsymbol q}\), substitution of (24) into (22) gives \(\ddot{\boldsymbol x}=\boldsymbol a_c\) under the acceleration approximation. It follows from (23) that

当机械臂模型准确、相容的雅可比逆映射满足 \(\hat{\boldsymbol J}\hat{\boldsymbol J}^{-1}=\boldsymbol I\)，且 \(\dot{\hat{\boldsymbol J}}\dot{\boldsymbol q}\) 可以忽略时，将式 (24) 代入式 (22)，在上述加速度近似下得到 \(\ddot{\boldsymbol x}=\boldsymbol a_c\)。由式 (23) 可得

\[
\boldsymbol M_d\ddot{\boldsymbol e}
+\hat{\boldsymbol B}_d\dot{\boldsymbol e}
+\hat{\boldsymbol K}_d\boldsymbol e
=\boldsymbol F_{\rm ext}.
\tag{25}
\]

Equation (25) describes the nominal interaction achieved with the policy-selected gains. The policy can therefore change the relation between tracking errors and contact wrench at each decision step while the torque controller evaluates the model terms at the higher control rate. The prescribed action ranges restrict the gain adjustments, and the reward penalizes excessive contact. These measures do not establish a hard bound on the contact wrench or a closed-loop stability guarantee under time-varying gains and model errors.

式 (25) 描述了采用策略所选增益时的名义交互关系。因此，策略能够在每个决策时刻改变跟踪误差与接触力旋量之间的关系，力矩控制器则以更高的控制频率计算模型各项。预定动作范围限制增益调整量，奖励函数对过大的接触作用施加惩罚。这些措施尚不能确立接触力旋量的硬上界，也不能保证时变增益和模型误差条件下的闭环稳定性。

---

# 中文逻辑提纲

**核心论点。** 装配过程中，末端运动受到的约束随接触状态改变，因而策略需要联合决定运动与阻抗。本文利用共享视觉编码空间构造多模态状态和装配进度奖励，将策略给出的位姿增量及阻抗调整量，通过插值轨迹和学习得到的机械臂模型转换为关节力矩。

下表中的证据位置均指指定的 `input1.md`。范例编号仅标记写作结构的参照来源，不作为科学事实的来源。

| 位置 | 论证步骤与上下文衔接 | 事实依据 | 写作参照 |
|---|---|---|---|
| A，第 1 段 | 从单臂、双臂装配的共同要求出发，确定变化条件和控制目标 | (a) 任务、目标 | M04、M09 |
| A，第 2–3 段 | 明确可测量、事先给定和未知的量，由接触转移未知引出有限时域决策问题 | (a) 已知量、未知量、MDP | M03、M04 |
| A，第 4 段 | 将运动与阻抗决策、轨迹生成和力矩计算分配给两个频率不同的层次 | (c) 上下层接口，[14]、[15] | M04、B04 |
| B，第 1 段 | 从标准阻抗关系推到静止接触特例，说明同一偏差下刚度决定接触作用，建立调整阻抗的理由 | (c) 变阻抗控制器，式中静态特例，[16] | M01、M09 |
| B，第 2–3 段 | 将位姿增量、刚度和阻尼调整组成动作，说明调整的物理作用以及可选范围 | (c) 动作空间与变阻抗控制器，[5] | M09、B07 |
| C.1，第 1–3 段 | 由视觉和力觉的互补性引出图像降维，说明编码器、解码器和训练目标，建立状态与奖励共用的潜空间 | (c) 图像特征提取，[3]–[8]、[26] | M03、B04 |
| C.1，第 4–5 段 | 从图像不能充分反映接触作用出发，拼接力觉和本体状态，再滤波得到策略与奖励共同使用的状态 | (c) 多模态状态构建 | B04、M06 |
| C.2 | 将对准、插入深度、视觉吻合和接触约束落实为奖励各项，重点解释完成奖励的双条件 | (c) 奖励函数及其直接推论 | M09、B07 |
| C.3 | 从既定状态、动作和奖励进入 SAC，给出价值计算、策略更新及实际转移采集顺序 | (c) 在线策略学习 | M03 |
| D | 从高低层频率不一致引出插值。先给位置边界条件和唯一三次多项式，再给四元数插值及适用条件 | (c) 轨迹插值，公式等价变形 | M06、M15 |
| E.1 | 参考轨迹与阻抗尚不能直接给出关节力矩，先由正运动学网络求导获得雅可比矩阵 | (c) 深度运动学模型，[25] | M06、B04 |
| E.2 | 从惯量因子和势能构造动力学模型，求导得到速度相关项和重力项，再加入摩擦形成力矩预测 | (c) 深度动力学模型，[23]–[25] | M03、B04 |
| F，第 1–2 段 | 规定交互力方向、力矩变换和接触动力学，明确任务空间坐标的一致性要求 | (b)、(c) 变阻抗控制器 | M01、B07 |
| F，第 3–5 段 | 由期望阻抗得到无需测量实际末端加速度的指令加速度，再结合低速近似和学习模型得到力矩控制律 | (c) 控制律及其代数分解 | M01、M15 |
| F，末两段 | 将力矩律代回动力学，说明名义阻抗成立的条件，并限定接触力和稳定性结论 | (c)、(d)，控制律直接推论 | M14、B07 |

## 未写入 Method 的材料

| 材料 | 建议位置与取舍理由 |
|---|---|
| 网络层数、隐藏单元数、潜变量维数及对比结果 | 实验设置与模型消融。正文保留网络结构的功能和选取依据。 |
| 每臂训练轨迹数、激励轨迹参数、图像数量、计算平台和训练时长 | 实验设置及实现细节。 |
| MuJoCo、七自由度平台、零件几何形状和间隙的训练测试划分 | 实验平台与泛化实验。 |
| 运动学预测误差、学习所得阻抗曲线、固定阻抗与变阻抗的成功率比较 | 实验结果与分析。避免在方法部分提前把观察结果写成设计保证。 |
| 奖励权重搜索过程、实际机器人初始随机范围的调整 | 实验设置或参数选择说明。 |
| 其他表示学习、逆强化学习、建模和仿真迁移路线 | 引言或相关工作。仅保留支撑当前设计的必要引用。 |

20 Hz 和 100 Hz 两个频率在正文中保留，因为它们直接决定上下层接口、插值时域及每次决策对应的控制周期数。

---

# 自查与待作者确认事项

## 一、影响数学正确性的关键问题

### 1. 四元数位姿、六维力旋量与雅可比逆映射

**这是目前最需要补充的技术环节。**

材料中的位姿由三维位置和四维单位四元数组成，由此直接求导得到的雅可比矩阵为

\[
\hat{\boldsymbol J}_{\rm pose}
\in\mathbb R^{7\times n}.
\]

力旋量为六维，因此上述雅可比矩阵无法直接用于

\[
\hat{\boldsymbol J}_{\rm pose}^{\top}
\boldsymbol F_{\rm ext}.
\]

即使改用六维任务空间雅可比矩阵，对于七自由度机械臂，它通常也是 \(6\times7\) 的非方阵，普通矩阵逆仍不成立。

正文保留了材料中的控制律符号，并在式 (22) 后设置了局部待补标记。需要作者提供实际使用的姿态误差表示、任务空间雅可比矩阵、逆映射及相关坐标约定。没有自行指定伪逆、阻尼逆或其他实现。

### 2. 实际末端加速度的处理

材料给出的简化关系为

\[
\boldsymbol M_d\ddot{\boldsymbol x}_d+
\boldsymbol B_d\dot{\boldsymbol e}
+\boldsymbol K_d\boldsymbol e
=\boldsymbol F_{\rm ext}.
\]

若把它作为严格成立的关系并代入给定控制律，采用相同增益后，式 (23) 中的指令加速度会变为零。该关系因此不能直接作为最终控制律实现完整阻抗的推导依据。

正文采用了从给定力矩控制律进行等价代数分解的写法，将实际加速度难以测量的问题落实为计算指令加速度。式 (24) 与材料中的控制律代数等价，且无需测得实际末端加速度。建议作者核实原简化式的实际意图。

### 3. 惯量矩阵的正定性

\[
\hat{\boldsymbol M}
=\hat{\boldsymbol U}\hat{\boldsymbol U}^{\top}
\]

直接保证对称半正定。若下三角因子的对角元素允许取零，则可能出现奇异矩阵。正文将正定性限定在所有对角元素非零的条件下。若实现中使用了严格正值约束，需要补充该约束的具体形式。

### 4. 两个强化学习目标中的折扣约定

式 (1) 保留了材料中的折扣累计奖励目标，式 (10) 保留了材料中的最大熵目标，式 (11) 保留了带折扣因子的软价值递推。由于式 (10) 未显式包含 \(\gamma^t\)，应进一步确认 \(\rho_\pi\) 是否已经包含折扣权重，以及实际优化所采用的目标定义。

## 二、影响完整复现的信息缺口

| 环节 | 尚需提供的信息 |
|---|---|
| 双臂接口 | 两臂观测如何组合、策略如何输出两臂动作、两个视图的图像误差如何汇总。 |
| 奖励计算 | 位置、姿态及竖直误差各自的目标值来源与计算方式，尤其是姿态误差定义。 |
| 力旋量处理 | \(\boldsymbol T(\boldsymbol\alpha)\) 的具体表达式、力与力矩的参考坐标系，以及混合范数采用的尺度。 |
| 状态估计 | 卡尔曼滤波预测模型、观测矩阵、噪声协方差与初始化。 |
| 策略实现 | 动作维数、阻抗矩阵的参数化方式、动作到物理增益的换算、各调整范围及 SAC 训练参数。 |
| 模型训练 | 运动学和动力学模型的训练损失、优化器、正定性实现方式。 |
| 图像编码 | 在线使用潜变量样本还是后验均值，目标图像的编码方式。 |
| 姿态插值 | 当 \(\sin\theta=0\) 或接近零时的处理，以及四元数符号选择。 |
| 引用 | SAC 的正式参考文献。材料未提供编号，因此未自行添加。 |

## 三、写作与结论边界检查

- **事实来源**：科学内容仅取自指定提交的 `input1.md`，保留其给出的文献编号。
- **计算顺序**：已逐步核对图像编码、观测融合、策略决策、参考轨迹、模型计算、关节力矩及下一次观测之间的关系。
- **公式一致性**：三次插值采用等价的归一化时间表达式。力矩控制律采用等价重排，并给出代回后的条件性结果。
- **创新归属**：将核心设计落在共享视觉编码的状态与奖励、运动及阻抗的联合决策，以及策略增益与学习模型的力矩控制组合上。VAE、CBAM、SAC、插值和拉格朗日模型均按已有方法处理。
- **保证范围**：没有声称闭环稳定性、学习收敛、接触力硬约束、全局轨迹加速度连续性或关节力矩连续性已经得到证明。
- **中英文对照**：英文正文与中文译文逐段对应，数学公式共用编号，技术条件和待补标记在两种语言中保持一致。

---

## 论文辨认与信息接触声明

- **是否辨认出论文**：没有可靠辨认出目标论文的题名、作者或发表出处。
- **写作前是否接触额外科学提示或参考答案**：没有。所使用的目标研究科学事实仅来自指定的 `input1.md`。按要求阅读了指定版本的写作 Skill、方法与正文指南、英文表达指南，并选读了获准的写作范例。范例仅用于组织论证和英文表达。
- **其他访问与修改**：未检索目标论文原文或参考答案，未访问其他事实、试验或评价文件，未修改仓库。

## 无提示基准试写 2：空中接触控制

# Method｜方法

以下采用英中逐段对照，公式由两种语言共用，文献编号沿用事实材料。正文之后附中文逻辑提纲、自查及需要作者核实的科学问题。

## A. Problem Formulation｜问题描述

We consider a hexacopter equipped with a robotic contact device for ultrasonic inspection of pipelines. The device can be inclined in the body \(x\)–\(z\) plane and is rigidly attached to the hexacopter during inspection. A six-axis force/torque sensor measures the interaction wrench, and a spring protects the ultrasonic equipment against impacts. To maintain contact with the pipe, the hexacopter must accommodate deviations from the prescribed inspection trajectory when following the trajectory would result in excessive contact forces.

本文研究一架装有机器人接触装置、用于管道超声检测的六旋翼飞行器。接触装置可在机体 \(x\)–\(z\) 平面内调节倾角，检测期间与飞行器刚性连接。六维力/力矩传感器测量交互力和力矩，弹簧用于保护超声检测设备免受冲击。为保持与管道的接触，当沿给定检测轨迹运动会产生过大接触力时，飞行器需要允许实际运动偏离该轨迹。

Let \(\mathcal F_w\), \(\mathcal F_b\), and \(\mathcal F_e\) denote the inertial, body, and environment frames, respectively. The position of the hexacopter in \(\mathcal F_w\) is \(p=[x,y,z]^{\rm T}\), and its attitude is described by the Euler angles \(\Phi=[\phi,\theta,\psi]^{\rm T}\). Treating the hexacopter and the contact device as a single rigid body, we obtain the Newton–Euler equations [2], [12]

分别以 \(\mathcal F_w\)、\(\mathcal F_b\) 和 \(\mathcal F_e\) 表示惯性坐标系、机体坐标系和环境坐标系。飞行器在 \(\mathcal F_w\) 中的位置为 \(p=[x,y,z]^{\rm T}\)，姿态由欧拉角 \(\Phi=[\phi,\theta,\psi]^{\rm T}\) 描述。将飞行器与接触装置视为一个刚体，依据 Newton–Euler 法得到系统动力学方程 [2], [12]

\[
H(q)\ddot q+C(q,\dot q)\dot q+G(q)=u-d_e,
\qquad
H(q)=\operatorname{diag}\{mI_3,J\},
\tag{1}
\]

where \(q=[p^{\rm T},\Phi^{\rm T}]^{\rm T}\in\mathbb R^6\), \(m\) and \(J\) are the total mass and inertia tensor, respectively, and \(H\) is symmetric positive definite. The matrix \(C\) and the vector \(G\) represent the Coriolis and gravitational terms, respectively. The generalized control input is \(u\in\mathbb R^6\). The external wrench \(d_e\) consists of an external force \(f_w\) and a moment \(\tau_w\), with

其中，\(q=[p^{\rm T},\Phi^{\rm T}]^{\rm T}\in\mathbb R^6\)，\(m\) 和 \(J\) 分别为系统总质量和惯量张量，\(H\) 为对称正定矩阵。矩阵 \(C\) 和向量 \(G\) 分别表示科氏项和重力项。广义控制输入为 \(u\in\mathbb R^6\)。外部力矢量 \(d_e\) 由外力 \(f_w\) 和外力矩 \(\tau_w\) 组成，满足

\[
d_e=
\begin{bmatrix}f_w\\ \tau_w\end{bmatrix},
\qquad
f_w=f_{\rm dis}+f_e,
\tag{2}
\]

where \(f_{\rm dis}\) is the disturbance force and \(f_e=[f_{e,x},f_{e,y},f_{e,z}]^{\rm T}\) is the force exerted by the hexacopter on the environment. Accordingly, the reaction force on the hexacopter enters (1) as \(-f_e\). We omit the arguments of \(H\), \(C\), and \(G\) hereafter.

其中，\(f_{\rm dis}\) 为扰动力，\(f_e=[f_{e,x},f_{e,y},f_{e,z}]^{\rm T}\) 为飞行器施加于环境的接触力。因此，环境作用于飞行器的反力在式 (1) 中以 \(-f_e\) 出现。下文省略 \(H\)、\(C\) 和 \(G\) 的自变量。

For a stationary environment, the contact force can be modeled as [31]

对于静止环境，接触力可建模为 [31]

\[
f_e=K_e(p-p_e)+D_e\dot p+M_e\ddot p,
\tag{3}
\]

where \(M_e,D_e,K_e\in\mathbb R^{3\times3}\) are the environmental inertia, damping, and stiffness matrices, respectively. The constant \(p_e\) is the position of the hexacopter at initial contact with zero contact force. We use (3) to analyze how the motion affects the interaction. The environmental parameters and \(p_e\) are unknown and are excluded from the computations of the learning law and the tracking controller.

其中，\(M_e,D_e,K_e\in\mathbb R^{3\times3}\) 分别为环境惯性、阻尼和刚度矩阵。常量 \(p_e\) 为飞行器刚好与环境接触且接触力为零时的位置。本文利用式 (3) 分析运动如何影响交互过程。环境参数及 \(p_e\) 均未知，学习律与跟踪控制器的计算均不需要这些量。

The mass and inertia tensor are known. The position \(p\), linear velocity \(v\), attitude \(\Phi\), and body angular velocity \(\Omega_b\) are available for feedback. The measured contact force is filtered before use. Although the contact force is measurable, the disturbance force and the total external wrench are unknown. We assume that the external wrench is bounded, with an unknown bound.

系统质量和惯量张量已知。位置 \(p\)、线速度 \(v\)、姿态 \(\Phi\) 和机体系角速度 \(\Omega_b\) 可用于反馈。测得的接触力经滤波后使用。尽管接触力可测，扰动力及总外部力矢量仍然未知。假设外部力矢量有界，但其上界未知。

Given a task trajectory \(p_t(t)\) over \([t_0,t_f]\) and a desired yaw angle \(\psi_c\), we seek a reference trajectory that balances the deviation from \(p_t\) against the contact force. We also seek a control input \(u\) that enables the hexacopter to track the resulting command in the presence of external forces and moments.

给定区间 \([t_0,t_f]\) 上的任务轨迹 \(p_t(t)\) 和期望偏航角 \(\psi_c\)，本文旨在求取一条参考轨迹，使运动对 \(p_t\) 的偏离与接触力之间取得平衡。同时，设计控制输入 \(u\)，使飞行器在外部力和力矩作用下跟踪由此生成的指令。

The two objectives are addressed on different time scales. After each inspection motion, the measured position and contact force are used to update the reference trajectory \(p_r\). During the motion, an admittance filter modifies \(p_r\) in response to the contact force and generates the position command \(p_c\). A command-filtered adaptive controller tracks the commanded pose \(q_c=[p_c^{\rm T},\Phi_c^{\rm T}]^{\rm T}\), where the commanded attitude \(\Phi_c\) is determined from the required translational input and \(\psi_c\).

上述两个目标分别在不同时间尺度上实现。每次检测运动结束后，根据实测位置和接触力更新参考轨迹 \(p_r\)。运动过程中，导纳滤波器根据接触力修正 \(p_r\)，生成位置指令 \(p_c\)。采用指令滤波自适应控制器跟踪指令位姿 \(q_c=[p_c^{\rm T},\Phi_c^{\rm T}]^{\rm T}\)，其中指令姿态 \(\Phi_c\) 由所需的平移控制输入和 \(\psi_c\) 确定。

## B. Reference Learning for Aerial Contact｜空中接触的参考轨迹学习

### 1) Interaction cost and admittance filter｜交互代价与导纳滤波器

When the prescribed trajectory extends into a stiff environment, a small increase in penetration can result in a large contact force. A reduction in penetration, in turn, increases the deviation from the prescribed trajectory. To account for both effects, we evaluate each motion using the quadratic interaction cost [14]

当给定轨迹伸入刚度较大的环境时，压入深度的少量增加便可能引起较大的接触力。减小压入深度又会增大运动对给定轨迹的偏离。为同时考虑这两种影响，采用二次型交互代价评价每次运动 [14]

\[
W=\int_{t_0}^{t_f}
\left[
(p-p_t)^{\rm T}\mathcal Q(p-p_t)
+f_e^{\rm T}\mathcal R f_e
\right]dt,
\tag{4}
\]

where \(\mathcal Q\) and \(\mathcal R\) are positive definite diagonal matrices. Increasing the relative weight of \(\mathcal Q\) places greater emphasis on following the task trajectory, whereas increasing that of \(\mathcal R\) penalizes contact forces more heavily. Evaluating the position error with respect to \(p_t\) retains the original inspection objective as the reference trajectory changes. Both terms in (4) can be evaluated from measurements without identifying the environment.

其中，\(\mathcal Q\) 和 \(\mathcal R\) 为正定对角矩阵。增大 \(\mathcal Q\) 的相对权重使代价更侧重任务轨迹跟踪，增大 \(\mathcal R\) 的相对权重则加重对接触力的惩罚。以 \(p_t\) 为基准计算位置误差，使参考轨迹改变后仍能依据原检测任务评价运动。式 (4) 中的两项均可由测量值计算，无需辨识环境。

An admittance filter converts the measured contact force into a displacement of the position command relative to the reference trajectory [9],

导纳滤波器将测得的接触力转换为位置指令相对于参考轨迹的位移 [9]，

\[
M_d(\ddot p_c-\ddot p_r)
+D_d(\dot p_c-\dot p_r)
+K_d(p_c-p_r)=-f_e,
\tag{5}
\]

where \(M_d,D_d,K_d\in\mathbb R^{3\times3}\) are fixed positive definite diagonal matrices specifying the desired inertia, damping, and stiffness, respectively. In free motion, \(p_c-p_r\) decays to zero. Under a constant contact force, the steady-state displacement is \(-K_d^{-1}f_e\).

其中，\(M_d,D_d,K_d\in\mathbb R^{3\times3}\) 为固定的正定对角矩阵，分别规定期望惯性、阻尼和刚度。自由运动时，\(p_c-p_r\) 衰减至零。在恒定接触力作用下，稳态位移为 \(-K_d^{-1}f_e\)。

For a fixed \(p_r\), (5) prescribes the same displacement response to a given force in environments of different stiffness. The force resulting from that displacement, however, depends on the environment through (3). Consequently, a reference trajectory selected for compliant contact in one environment can be conservative in another [8]. We retain the admittance parameters in (5) and adjust \(p_r\) across repeated motions using the cost in (4).

当 \(p_r\) 固定时，对于相同的接触力，式 (5) 在不同刚度的环境中规定了相同的位移响应。然而，该位移所产生的接触力又通过式 (3) 取决于环境。因此，为在某一环境中实现柔顺接触而选取的参考轨迹，在另一环境中可能过于保守 [8]。本文保持式 (5) 中的导纳参数不变，利用式 (4) 的代价在重复运动之间调整 \(p_r\)。

### 2) Parameterization of the reference trajectory｜参考轨迹参数化

To determine how the reference trajectory affects the interaction cost, consider ideal position tracking, \(p=p_c\). Substituting (3) into (5) gives

为确定参考轨迹如何影响交互代价，考虑理想位置跟踪情形，即 \(p=p_c\)。将式 (3) 代入式 (5)，得到

\[
\begin{aligned}
&(M_d+M_e)\ddot p+(D_d+D_e)\dot p
 +(K_d+K_e)p\\
&\qquad=M_d\ddot p_r+D_d\dot p_r+K_dp_r+K_ep_e .
\end{aligned}
\tag{6}
\]

For a given environment and initial conditions, (6) relates the motion \(p\) to \(p_r\). The motion determines the contact force through (3), and both quantities enter (4). Thus, parameterizing \(p_r\) provides a means of adjusting the interaction cost even when the coefficients of (6) are unknown.

在给定环境和初始条件下，式 (6) 建立了实际运动 \(p\) 与参考轨迹 \(p_r\) 之间的关系。实际运动通过式 (3) 决定接触力，二者共同进入式 (4)。因此，即使式 (6) 的系数未知，也可以通过参考轨迹参数化来调整交互代价。

We parameterize the reference trajectory using a minimum-jerk profile [35], [36],

采用最小加加速度曲线对参考轨迹进行参数化 [35], [36]，

\[
\begin{aligned}
p_r(t;\zeta)
&=p_t(t_0)+[p_t(t_f)-p_t(t_0)]\varrho(t)\zeta,\\
\varrho(t)&=10t_s^3-15t_s^4+6t_s^5,\\
t_s&=\frac{t-t_0}{t_f-t_0}.
\end{aligned}
\tag{7}
\]

The scalar \(\zeta\) scales the displacement from the initial task position while preserving the time profile. When \(p_t\) follows the same minimum-jerk profile, \(\zeta=1\) recovers \(p_t\). For a motion directed into the environment, \(0<\zeta<1\) moves the reference endpoint toward the initial position and reduces the prescribed penetration.

标量 \(\zeta\) 缩放从任务起点出发的位移，同时保持运动的时间曲线不变。当 \(p_t\) 采用相同的最小加加速度曲线时，取 \(\zeta=1\) 即可得到 \(p_t\)。对于朝向环境内部的运动，取 \(0<\zeta<1\) 会使参考轨迹终点向起点移动，从而减小参考轨迹规定的压入深度。

The dependence of \(p\) and \(f_e\) on \(\zeta\) allows us to express (4) as \(W(\zeta)\). The reference trajectory design problem within the family (7) is then

由于 \(p\) 和 \(f_e\) 随 \(\zeta\) 变化，式 (4) 可写为 \(W(\zeta)\)。在式 (7) 所定义的轨迹族内，参考轨迹设计问题可表述为

\[
\zeta^*=\arg\min_{\zeta}W(\zeta),
\qquad W^*=W(\zeta^*).
\tag{8}
\]

Equation (6) motivates this parameterization. In implementation, the cost is evaluated using the actual position and contact force, so that the evaluation also accounts for deviations from ideal tracking.

式 (6) 给出了采用该参数化方法的依据。实际计算代价时使用实测位置和接触力，因此代价评价也包含实际跟踪偏离理想跟踪所产生的影响。

### 3) Iteration-based reference learning｜基于迭代的参考轨迹学习

Let \(\zeta^j\) denote the reference parameter for the \(j\)th motion and \(W_j=W(\zeta^j)\) its measured cost. A desired evolution of the cost error is [37]

令 \(\zeta^j\) 表示第 \(j\) 次运动的参考轨迹参数，\(W_j=W(\zeta^j)\) 表示该次运动的实测代价。期望代价误差满足以下迭代关系 [37]

\[
W^*-W_{j+1}=\bar\delta(W^*-W_j),
\qquad |\bar\delta|<1.
\tag{9}
\]

This relation would yield \(W_j\to W^*\). Direct use of the cost error in (9) requires the unknown minimum \(W^*\). Following the use of repeated interactions to learn motion in unknown environments [15]–[17], we update the reference parameter with the measured cost,

上述关系可使 \(W_j\to W^*\)。直接使用式 (9) 中的代价误差需要已知最小代价 \(W^*\)。借鉴通过重复交互学习未知环境中运动的方法 [15]–[17]，本文利用实测代价更新参考轨迹参数，

\[
\zeta^{j+1}=\zeta^j-\epsilon^jW_j,
\tag{10}
\]

where \(\epsilon^j\) is the learning rate. The updated parameter determines the reference trajectory for the next motion through (7). To examine the effect of the learning rate, define the intertrial cost slope \(g(\zeta^j)\) by

其中，\(\epsilon^j\) 为学习率。更新后的参数通过式 (7) 确定下一次运动的参考轨迹。为分析学习率的作用，定义相邻两次运动之间的代价变化率 \(g(\zeta^j)\)，使其满足

\[
W_{j+1}=W_j+g(\zeta^j)(\zeta^{j+1}-\zeta^j).
\tag{11}
\]

**Proposition 1.** For two successive motions with distinct reference parameters, the update (10) yields

**性质 1.** 对于参考轨迹参数不同的相邻两次运动，采用更新律 (10) 可得

\[
W_{j+1}=[1-g(\zeta^j)\epsilon^j]W_j.
\tag{12}
\]

Consequently, if \(W_j>0\) and \(|1-g(\zeta^j)\epsilon^j|<1\), then \(W_{j+1}<W_j\).

因此，当 \(W_j>0\) 且 \(|1-g(\zeta^j)\epsilon^j|<1\) 时，有 \(W_{j+1}<W_j\)。

*Proof.* Substitution of (10) into (11) gives (12). The conclusion follows from the nonnegativity of (4). \(\square\)

*证明。* 将式 (10) 代入式 (11) 得到式 (12)。由式 (4) 的非负性即可得到上述结论。 \(\square\)

If the slope satisfies \(0<\underline g<g(\zeta^j)<\bar g\) with known bounds, the choice

如果代价变化率满足 \(0<\underline g<g(\zeta^j)<\bar g\)，且上下界已知，则可选取

\[
\epsilon^j=\frac{\mu}{\bar g},
\qquad 0<\mu\leq1,
\tag{13}
\]

which gives \(0<1-g(\zeta^j)\epsilon^j<1\). In an unknown environment, the slope for the next motion is unavailable when \(\zeta^{j+1}\) is computed. Its magnitude can be estimated from two completed motions. Denoting this estimate by \(\widehat{|g|}_j\), we obtain

此时 \(0<1-g(\zeta^j)\epsilon^j<1\)。在未知环境中，计算 \(\zeta^{j+1}\) 时尚无法获得下一次运动对应的代价变化率。其幅值可由两次已完成的运动估计。以 \(\widehat{|g|}_j\) 表示该估计值，则有

\[
\widehat{|g|}_j=
\left|
\frac{W_{j-1}-W_{j-2}}
{\zeta^{j-1}-\zeta^{j-2}}
\right|,
\qquad
\epsilon^j=\frac{\mu}{\widehat{|g|}_j}.
\tag{14}
\]

For a given cost, (14) reduces the parameter increment when the measured cost varies rapidly with the reference parameter. The estimate requires distinct previous parameters and a nonzero cost difference.

在代价相同的情况下，若实测代价随参考轨迹参数变化较快，式 (14) 会减小参数更新的幅度。该估计要求此前两次运动的参数不同，且代价差非零。

**Remark 1.** The magnitude estimate in (14) gives a positive learning rate. For \(W_j>0\), (10) therefore decreases \(\zeta\). This direction reduces the cost when the intertrial slope is positive and the step satisfies Proposition 1. If the sign is unknown, additional trials can be used to determine it [38]. Moreover, (12) describes the change in \(W_j\) itself. For \(W^*>0\), the corresponding cost error satisfies

**注 1。** 式 (14) 的幅值估计给出正学习率。因此，当 \(W_j>0\) 时，式 (10) 使 \(\zeta\) 减小。若相邻运动之间的代价变化率为正，且步长满足性质 1，则这一更新方向可降低代价。当变化率符号未知时，可通过附加试验确定其符号 [38]。此外，式 (12) 描述的是 \(W_j\) 本身的变化。当 \(W^*>0\) 时，相应的代价误差满足

\[
\begin{aligned}
W_{j+1}-W^*
={}&[1-g(\zeta^j)\epsilon^j](W_j-W^*)\\
&-g(\zeta^j)\epsilon^jW^* .
\end{aligned}
\tag{15}
\]

Thus, Proposition 1 establishes a condition for a decrease in cost between successive motions. Convergence to an unknown positive minimum requires an additional argument.

因此，性质 1 给出了相邻两次运动之间代价下降的条件。代价收敛至未知的正最小值仍需进一步论证。

## C. Command-Filtered Adaptive Tracking Control｜指令滤波自适应跟踪控制

The admittance filter generates a position command that depends on the measured contact force. Tracking this command requires the controller to accommodate the reaction force as well as the other external forces and moments in (1). We use command-filtered backstepping to generate the velocity command and introduce a scalar adaptive estimate to account for the unknown external wrench.

导纳滤波器生成随实测接触力变化的位置指令。为跟踪这一指令，控制器需要同时处理接触反力及式 (1) 中的其他外部力和力矩。本文采用指令滤波反步法生成速度指令，并引入标量自适应估计，以处理未知外部力矢量的影响。

### 1) Virtual control and filter error compensation｜虚拟控制与滤波误差补偿

Define the pose and velocity errors as

定义位姿误差与速度误差为

\[
z_1=q-\bar\alpha_1,\qquad \bar\alpha_1=q_c,
\qquad
z_2=\dot q-\bar\alpha_2,
\tag{16}
\]

where \(\bar\alpha_2\) is the filtered output of the virtual control \(\alpha_1\). In conventional backstepping [24], [25], the velocity error dynamics require differentiation of the virtual control, which increases the complexity of the control law [26]. We obtain \(\bar\alpha_2\) and its derivative from the first-order command filter [27]–[29]

其中，\(\bar\alpha_2\) 为虚拟控制量 \(\alpha_1\) 的滤波输出。在传统反步法 [24], [25] 中，建立速度误差动力学需要对虚拟控制量求导，从而增加控制律的复杂度 [26]。本文通过一阶指令滤波器直接得到 \(\bar\alpha_2\) 及其导数 [27]–[29]

\[
\sigma\dot{\bar\alpha}_2+\bar\alpha_2=\alpha_1,
\qquad
\bar\alpha_2(0)=\alpha_1(0),
\qquad \sigma>0.
\tag{17}
\]

The filter provides \(\dot{\bar\alpha}_2=(\alpha_1-\bar\alpha_2)/\sigma\), but introduces the error \(\bar\alpha_2-\alpha_1\) into the pose error dynamics,

该滤波器给出 \(\dot{\bar\alpha}_2=(\alpha_1-\bar\alpha_2)/\sigma\)，同时在位姿误差动力学中引入滤波误差 \(\bar\alpha_2-\alpha_1\)，

\[
\dot z_1=z_2+(\bar\alpha_2-\alpha_1)
+\alpha_1-\dot q_c.
\tag{18}
\]

To remove this error from the compensated pose error dynamics, define \(s_1=z_1-\chi_1\) and \(s_2=z_2-\chi_2\), where the compensation signals satisfy

为消除该误差对补偿后位姿误差动力学的直接影响，定义 \(s_1=z_1-\chi_1\) 和 \(s_2=z_2-\chi_2\)，其中补偿信号满足

\[
\begin{aligned}
\dot\chi_1={}&-K_1\chi_1+(\bar\alpha_2-\alpha_1)+\chi_2
-\frac{a_1\chi_1}{\sqrt{\|\chi_1\|^2+\eta_1^2}},\\
\dot\chi_2={}&-H^{-1}K_2\chi_2
-H^{-1}\frac{a_2\chi_2}{\sqrt{\|\chi_2\|^2+\eta_2^2}},\\
\chi_1(0)={}&\chi_2(0)=0_6 .
\end{aligned}
\tag{19}
\]

Here, \(K_1,K_2\in\mathbb R^{6\times6}\) are positive definite diagonal gain matrices, and \(a_i,\eta_i>0\) for \(i=1,2\). Subtracting \(\dot\chi_1\) from (18) eliminates the filter error and gives

其中，\(K_1,K_2\in\mathbb R^{6\times6}\) 为正定对角增益矩阵，且 \(a_i,\eta_i>0\)，\(i=1,2\)。由式 (18) 减去 \(\dot\chi_1\)，消去滤波误差，得到

\[
\dot s_1=s_2+\alpha_1-\dot q_c+K_1\chi_1
+\frac{a_1\chi_1}{\sqrt{\|\chi_1\|^2+\eta_1^2}} .
\tag{20}
\]

We choose the virtual control as

选取虚拟控制律为

\[
\alpha_1=-K_1z_1
-\frac{a_1\chi_1}{\sqrt{\|\chi_1\|^2+\eta_1^2}}
+\dot q_c .
\tag{21}
\]

The second term in (21) cancels the last term in (20), yielding \(\dot s_1=-K_1s_1+s_2\). For \(V_1=\tfrac12s_1^{\rm T}s_1\), it follows that

式 (21) 的第二项抵消式 (20) 的末项，从而得到 \(\dot s_1=-K_1s_1+s_2\)。取 \(V_1=\tfrac12s_1^{\rm T}s_1\)，则有

\[
\dot V_1=-s_1^{\rm T}K_1s_1+s_1^{\rm T}s_2.
\tag{22}
\]

The remaining cross term couples the compensated pose and velocity errors and is accounted for in the design of \(u\).

余下的交叉项反映了补偿后位姿误差与速度误差之间的耦合，以下在设计 \(u\) 时对其进行处理。

### 2) Adaptive compensation for the external wrench｜外部力矢量的自适应补偿

From (1), (16), and (19), the compensated velocity error satisfies

由式 (1)、(16) 和 (19)，补偿后的速度误差满足

\[
\begin{aligned}
H\dot s_2={}&u-C\dot q-G+K_2\chi_2
+\frac{a_2\chi_2}{\sqrt{\|\chi_2\|^2+\eta_2^2}}\\
&-d_e-H\dot{\bar\alpha}_2 .
\end{aligned}
\tag{23}
\]

Combining (22) with the derivative of \(\tfrac12s_2^{\rm T}Hs_2\) gives the term \(s_2^{\rm T}(s_1-d_e-H\dot{\bar\alpha}_2)\). Direct cancellation of this term would require the total external wrench. The force sensor provides only the contact contribution to the external force in (2). To handle the remaining uncertainty with a single adaptive parameter, we write

将式 (22) 与 \(\tfrac12s_2^{\rm T}Hs_2\) 的导数合并，得到项 \(s_2^{\rm T}(s_1-d_e-H\dot{\bar\alpha}_2)\)。直接抵消该项需要已知总外部力矢量，而力传感器仅能提供式 (2) 中外力的接触分量。为利用单个自适应参数处理其余不确定性，将上述项中的向量写为

\[
\begin{aligned}
\Pi&=\left[I_6,\ \operatorname{diag}\{d_e\},\ H\right]^{\rm T}
\in\mathbb R^{18\times6},\\
\Psi&=\left[s_1^{\rm T},-\mathbf 1_6^{\rm T},
-\dot{\bar\alpha}_2^{\rm T}\right]^{\rm T}
\in\mathbb R^{18},\\
\Pi^{\rm T}\Psi&=s_1-d_e-H\dot{\bar\alpha}_2 ,
\end{aligned}
\tag{24}
\]

where \(\mathbf 1_6\) is the six-dimensional vector of ones. The vector \(\Psi\) is available from the compensated error and the command filter. Since \(H\) is constant and \(d_e\) is bounded, the unknown scalar \(\lambda=\sup_{t\geq0}\|\Pi\|\) is finite.

其中，\(\mathbf 1_6\) 为六维全 1 向量。向量 \(\Psi\) 可由补偿后的误差和指令滤波器输出计算得到。由于 \(H\) 为常量且 \(d_e\) 有界，未知标量 \(\lambda=\sup_{t\geq0}\|\Pi\|\) 有限。

**Lemma 1.** For any \(s_2\), \(\Psi\), and \(\eta_2>0\),

**引理 1。** 对任意 \(s_2\)、\(\Psi\) 及 \(\eta_2>0\)，有

\[
\begin{aligned}
s_2^{\rm T}\Pi^{\rm T}\Psi
&\leq\lambda s_2^{\rm T}\varepsilon+\eta_2\lambda,\\
\varepsilon
&=\frac{s_2\Psi^{\rm T}\Psi}
{\sqrt{\|s_2\|^2\|\Psi\|^2+\eta_2^2}} .
\end{aligned}
\tag{25}
\]

*Proof.* Let \(r=\|s_2\|\|\Psi\|\). The norm inequality gives \(s_2^{\rm T}\Pi^{\rm T}\Psi\leq\lambda r\). For \(r\geq0\) and \(\eta>0\),

*证明。* 令 \(r=\|s_2\|\|\Psi\|\)。由范数不等式可得 \(s_2^{\rm T}\Pi^{\rm T}\Psi\leq\lambda r\)。对于 \(r\geq0\) 和 \(\eta>0\)，有

\[
0\leq r-\frac{r^2}{\sqrt{r^2+\eta^2}}
\leq r-\frac{r^2}{r+\eta}
=\frac{\eta r}{r+\eta}<\eta .
\tag{26}
\]

Taking \(\eta=\eta_2\) and using \(s_2^{\rm T}\varepsilon=r^2/\sqrt{r^2+\eta_2^2}\) proves (25). \(\square\)

取 \(\eta=\eta_2\)，并利用 \(s_2^{\rm T}\varepsilon=r^2/\sqrt{r^2+\eta_2^2}\)，即得式 (25)。 \(\square\)

Let \(\hat\lambda\) be the estimate of \(\lambda\) and \(\tilde\lambda=\lambda-\hat\lambda\). Consider the Lyapunov function

令 \(\hat\lambda\) 为 \(\lambda\) 的估计值，\(\tilde\lambda=\lambda-\hat\lambda\)。选取 Lyapunov 函数

\[
V_2=V_1+\frac12s_2^{\rm T}Hs_2
+\frac{1}{2\gamma}\tilde\lambda^2,
\qquad \gamma>0 .
\tag{27}
\]

Using (22)–(25) and separating \(\lambda\) into its estimate and estimation error, we obtain

利用式 (22)–(25)，并将 \(\lambda\) 分解为估计值与估计误差，得到

\[
\begin{aligned}
\dot V_2\leq{}&
-s_1^{\rm T}K_1s_1\\
&+s_2^{\rm T}\left(
u-C\dot q-G+K_2\chi_2+
\frac{a_2\chi_2}{\sqrt{\|\chi_2\|^2+\eta_2^2}}
\right)\\
&+\hat\lambda s_2^{\rm T}\varepsilon
+\tilde\lambda\left(
s_2^{\rm T}\varepsilon-\frac1\gamma\dot{\hat\lambda}
\right)+\eta_2\lambda .
\end{aligned}
\tag{28}
\]

The two terms containing \(\hat\lambda\) and \(\tilde\lambda\) in (28) suggest a robust control term and an adaptation law, respectively. With \(\xi_2=\hat\lambda\varepsilon\), we choose

式 (28) 中分别包含 \(\hat\lambda\) 和 \(\tilde\lambda\) 的两项为鲁棒控制项与自适应律的设计提供了依据。令 \(\xi_2=\hat\lambda\varepsilon\)，选取

\[
\begin{aligned}
u=\alpha_2={}&-K_2z_2+C\dot q+G
-\frac{a_2\chi_2}{\sqrt{\|\chi_2\|^2+\eta_2^2}}\\
&-\frac{s_2\,\xi_2^{\rm T}\xi_2}
{\sqrt{\|s_2\|^2\|\xi_2\|^2+\eta_2^2}},
\end{aligned}
\tag{29}
\]

\[
\dot{\hat\lambda}
=\gamma s_2^{\rm T}\varepsilon-\gamma\eta_2\hat\lambda .
\tag{30}
\]

The velocity feedback in (29) combines with \(K_2\chi_2\) in (28) to give \(-K_2s_2\). The last term in (29) bounds the contribution of \(\hat\lambda s_2^{\rm T}\varepsilon\) to \(\dot V_2\) by a residual of at most \(\eta_2\), as follows from (26) with \(r=\|s_2\|\|\xi_2\|\). The first term in (30) cancels the product \(\tilde\lambda s_2^{\rm T}\varepsilon\), and the second introduces leakage into the parameter update. Substitution into (28) gives

式 (29) 中的速度反馈项与式 (28) 中的 \(K_2\chi_2\) 合并得到 \(-K_2s_2\)。在式 (26) 中取 \(r=\|s_2\|\|\xi_2\|\) 可知，式 (29) 的末项使 \(\hat\lambda s_2^{\rm T}\varepsilon\) 对 \(\dot V_2\) 的贡献至多剩下 \(\eta_2\) 的余量。式 (30) 的第一项抵消乘积 \(\tilde\lambda s_2^{\rm T}\varepsilon\)，第二项在参数更新中引入泄漏项。代入式 (28) 得

\[
\dot V_2\leq
-s_1^{\rm T}K_1s_1-s_2^{\rm T}K_2s_2
+\eta_2(1+\lambda)
+\eta_2\tilde\lambda\hat\lambda .
\tag{31}
\]

The controller thus adapts one scalar associated with the bound in (25). The individual components of \(d_e\) need not be reconstructed. The measured contact force enters the admittance filter and the interaction cost, while (29)–(30) use the tracking and compensation signals.

因此，控制器只需对式 (25) 中与上界有关的一个标量进行自适应估计，无需重构 \(d_e\) 的各个分量。实测接触力用于导纳滤波器和交互代价计算，式 (29)–(30) 则利用跟踪误差及补偿信号进行计算。

### 3) Thrust, moments, and commanded attitude｜推力、力矩与指令姿态

The hexacopter generates a total thrust \(f\) and a moment vector \(\tau\in\mathbb R^3\). The vertical and rotational components of \(u\) determine these inputs through [12], [30]

六旋翼飞行器产生总推力 \(f\) 和力矩向量 \(\tau\in\mathbb R^3\)。广义输入 \(u\) 的竖直分量和转动分量通过以下关系确定上述输入 [12], [30]

\[
\begin{bmatrix}f\\ \tau\end{bmatrix}
=
\begin{bmatrix}
R_{b,w}(3,3)&0_{1\times3}\\
0_{3\times1}&T_b^{\rm T}
\end{bmatrix}^{-1}
\begin{bmatrix}
u(3)\\u(4)\\u(5)\\u(6)
\end{bmatrix},
\tag{32}
\]

where \(R_{b,w}\in SO(3)\) maps body-frame coordinates to the inertial frame, \(T_b\) relates the Euler angle rates to \(\Omega_b\), and \(u(i)\) denotes the \(i\)th element of \(u\). The horizontal components of \(u\) are realized by inclining the thrust vector. For the prescribed yaw angle \(\psi_c\), the commanded roll and pitch angles are [12], [30]

其中，\(R_{b,w}\in SO(3)\) 为从机体系到惯性系的旋转矩阵，\(T_b\) 为欧拉角速率与 \(\Omega_b\) 之间的变换矩阵，\(u(i)\) 表示 \(u\) 的第 \(i\) 个元素。通过倾斜推力向量实现 \(u\) 的水平分量。对于给定偏航角 \(\psi_c\)，指令滚转角和俯仰角为 [12], [30]

\[
\begin{aligned}
\phi_c&=\sin^{-1}\left(
\frac{u(1)\sin\psi_c-u(2)\cos\psi_c}{f}
\right),\\
\theta_c&=\tan^{-1}\left(
\frac{u(1)\cos\psi_c+u(2)\sin\psi_c}{u(3)}
\right).
\end{aligned}
\tag{33}
\]

The resulting \(\Phi_c=[\phi_c,\theta_c,\psi_c]^{\rm T}\) completes the pose command in (16). Equations (32)–(33) apply where \(R_{b,w}(3,3)\neq0\), \(T_b\) is nonsingular, \(u(3)\neq0\), and the argument of the inverse sine lies in \([-1,1]\).

由此得到的 \(\Phi_c=[\phi_c,\theta_c,\psi_c]^{\rm T}\) 与位置指令共同构成式 (16) 中的指令位姿。式 (32)–(33) 的适用条件为 \(R_{b,w}(3,3)\neq0\)、\(T_b\) 非奇异、\(u(3)\neq0\)，且反正弦函数的自变量位于 \([-1,1]\) 内。

## D. Boundedness of the Tracking Errors｜跟踪误差有界性

**Theorem 1.** Consider the rigid-body dynamics (1) with the command filter (17), the compensation system (19), the virtual control (21), and the adaptive controller (29)–(30). Suppose that \(\lambda<\infty\) and that the command filter error satisfies \(\|\bar\alpha_2-\alpha_1\|\leq a_0\). Let \(K_1,K_2\) be positive definite diagonal matrices satisfying

**定理 1。** 考虑采用指令滤波器 (17)、补偿系统 (19)、虚拟控制律 (21) 和自适应控制器 (29)–(30) 的刚体动力学系统 (1)。假设 \(\lambda<\infty\)，且指令滤波误差满足 \(\|\bar\alpha_2-\alpha_1\|\leq a_0\)。取正定对角矩阵 \(K_1,K_2\)，使其满足

\[
\mu_{\min}\{K_1\}\mu_{\min}\{K_2\}>\frac14,
\qquad a_1>a_0,
\tag{34}
\]

where \(\mu_{\min}\{\cdot\}\) denotes the smallest eigenvalue. For \(a_2,\eta_1,\eta_2,\sigma,\gamma>0\), the tracking errors \(z_1,z_2\), compensation signals \(\chi_1,\chi_2\), and parameter estimation error \(\tilde\lambda\) are ultimately bounded along the closed-loop solutions.

其中，\(\mu_{\min}\{\cdot\}\) 表示最小特征值。当 \(a_2,\eta_1,\eta_2,\sigma,\gamma>0\) 时，沿闭环系统解的跟踪误差 \(z_1,z_2\)、补偿信号 \(\chi_1,\chi_2\) 和参数估计误差 \(\tilde\lambda\) 最终有界。

*Proof.* We first establish boundedness of the compensated errors and the parameter estimation error. Since

*证明。* 首先证明补偿后的误差及参数估计误差有界。由

\[
\tilde\lambda\hat\lambda
=\tilde\lambda(\lambda-\tilde\lambda)
\leq-\frac12\tilde\lambda^2+\frac12\lambda^2,
\tag{35}
\]

it follows from (27) and (31) that

结合式 (27) 和 (31)，可得

\[
\dot V_2\leq-k_VV_2+c_V,
\tag{36}
\]

where

其中，

\[
\begin{aligned}
k_V&=\min\left\{
\mu_{\min}\{2K_1\},
\mu_{\min}\{2H^{-1}K_2\},
\gamma\eta_2
\right\},\\
c_V&=\eta_2\left(1+\lambda+\frac{\lambda^2}{2}\right).
\end{aligned}
\tag{37}
\]

Integrating (36) yields [12]

对式 (36) 积分得到 [12]

\[
V_2(t)\leq
\left(V_2(0)-\frac{c_V}{k_V}\right)e^{-k_Vt}
+\frac{c_V}{k_V}.
\tag{38}
\]

Since \(H\) is positive definite, (38) establishes ultimate boundedness of \(s_1,s_2\), and \(\tilde\lambda\).

由于 \(H\) 正定，式 (38) 表明 \(s_1,s_2\) 和 \(\tilde\lambda\) 最终有界。

To bound the compensation signals, consider

为确定补偿信号的界，取

\[
V=\frac12\chi_1^{\rm T}\chi_1
+\frac12\chi_2^{\rm T}H\chi_2 .
\tag{39}
\]

Differentiating (39) along (19), applying the filter error bound, and using (26) for each compensation signal give

沿式 (19) 对式 (39) 求导，利用滤波误差上界，并对两个补偿信号分别应用式 (26)，得到

\[
\begin{aligned}
\dot V\leq{}&
-\chi_1^{\rm T}K_1\chi_1-\chi_2^{\rm T}K_2\chi_2
+\chi_1^{\rm T}\chi_2\\
&-(a_1-a_0)\|\chi_1\|-a_2\|\chi_2\|\\
&+a_1\eta_1+a_2\eta_2 .
\end{aligned}
\tag{40}
\]

Define

定义

\[
N=
\begin{bmatrix}
\mu_{\min}\{K_1\}&-\tfrac12\\
-\tfrac12&\mu_{\min}\{K_2\}
\end{bmatrix}.
\tag{41}
\]

Condition (34) ensures that \(N\) is positive definite. Since \(a_1>a_0\) and \(a_2>0\), (40) implies

条件 (34) 保证 \(N\) 正定。由于 \(a_1>a_0\) 且 \(a_2>0\)，由式 (40) 可得

\[
\dot V\leq
-\mu_{\min}\{N\}
\left(\|\chi_1\|^2+\|\chi_2\|^2\right)
+a_1\eta_1+a_2\eta_2 .
\tag{42}
\]

Thus, \(\dot V\) is negative whenever the squared norm of the compensation signals exceeds \((a_1\eta_1+a_2\eta_2)/\mu_{\min}\{N\}\). The positive definiteness of (39) and the bound in (42) establish ultimate boundedness of \(\chi_1,\chi_2\). Finally, \(z_1=s_1+\chi_1\) and \(z_2=s_2+\chi_2\) give the claimed bounds on the tracking errors. \(\square\)

因此，当补偿信号的范数平方之和超过 \((a_1\eta_1+a_2\eta_2)/\mu_{\min}\{N\}\) 时，\(\dot V\) 为负。由式 (39) 的正定性及式 (42) 的界可知，\(\chi_1,\chi_2\) 最终有界。最后，利用 \(z_1=s_1+\chi_1\) 和 \(z_2=s_2+\chi_2\) 即可得到跟踪误差的有界性。 \(\square\)

Theorem 1 bounds the deviation of the hexacopter from the commanded pose under a bounded external wrench whose magnitude is unknown to the controller. The residual terms in (38) and (42) depend on the smoothing parameters and the external wrench bound. For fixed positive smoothing parameters, these inequalities establish an ultimate bound on the pose error. They leave open the question of asymptotic convergence to zero. The ideal tracking relation used in (6) therefore serves to motivate reference learning, while the measured cost in (4) evaluates the interaction achieved by the closed-loop system.

定理 1 给出了飞行器在有界外部力矢量作用下相对于指令位姿的偏差范围，控制器无需预先知道该外部力矢量的幅值上界。式 (38) 和 (42) 中的余项与平滑参数及外部力矢量上界有关。对于固定的正平滑参数，这些不等式能够给出位姿误差的最终界，误差是否渐近收敛至零仍需进一步证明。因此，式 (6) 中的理想跟踪关系用于说明参考轨迹学习的依据，而式 (4) 的实测代价用于评价闭环系统实际实现的交互性能。

---

# 中文逻辑提纲

**核心论点。** 在环境动力学未知的空中接触任务中，通过实测交互代价逐次调整导纳滤波器的参考轨迹，再由结合滤波误差补偿和单参数自适应的跟踪控制器处理外部力与力矩的影响。前者决定如何改变检测运动，后者决定如何执行修正后的运动。

方法部分围绕三个需要详细解释的设计展开，即交互代价到参考参数的映射、依据相邻运动代价变化调整学习率、指令滤波与单参数自适应补偿的结合。刚体动力学、最小加加速度曲线及控制量分配作为已有模块处理。

| 步骤 | 内容与承接关系 | 证据 | 写作范例与位置 |
|---|---|---|---|
| A1 | 从管道检测的持续接触要求出发，说明任务轨迹与接触力之间的矛盾 | 实验／装置与任务说明，材料 (a)、(f) | M04，方法总览 |
| A2 | 给出刚体动力学，分解接触力、扰动力和外力矩，明确力的方向 | 文献 [2], [12]，材料 (a) | M01，问题模型 |
| A3 | 引入静止环境模型，区分分析模型、可测信号与未知量 | 文献 [31]，材料 (a)、(b) | M01，已知与未知 |
| A4 | 提出参考轨迹设计与位姿跟踪两个目标，交代迭代更新和连续控制的连接 | 证明／材料 (c) 信号关系 | M04，组件分工 |
| B1 | 从压入量与接触力的关系引出以任务轨迹为基准的交互代价 | 文献 [14]，材料 (c) 代价式 | B07，目标与代价权衡 |
| B2 | 给出导纳滤波器，利用稳态位移说明固定导纳的作用及调整参考轨迹的理由 | 文献 [8], [9]，证明／式 (5) | M01、M08，已有方法与设计理由 |
| B3 | 在理想跟踪下合并导纳与环境方程，确定参考轨迹如何影响运动、力和代价 | 证明／材料 (c) 合成方程 | M06，从前一结果继续 |
| B4 | 用最小加加速度曲线将轨迹设计化为标量寻优，说明参数的几何意义 | 文献 [35], [36]，证明／式 (7) | M03，学习对象与参数 |
| B5 | 给出期望代价误差收缩关系，引出最小代价未知时采用的实测代价更新律 | 文献 [15]–[17], [37]，材料 (c) | M01、M03，理想关系与实际更新 |
| B6 | 从相邻代价关系推导单步下降条件，分别说明已知界和历史差分下的学习率计算 | 证明／式 (10)–(14)，文献 [38] | M03、M08，数据到更新 |
| B7 | 区分代价下降与最优代价收敛，指出变化率符号及非零最小值的影响 | 证明／式 (12)、(15) | M14，结论边界 |
| C1 | 从位姿跟踪需求出发，引入虚拟控制滤波，显式暴露滤波误差 | 文献 [24]–[29]，材料 (c) | M06、M13，暴露未处理项 |
| C2 | 构造补偿信号，从误差动力学消去滤波误差，留下位姿与速度交叉项 | 证明／式 (18)–(22) | M11，辅助量及其用途 |
| C3 | 合并速度误差动力学，指出直接抵消要求已知总外部力矢量 | 证明／式 (22)–(24) | M01，理想补偿的障碍 |
| C4 | 将未知项整理为矩阵与可计算向量，借助范数不等式转为单个未知标量 | 证明／材料 (d) 性质 2 | M11、M13，未知量到可计算量 |
| C5 | 根据 Lyapunov 导数中的估计项和估计误差项分别构造鲁棒项与自适应律 | 证明／式 (27)–(31) | M13，依据未处理项构造控制律 |
| C6 | 将广义输入映射为推力、力矩与指令姿态，闭合位姿指令关系 | 文献 [12], [30]，材料 (c) | B04，计算结果的下游用途 |
| D1 | 将增益、滤波误差及外部力矢量的条件与最终有界结论放在同一定理中 | 证明／材料 (d) 定理 1 的不等式 | B08，定理陈述 |
| D2 | 分别证明补偿后误差、参数估计误差及补偿信号最终有界，再恢复原误差 | 证明／式 (35)–(42)，文献 [12] | M13，证明结构 |
| D3 | 根据非零余项限定保证范围，回接参考学习所采用的理想跟踪条件 | 证明／式 (38)、(42) | M14，定理意义与边界 |

### 不写入 Method 正文的材料

- **仿真参数及场景。** 质量、惯量、增益取值、环境刚度、运动起止位置及权重比较，置于仿真设置。
- **实验平台及配置。** 电机型号、桨叶规格、齿轮传动比、计算平台、通信方式、控制频率和具体传感器型号，置于实验平台介绍。
- **实验任务和结果。** 管道尺寸、装置倾角、运动时间、具体迭代效果，置于实验设计与结果分析。
- **方法类别综述。** 力/位混合控制、阻抗控制、PID、模糊控制和预测控制等路线的系统比较，置于引言或相关工作。
- **未实际采用的环境模型变体。** 简化模型及其具体仿真用途在相应仿真段落说明，正文保留用于建立依赖关系的一般模型。

---

# 自查与待核实事项

## 1. 科学结论核查

事实材料中有两处结论强于所给公式能够直接支持的范围。正文保留了设计公式，并相应收紧结论。

### （1）学习律尚未证明收敛到未知最小代价

材料给出的更新律为

\[
\zeta^{j+1}=\zeta^j-\epsilon^jW_j.
\]

结合相邻运动的代价关系，直接得到

\[
W_{j+1}=(1-g_j\epsilon^j)W_j.
\]

因此，所给收缩条件作用于代价本身。最优性误差中还存在

\[
-g_j\epsilon^jW^*
\]

这一附加项。除非另有条件消除或控制该项，否则无法由现有关系推出式 (9) 所要求的误差收缩。

此外，即使每步均有 \(|1-g_j\epsilon^j|<1\)，逐步严格收缩也不自动保证无限次迭代后收敛至零，还需要相应的累积收缩条件。

正文因而将性质 1 表述为**相邻运动之间代价下降的充分条件**，保留最小化问题作为设计目标。

### （2）现有 Lyapunov 证明支持最终有界

材料的主要不等式给出

\[
\limsup_{t\to\infty}V_2(t)
\leq\frac{c_V}{k_V},
\qquad
c_V=\eta_2\left(1+\lambda+\frac{\lambda^2}{2}\right).
\]

在固定正平滑参数下，右端为正。补偿系统也保留了 \(a_1\eta_1+a_2\eta_2\) 的正余项。

因此，现有证明支持跟踪误差最终有界，尚不足以证明任意初值下 \(q-q_c\to0\)。正文将定理的保证对象限定为证明明确覆盖的误差和补偿信号，并保留理想跟踪作为建立式 (6) 时的分析条件。

## 2. 实现可复现性核查

以下计算细节在材料中没有完整给出，未自行补设。

| 待核实事项 | 对方法的影响 |
|---|---|
| 学习率初始化 | 式 (14) 需要两次已完成且参数不同的运动，最初几次更新的学习率仍需说明 |
| 差分退化处理 | 当历史参数相同或历史代价差为零时，式 (14) 无法直接计算 |
| 更新方向 | 取变化率绝对值只能提供幅值，负变化率区间内正学习率可能使代价增大 |
| 参考轨迹学习的停止规则 | 若最小代价为正，式 (10) 在最优点仍可能产生非零更新 |
| 指令姿态及其导数 | 式 (21) 需要 \(\dot q_c\)，而式 (33) 又由控制输入生成指令姿态，需要说明实际计算顺序与导数获取方式 |
| 自适应参数初值 | 材料给出 \(\dot{\hat\lambda}\)，未给出具体初始估计 |
| 滤波误差上界 | 定理需要 \(a_1>a_0\)，现有仿真参数未明确提供 \(a_0\) 的验证 |
| 第二补偿信号 | 在给出的齐次动力学及 \(\chi_2(0)=0_6\) 下，\(\chi_2\equiv0\) 是其解，建议核对是否另有驱动项 |

这些问题影响完整复现或更强理论结论的成立。正文没有将可能的处理方案写成已经实施的设计。

## 3. 表达及结构核查

- 已区分任务轨迹 \(p_t\)、参考轨迹 \(p_r\)、位置指令 \(p_c\) 和实际位置 \(p\)。
- 已统一接触力方向及其在刚体动力学和导纳方程中的负号。
- 已区分实测接触力、未知总外部力矢量及标量上界估计。
- 已区分学习率 \(\epsilon^j\) 与自适应控制信号 \(\varepsilon\)。
- 保留了历史代价差分使用的 \(j-1,j-2\) 下标，并将其明确写为估计值。
- 已将已有模型、导纳滤波、最小加加速度曲线和指令滤波技术的引文放在对应公式附近。
- 已按设计依赖关系组织正文，避免把仿真结果、实验评价或缺失信息的猜测写入方法。
- 中文逐段覆盖英文正文，公式、命题、引理、定理及证明共用编号。

---

# 材料接触与论文辨认声明

**是否辨认出论文：** 未能可靠辨认出具体论文题名、作者及发表信息。没有根据技术细节进一步检索或核实论文身份。

**写作前是否接触额外科学提示或参考答案：** 没有。科学事实仅来自指定提交中的 `analysis/gpt-audit-20261231/method/whole/input2.md`。写作指导仅来自另一指定提交中的 `SKILL.md`、`sections/method.md`、`sections/body.md`、`expression.md` 及两个获准选读的范例文件。范例用于学习段落组织和表达，未作为本研究的科学依据。

上文关于学习收敛、最终有界和计算退化的说明，均由所给公式直接核查得到。未访问仓库中的其他事实、试验或评价文件，未检索原文或参考答案，未修改仓库。

## 整节独立原文审核（旧→新）

**总评选 B，内容与逻辑选 B，表达选 B。两稿均未达到同类优秀 T-RO／IJRR 方法章节的整体水平。** B 的优势在于读者更容易沿着公式复原算法，并知道各项结论在什么条件下成立。两稿的核心科学内容相同，56 个独立陈列公式逐一比较均一致，附录除数学排版外也一致。

## 一、按指定次序独立阅读

### A 的阅读记录

- **任务与观测。** 固定工件上反复换路径扫描，已知粗略几何和未来名义路径，希望修正轴向参考以维持恒力。实际相对位移 \(z\) 与参考修正 \(u\) 有区别。式 (2)–(3) 先给出理想解，式 (4) 说明一次接触只能约束截距与刚度的一种线性组合。
- **学习。** 式 (5)–(12) 用共同锚点传递跨区域信息，保留块内条件残差。式 (13)–(16) 将相关观测白化后增量更新。式 (17)–(20) 再用查询块的数据纠正局部预测。至此能解释未访问区域为何也有预测。
- **推断与控制。** 式 (21)–(22) 证明固定模型下指定方向的后验方差不增。式 (23)–(26) 从预测的二阶矩得到静态最优位移，刚度均值投影后使用调整过的准则。式 (27)–(35) 处理已提交指令、伺服延迟和节点平滑，输出待修订的参考序列。
- **读完仍需查证。** 初始缓存的具体状态、每次更新可见哪些样本、组均值与最近单点如何分工、实际限幅后哪些值参与下次预测。也无法从推导解释为何所有未来位移统一取半响应。

### B 的阅读记录

- **任务与观测。** 开头即可复述换路径恒力控制目标，继而理解单个网格修正无法给出邻近位置的力与位移关系。式 (4) 的一行来自同组 8 个样本，实际位移决定观测方向。
- **学习。** 式 (5)–(12) 清楚说明固定先验、正定条件和独立观测误差。式 (15)–(16) 说明旧白化行不变，故只追加新行。式 (18)–(20) 将局部预测写成锚点的仿射函数后再积分，空块情况可以直接代入。
- **控制。** 式 (22) 的方向方差进入式 (23)，刚度方差与交叉协方差会改变式 (26) 的解。式 (27)–(31) 区分学习用组均值与预测用最近位移。每遍清空指令缓存，保留场状态，每 8 点重算，冻结前两点，对其余窗口求解，执行时逐点限幅并回写。
- **理解边界。** 能复现主要计算时序，也知道唯一性只覆盖限幅前的单次优化。仍不能充分解释为何选择这类空间先验、为何采用半响应，以及各设计分别贡献了多少性能。

## 二、七层判断

这里将内容与逻辑分为科学事实、整体问题链、局部推导、结论与证据四层，将表达分为读者顺序、句间因果、文字与公式必要性三层。

| 层次 | A | B | 主要依据 |
|---|---|---|---|
| 科学事实与数学正确性 | 基本达标 | 达标 | 核心推导与冻结实现相符。B 更准确地限定观测设计和辨识条件 |
| 整体问题与方案逻辑 | 未达 | 接近 | B 第 5–21 行较好交代换路径、邻域预测与同遍修订，仍缺少选择 GP 的完整机制依据 |
| 局部推导与算法可复原性 | 接近 | 达标 | B 第 210–231、260–289、386–412、511–513 行补齐关键衔接 |
| 理论结论与证据边界 | 接近 | 接近 | 数学结论克制，但设计取舍与实际消融结果之间仍有距离 |
| 读者理解顺序 | 接近 | 达标 | B 先给任务，再区分测量与规划，随后交代可执行时序 |
| 句间因果与承接 | 未达 | 接近 | B 从不确定性到风险、从静态位移到滚动修订的衔接更好。两稿在式 (30) 均出现因果断点 |
| 文字和公式的必要性 | 未达 | 未达 | 标准高斯代数的篇幅偏多，关键控制近似的设计解释偏少 |

## 三、需要处理的实质问题

**1. 为什么选高斯响应场，仍未真正说透。** A 第 21、67、71–88 行和 B 第 21、67、71–88 行已经解释空间共享与计算规模。还应明确，式 (4) 的不同方向提供互补约束，联合高斯模型允许在无需先分离两参数时直接递推这些约束，并为下游风险提供协方差。PIC 进一步处理完整历史的规模问题。这样三个选择各有作用，读者也能区分科学设计与计算近似。

**2. 式 (29)–(30) 是最大的解释缺口。** 冻结代码 `validation/servo_study.py` 的确采用固定半响应。按 \(\tau=0.4035\) s、\(T_s=0.020\) s，一阶单步响应约为 4.84%，达到半响应约需 0.280 s。统一取 0.5 不能由式 (29) 的逐步动力学直接推出。应明确这是冻结队列末状态后的启发式有效位移近似，简述它舍弃了什么，再给出比较依据。A 第 442 行保留了未经独立标定的说明，建议 B 在同处保留。

**3. 需要把理论保证与实际任务分开。** 式 (16) 只在固定设计、正定条件下等价于该 PIC 模型的批量推断。式 (22) 只保证给定方向的模型方差不增，严格下降取决于条件互协方差。式 (34) 保证固定预测及前缀下的无约束优化唯一。三者都不能推出真实闭环误差收敛。B 第 326、515 行表述更稳妥。A 第 328 行应加上“仅依靠该位置自身的观测”，避免排除空间先验和其他位置提供的信息。

**4. 一个应当保留的直观例子。** 将附录 A10 代入式 (26)，无在线数据时即使预测截距均值为零，静态最优位移仍约为 \(-0.0727\) mm。这个结果直接展示交叉协方差为何会改变决策，比笼统说“考虑不确定性”更有解释力。它也提示作者应交代离线先验的适用范围。

**5. 科学硬伤判断。** 未发现足以推翻主要算法或证明的代数错误。但若将局部仿射模型当作仿真真实接触定律、将半响应当作已辨识轴向动力学、将模拟性能当成各模块分别有效的证明，就会形成实质性科学错误。仿真式 (36) 是单边分布接触积分，学习模型的 \(R=0.055^2\) 也是假定的有效噪声方差，与每个采样点的 0.07 N 测量噪声含义不同。

## 四、实际证据支持到哪里

- 依据[同论文仿真数据](https://github.com/yzhongjobs-dotcom/silc-gp/blob/d4460b19c4bf333003236094d922a0f3911eca40/manuscript/figures/fig3.csv)独立重算，条件 A 十遍合并 RMSE 为 MILC 1.2647 N、所提方法 0.4321 N，支持该工况下整体方案改善。
- [冻结逐遍结果](https://github.com/yzhongjobs-dotcom/silc-gp/blob/61ad2e44fa9dddc3e03fe0a3ab37898478a6e5ca/independent-field-ilc/realtime-precision/validation/per_pass_metrics.csv)中，延迟至离开网格再更新在两个条件首遍均较差，但条件 B 第二遍反而更好。可以说及时更新在部分工况有帮助。
- 窗口内风险取均值的变体四次短程比较均略优。递归一阶预测在条件 B 第二遍也优于半响应。没有单独证据证明逐点风险、半响应或锚点加局部残差各自带来优势。
- [仿真章节](https://github.com/yzhongjobs-dotcom/silc-gp/blob/d4460b19c4bf333003236094d922a0f3911eca40/manuscript/simulation.md)第 132–152 行明确主性能试验未施加实际计算延迟，配对运行仍有 4/19,510 次超期。不能宣称硬实时、真机安全或跨表面泛化。

## 五、与原文范例对照及取舍

已直接读取作者仓库中的 [Xia IROS 2023，第 4 页](https://github.com/yzhongjobs-dotcom/silc-gp/blob/61ad2e44fa9dddc3e03fe0a3ab37898478a6e5ca/papers/Xia_IROS2023_Mesh_ILC.pdf)、[Xing T-RO 2023，第 4–5 页](https://github.com/yzhongjobs-dotcom/silc-gp/blob/61ad2e44fa9dddc3e03fe0a3ab37898478a6e5ca/papers/Xing_TRO2023_Impedance_Learning_Human-Guided.pdf)、[Li T-RO 2025，第 4–5 页](https://github.com/yzhongjobs-dotcom/silc-gp/blob/61ad2e44fa9dddc3e03fe0a3ab37898478a6e5ca/papers/Li_TRO2025_Impedance_Learning_Unknown_Terrains.pdf)。Xing 将理想补偿、不可测扰动、学习律及闭环结果逐步连接。Li 在式 (14) 后直接解释输入为何需要状态信息。这正是两稿式 (30) 前后缺少的解释深度。

另核对了 [Gu 的前向观测框架](https://arxiv.org/pdf/2309.06660)、[Katzfuss 的多分辨率分解](https://arxiv.org/pdf/1507.04789)和 [Snelson 的 PIC 原文](https://proceedings.mlr.press/v2/snelson07a/snelson07a.pdf)，支持对应的借用机制。Widanage T-RO 2025 PDF 两次读取均因传输中断失败，未将二手记录当作原文。未直接核读 IJRR 范例，期刊水准判断主要依据上述 T-RO 原文和指定写作指南。

建议以 B 为底稿，保留 A 对轴向标定的就地说明。保留式 (3)、(4)、(18)、(20)、(22)、(25)–(26)、(29)–(32)、(35) 所承担的关键解释，压缩标准信息矩阵展开和正定性证明，将省出的篇幅用于 GP 选择、半响应的物理含义及失效范围。无需为了缩短篇幅删除读者复原算法必需的时序与条件。

**最终判定：总评 B，逻辑 B，表达 B。两稿均未整体达标。** 仓库未作任何修改。

## 整节独立原文审核（新→旧）

**结论：A 略优，建议以 A 为底稿，保留 B 的若干关键解释。两份都未完全达到同类优秀 T-RO 论文的 Method 水平。** 差距主要在核心控制设计的解释深度，未发现足以推翻方法的数学硬伤。

### 一、独立阅读记录

**[A 原稿](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/5216abd42551c9ab97557756f72e60c6c5c58ab3/analysis/gpt-audit-20261231/method/method.en.md)**

- 开头即明确变路径扫描、恒力目标和轴向参考修正，知道实际位移 \(z\) 与参考修正 \(u\) 有区别。
- 式(2)–(4)从理想恒力位移引出未知截距和刚度。一次接触虽然不能分别辨识二者，却能约束其线性组合。
- 式(5)–(16)以共享锚点传递空间信息，以块内残差保留局部相关性，白化后只追加新观测。式(17)–(20)恢复查询点的响应矩，未访问区域也可通过锚点更新。
- 式(21)–(26)把预测方差接到平方力误差风险，再得到静态最优位移。由于延迟和已承诺指令，式(27)–(35)改为优化未来可修订的折线参考，执行时限幅、限速并回写。
- 能复述完整运行时序。仍不清楚为何对队列采用一阶传播、对未来候选却统一采用半响应，以及这一选择如何改变指令。

**[B 原稿](https://github.com/yzhongjobs-dotcom/silc-gp/blob/d4460b19c4bf333003236094d922a0f3911eca40/manuscript/method.md)**

- 先建立坐标和几何关系，再提出恒力目标。第21行清楚交代 MILC 逐格更新与本文空间场重建的区别。
- 式(3)–(4)明确指出可在参数分别辨识之前更新响应。式(11)解释两个协方差因子的功能，式(16)集中声明批量等价的正定条件。
- 式(18)–(20)能理解局部修正如何利用同一批数据而不重复计数。式(22)说明跨位置预测的不确定性可以减少。
- 式(23)–(35)能复述从风险到参考的计算，且在式(30)附近直接了解到轴向近似未经独立标定。
- 读到最后才明确每组采样后重算，缓冲区初值、已执行指令回写和队列为何从 \(t-2\) 开始仍需推断。

### 二、七层判断

以下以同行能否独立重建、解释设计并准确限定结论为标准。

| 层次 | A | B | 判断依据 |
|---|---|---|---|
| 内容① 任务与科学事实 | 达标 | 达标 | 两稿均正确区分名义几何、真实接触与观测。B 对 MILC 更具体 |
| 内容② 整体逻辑链 | 达标 | 基本达标 | A 更早给出目标、单次扫描内更新和未来可修改部分 |
| 内容③ 关键机制及必要性 | 未达标 | 未达标 | 两稿都未充分解释半响应设计及其与风险最优位移的关系 |
| 内容④ 理论条件与可复现性 | 达标 | 基本达标 | A 的时序、状态保留和执行细节更完整，B 的正定条件更集中 |
| 表达① 章节与段落组织 | 达标 | 基本达标 | A 更符合读者从目标逐步建立控制流程的顺序 |
| 表达② 句间和公式间承接 | 基本达标 | 基本达标 | A 在(22)→(23)、(26)→(27)更好，B 在(11)、(20)、(30)附近更好 |
| 表达③ 精确、简洁及信息必要性 | 基本达标 | 基本达标 | A 重复较少，B 有些解释更有价值。两稿均有标准推导占据核心解释空间的问题 |

### 三、科学核对及必要修改

**1. 最需要补的是式(30)的控制含义。** 两稿都给出 \(\alpha=0.5\)，却没有展示它如何改变决策。忽略折线耦合及平滑代价，单点最优指令满足

\[
u_j^\ast=2z^{\mathrm{stat}}_{j+\delta}-\zeta_t^q .
\]

这直接说明当前预测位移落后于静态目标时，控制器会把参考推到目标另一侧。建议在式(30)后加入这个特例，说明半响应是预设代数近似，没有经过轴向辨识。冻结研究记录已经给出这一解释。[冻结设计依据](https://github.com/yzhongjobs-dotcom/silc-gp/blob/61ad2e44fa9dddc3e03fe0a3ab37898478a6e5ca/independent-field-ilc/realtime-precision/feedback.md#L21-L27)

**2. 保留 A 的执行链及 B 的重要限定。** A 第386、412、511行与冻结代码一致，区分组均值和最新位移，明确前缀、更新周期及限幅回写。建议恢复 B 第442行关于未经轴向标定的说明。B 第328行的分别辨识条件应限定为仅依赖该点自身观测的局部辨识，避免把同点位移变化说成空间推断的一般必要条件。[冻结执行](https://github.com/yzhongjobs-dotcom/silc-gp/blob/61ad2e44fa9dddc3e03fe0a3ab37898478a6e5ca/independent-field-ilc/realtime-precision/validation/rolling.py#L85-L163) · [预测与求解](https://github.com/yzhongjobs-dotcom/silc-gp/blob/61ad2e44fa9dddc3e03fe0a3ab37898478a6e5ca/independent-field-ilc/realtime-precision/validation/servo_study.py#L11-L32)

**3. 理论成立，但范围必须保留。** 固定设计、正定先验和独立高斯误差下，递推与指定 PIC 批量后验等价。式(22)只约束未调整的模型预测方差，式(34)只保证给定预测和固定前缀下的单次无约束优化解唯一。两者均不能推出闭环收敛、力误差单调下降或硬实时性。A 的结尾更完整。[递推实现](https://github.com/yzhongjobs-dotcom/silc-gp/blob/61ad2e44fa9dddc3e03fe0a3ab37898478a6e5ca/independent-field-ilc/sweep218.py#L27-L82) · [局部恢复](https://github.com/yzhongjobs-dotcom/silc-gp/blob/61ad2e44fa9dddc3e03fe0a3ab37898478a6e5ca/independent-field-ilc/occupy222.py#L4-L36)

**4. 压缩处应由公式功能决定。** 保留式(3)、(18)、(22)、(26)，它们分别解释理想解、局部信息、预测方向和控制目标。式(34)可并入正定性说明，式(35)可直接回引式(28)。B 第139行末句与前两句重复，第347行没有说明究竟哪些不确定性改变决策，宜采用 A 第345行。A 第21行宜补回 B 对 MILC 同时保存刚度与参考的准确描述。

### 四、证据与范例

从[配对十轮数据](https://github.com/yzhongjobs-dotcom/silc-gp/blob/d4460b19c4bf333003236094d922a0f3911eca40/manuscript/figures/inputs/paired_ten_pass.json)逐轮 RMSE 复算，MILC 与本文分别为 1.2647、0.4321 N，输入散列一致。但[仿真表 II–III](https://github.com/yzhongjobs-dotcom/silc-gp/blob/d4460b19c4bf333003236094d922a0f3911eca40/manuscript/simulation.md#L101-L152)显示，窗内平均风险系数在四组比较中均略优，延迟更新在条件 B 第二轮更优，且实测计算存在超期。现有证据支持指定仿真中的整体改善，尚不能分别归因于共享锚点、局部残差或窗内逐点风险。

已核读作者提供的 Xing T-RO 2023 第4–5页、Li T-RO 2018 第4页、Widanage T-RO 2025 第6–9页及 Xia IROS 2023 式(15)–(20)。最值得借鉴的是 Xing 从理想律推到可实现律、Li 通过方程解释参数不可分别辨识、Widanage 将具体控制目标接到对应条件的写法。另核对了 [PIC 原文](https://proceedings.mlr.press/v2/snelson07a/snelson07a.pdf)、[Gu 预印本](https://arxiv.org/pdf/2309.06660)及 [Katzfuss 预印本](https://arxiv.org/pdf/1507.04789)。未另核 IJRR 原文，未重跑仿真或实机实验。

**最终投票：总评 A，逻辑 A，表达 A。** A 的优势在于更容易从观测一路复述到实际执行。B 的学术定位、局部解释与标定限定值得保留。两稿共同的首要修改是让读者从式(30)直接看懂控制动作为何如此生成。