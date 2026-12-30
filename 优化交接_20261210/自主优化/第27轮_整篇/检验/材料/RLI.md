# Abstract

Industrial assembly is essential for manufacturing, and robots have been broadly applied to assembly tasks. The conventional impedance control with fixed impedance parameters may restrict the compliance and interactivity of robots, posing a threat to the safety of robots and environments during assembly tasks. This paper presents an impedance learning method using reinforcement learning (RL) for robot admittance control in industrial assembly. A model-free RL method termed twin delayed deep deterministic policy gradient is utilized to tune stiffness parameters, guaranteeing the safety of robots and environments during the completion of assembly tasks. The proposed method is applied to a collaborative robot to complete the peg-in-hole task, a benchmark problem in industrial assembly. Simulation results show that the proposed method achieves a trade-off between force response and tracking accuracy, and performs better than the fixed admittance control in terms of safety and efficiency.

# I. INTRODUCTION

Compliant control is a robot interaction control approach that does not try to control the robot position and interactive force individually but aims to achieve a prescribed relationship between them [1]. It can be regarded as the shaping of robot impedance, which introduces virtual compliance to a robot for ensuring the safety and naturalness of the interaction process. Compliant control can be divided into two categories: force control-based impedance control and position control-based impedance control [2]. The former is referred to as impedance control, and the latter is admittance control. The performance and stability properties of admittance control mainly depend on the quality of the inner-loop position control, and thus, it can be implemented to robots that are not backdrivable [2].

Impedance parameters in an admittance model, i.e., inertia, damping, and stiffness parameters, are fixed in the classical admittance control. But in many scenarios, robot control with a variable admittance model improves control robustness and compliance in robot-environment interaction [3]. Hence, the concept of variable admittance control has been introduced to adjust impedance parameters during robot control according to specific environments and tasks, which can make robots more compliant to the interactive force and achieve compliant operations in response to uncertainties in their surroundings, ensuring safety and more flexibility. For industrial assembly, impedance regulation can decrease the interactive force caused by high stiffness and reduce the position tracking error caused by low stiffness. Many techniques have been used to regulate impedance parameters during robot control [4], such as iterative learning [5], gradient descent optimization [6], neural networks [7], and reinforcement learning (RL) [8].

A major merit of applying RL to robotics is that RL can learn the optimal behavior by interacting with environments without the knowledge of robot or environment models [9]. In RL, an agent performs actions to the environment and measures their effects by the received rewards [10]. RL can be divided into model-free RL and model-based RL. Model-free RL can be easier extended to high-dimensional spaces, and it is used more frequently in practice, whereas model-based RL is more data-efficient but more computationally intensive [11]. There exist some results in robot impedance learning based on model-free RL, e.g., see [8], [12], [13]. Du et al. [12] applied a fuzzy Q-learning method to train a variable admittance controller, where an agent adjusts damping parameters to reduce energy and time required to complete a task. In [12], fuzzy rules are used to deal with the dimensional catastrophe caused by continuous space search, but it requires manually adjusting many parameters. Ren et al. [8] proposed a deep deterministic policy gradient (DDPG) method to learn an appropriate impedance strategy for robot control. As an offline policy method, the DDPG can avoid local minima, but it is sensitive to parameter selections. In addition, the DDPG tends to output boundary values when selecting actions. Fujimoto et al. [13] introduced a twin delayed deep deterministic (TD3) policy gradient method for robot impedance learning, where both learning speed and learning performance are improved a lot in a number of challenging tasks compared with the DDPG method.

This paper proposes an effective impedance learning method to learn stiffness parameters for robot admittance control. The whole control system contains three loops. For the outer loop, the TD3 method is chosen to regulate stiffness parameters during an assembly task. For the intermediate loop, a reference trajectory is generated according to the admittance model and impedance parameters. For the inner-loop, a Gaussian process-based adaptive controller in [14] is selected to achieve high-performance position control. The proposed method is applied to a collaborative robot with 7 degrees of freedom (DoF) called Franka Emika Panda in simulations for peg-in-hole assembly, a benchmark problem in industrial assembly, and is compared with a fixed admittance controller to validate its superiority.

This article is structured as follows. Sec. II describes the variable admittance controller. Sec. III introduces the TD3 method for industrial assembly. Simulations are given in Sec. IV. Sec. V concludes this article. Throughout this article, R, R^+, R^n, and R^{m×n} represent the spaces of real numbers, positive real numbers, real n-vectors, and real m × n-matrices, respectively, N is the set of natural numbers, x_i is the ith element of x ∈ R^n, ∥ · ∥ is the Euclidean norm, min{·} is the minimum operator, ∑{·} is the sum operator, ∇{·} is the gradient symbol, and diag(x_1, x_2, ..., x_n) is a diagonal matrix with diagonal elements x_1 to x_n, where n, m, i ∈ N.

# II. IMPEDANCE LEARNING CONTROL FRAMEWORK

As discussed in the introduction, variable admittance control is employed for robots interacting environments. Generally, a robot control system can be designed with two loops: An outer loop that generates a reference trajectory and an inner loop that tracks this trajectory [15]. Fig. 1 shows a robot control system with three loops, which allows variable admittance control, thus enhancing the compliance of the robot.

In the intermediate loop, a reference trajectory is generated via an admittance model in the Cartesian space as follows:

$$M(\ddot x_d-\ddot x_r)+B(\dot x_d-\dot x_r)+K(x_d-x_r)=f_e-f_d \quad (1)$$

where x_d(t), ẋ_d(t), ẍ_d(t) ∈ R^6 are the desired Cartesian position, velocity and acceleration of the end-effector, respectively; x_r(t), ẋ_r(t), ẍ_r(t) ∈ R^6 are the reference Cartesian position, velocity and acceleration, respectively; M, B, K ∈ R^{6×6} are positive-definite diagonal matrices composed of inertia, damping, and stiffness parameters, respectively; f_e(t) ∈ R^6 is the interactive force; f_d(t) ∈ R^6 is the desired interactive force. The desired signals x_d, ẋ_d, and ẍ_d as well as the interactive force f_e are regarded as the inputs of the admittance model (1), and the reference signals x_r, ẋ_r, and ẍ_r are computed according to (1) for inner-loop position control. The outer loop learns the optimal impedance values.

The inner loop is a robot position control system, in which the position controller outputs a control torque τ ∈ R^n as the control input of the robot dynamics as follows:

$$M(q)\ddot q+C(q,\dot q)\dot q+G(q)+F(q,\dot q)+\tau_e=\tau \quad (2)$$

where q(t) = [q_1(t), q_2(t), ..., q_n(t)]^T ∈ R^n denotes a joint position, M (q) ∈ R^{n×n} is an inertia matrix, C(q, q̇) ∈ R^{n×n} is a centripetal-Coriolis matrix, G(q) ∈ R^n is a gravity torque, F (q, q̇) ∈ R^n is the unmodeled dynamics, and τ_e ∈ R^n is an interactive torque converted from f_e in (1) by

$$\tau_e=J^T(q)f_e. \quad (3)$$

where J ∈ R^{n×6} is the robot Jacobian matrix. The variables q, q̇ and q̈ in the joint space can be transformed into the Cartesian space by the following equations:

$$\begin{cases}x=\Psi(q),\\ \dot x=J(q)\dot q,\\ \ddot x=\dot J(q)\dot q+J(q)\ddot q\end{cases} \quad (4)$$

where x ∈ R^6 is a pose of the end-effector, and Ψ : R^n ↦ R^6 is the robot forward kinematics. Similarly, x, ẋ and ẍ in the Cartesian space can be converted back to the joint space by

$$\begin{cases}q=\Psi^{-1}(x),\\ \dot q=J^{-1}(q)\dot x,\\ \ddot q=J^{-1}(q)(\ddot x-\dot J(q)\dot q)\end{cases} \quad (5)$$

in which Ψ^{−1} : R^6 ↦ R^n denotes the inverse kinematics, and J^{−1} ∈ R^{n×6} denotes the inverse of the Jacobian matrix J.

Fig. 1. The variable admittance control scheme with TD3-based impedance learning where impedance learning occurs in the outer loop.

［图中：外环 Agent 由 Observation 与 Reward 得 Action，输出刚度 K；中间环 Admittance model 输入 x_d、ẋ_d、ẍ_d、M、B、f_d 及 f_e，输出 x_r、ẋ_r、ẍ_r；内环 Position controller 输出 τ 给 Robot arm］

# III. ROBOT IMPEDANCE REINFORCEMENT LEARNING

TD3 is an optimized version of DDPG that combines the actor-critic architecture with the deep Q-network algorithm [16], which solves some problems as follows [13]: 1) A variant of double Q-learning is developed to limit overestimation; 2) policy updates are delayed to reduce per-update errors and to improve performance further; 3) noise is added to actions to increase algorithm stability. In this following task, we consider only position without orientation such that all real 6-vectors and real 6×6-matrices in Sec. II are reduced to real 3-vectors and real 3×3-matrices, respectively.

## A. State, Action and Reward Design

RL is aimed at learning the optimal behavior that maximizes an expected reward obtained during one episode. Fig. 2 shows the procedure of RL, where an agent receives the current state s and reward r to select an action a, and then the next reward r′ and state s′ can be obtained after the interaction with the environment. The designs of the state s, action a, and reward function r for impedance RL are given as follows.

The position x and velocity ẋ of the end-effector are chosen as the state s in TD3 as follows:

$$s(t)=(x,\dot x) \quad (6)$$

with x = [x, y, z]^T ∈ R^3, where x, y, z ∈ R are the positions in the x, y, z-axes, respectively.

Fig. 2. The general learning procedure of RL which includes the agent, environment, state, action and reward.

The unexpected change of inertia would lead to instability of robot control systems [17], and thus, the inertia matrix M is not adjusted here. The damping matrix B can be chosen based on the stiffness matrix K. Let K = diag(k_x, k_y, k_z), in which k_x, k_y, k_z ∈ R^+ are stiffness parameters in the x, y, z-axes, respectively. The robot stiffness is significant to improve the effectiveness of industrial assembly, where high stiffness may result in a large interactive force f_e that poses a threat to the safety of robots and environments, while low stiffness may not be able to perform assembly tasks. As we consider a peg-in-hole task for illustration where the end-effector moves only in the xy-plane, the stiffness parameters k_x and k_y are chosen as the action in TD3 as follows:

$$a(t)=(k_x,k_y). \quad (7)$$

By considering the characteristics of robotic assembly, the reward function is defined as follows:

$$r(t)=-a\|f_e-f_d\|^2-b\|x-x_d\|^2+r_{final} \quad (8)$$

with f_e = [f_x, f_y, f_z ]^T ∈ R^3, where r(t) ∈ R is the reward fed back to the agent after interacting with the environment, a, b ∈ R^+ are weighting coefficients, f_x, f_y, f_z ∈ R are interactive forces in the x, y, z-axes, respectively, and r_final ∈ R^+ is a reward for successful execution. There are three terms in (8). The first term punishes the interactive force f_e, the second term punishes the distinction between the actual position x and the desired position x_d in each step, and the last term rewards the robot when the end-effector reaches the target position x_d within the specified time. The purpose of designing such a reward function in (8) is to encourage the robot to move toward the target position x_d while suppressing the behavior that may generate a large interactive force f_e.

## B. Variable Impedance Learning with TD3

Fig. 3 demonstrates the network architecture of TD3 with six neural networks, including two critic networks, two target critic networks, an actor network, and a target actor network. The following content provides a complete process of updating the policy using TD3. The detailed steps for executing the TD3 algorithm can be refereed to [13, Algorithm 1].

Fig. 3. The network architecture of TD3, where six networks are trained to learn proper impedance parameters.

［图中：Critic network 1、2 与 Loss function (11) 之间标注 minimization；Actor network 标注 Update by (12)；Target Actor network 与 Target Critic network 1、2 标注 (13)；Target value (10)］

The target actor network is responsible for selecting the action a′ based on policy optimization methods. Here, exploration noise is added to the action a′, which has the benefit of reducing the sensitivity to the approximate calculation error of the actor network and increasing action exploration [13]. The action with exploration noise is expressed as follows:

$$a'=\pi_{\phi'}(s')+\epsilon \quad (9)$$

where ϵ ∼ clip(N (0, σ̃), −c, c) denotes the noise subject to the normal distribution N (0, σ̃) (σ̃ ∈ R^+) and constrained within the range of (−c, c) (c ∈ R^+), ϕ′ is a network parameter of the target actor network, and π_ϕ′ (s′) denotes the action selected by the target actor network.

The target critic networks estimate the value of the action a′ by calculating value functions Q_{θ′_{i=1,2}}(s′, a′), where θ′_{i=1,2} are network parameters of the two target critic networks. The target value is given as follows:

$$y=r+\gamma\min_{i=1,2}Q_{\theta_i'}(s',a') \quad (10)$$

where γ ∈ R^+ is a discount factor determining the priority of short-term rewards. The target value y is used to optimize the critic networks by minimizing a loss function

$$L_i=N^{-1}\sum(y-Q_{\theta_{i=1,2}}(s,a))^2,\ a\sim\pi_\phi(s) \quad (11)$$

where N is the size of mini-batch, θ_{i=1,2} are network parameters of the two critic networks, and Q_{θ_{i=1,2}}(s, a) are value functions estimated by the critic networks, i.e., the expected return when performing the action a in the state s.

The actor network is then updated by taking the gradient of the expected return ∇_ϕ J(ϕ), through the deterministic policy gradient with respect to its network parameter ϕ as follows:

$$\nabla_\phi J(\phi)=N^{-1}\sum\nabla_aQ_{\theta_1}(s,a)|_{a=\pi_\phi(s)}\nabla_\phi\pi_\phi(s). \quad (12)$$

Finally, the parameters of target networks are updated at regular intervals that is called “soft” update as follows:

$$\begin{cases}\theta_i'=\mu\theta_i+(1-\mu)\theta_i'\\ \phi'=\mu\phi+(1-\mu)\phi'\end{cases} \quad (13)$$

where µ ∈ R^+ is a ”soft” updating parameter that is usually set in the range of (0.001, 0.01).

# IV. SIMULATION VALIDATION

The proposed approach is validated by simulating the 7-DoF Panda robot in MATLAB software, where the Robotics Toolbox [18] is applied to model the Panda robot and find its dynamics solutions. The model parameters of the Panda robot are from the high-fidelity identification results in [19].

## A. Assembly Task Description

Fig. 4 depicts a schematic view of the peg-in-hole task, a benchmark problem in industrial assembly, where the environment is a solid wall with a hole of 70 mm depth. The position of the wall in the x-axis is x_wall,x = 0.5437 m relative to the base. The purpose of the robot is to insert a peg into the hole with guaranteed safety and accuracy. Set the initial robot position x_0 = [0.5437, −0.0359, 0.6910]^T m, corresponding to the joint-space position q_0 = [−0.05, −0.47, −0.02, −2.27, −0.03, 3.18, 0.82]^T rad. The peg-in-hole task consists of two phases. In the phase of alignment, the end-effector moves from x_d0 = [0.5517, −0.0359, 0.6910]^T m to x_d1 = [0.5517, 0.1141, 0.6910]^T m located at the top of the hole, which has a radius r_hole = 0.005 mm and a depth d_hole = 0.07 mm. In the phase of insertion, the end-effector moves to x_d2 = [0.6217, 0.1141, 0.6910]^T m. Fig. 5 shows the computer animation of the Panda robot to complete the peg-in-hole task, where the whole task is illustrated more clearly. The robot simulator software named CoppeliaSim is used to generate this animation [20].

Fig. 4. A schematic view of the peg-in-hole task on the xy-plane, where the end-effector moves from x_d0 and x_d1 in the y-axis to x_d2 in the x-axis.

［图中：x_d0 至 x_d1 标注 150mm，x_d1 至 x_d2（孔深方向）标注 70mm］

Fig. 5. The simulation animation of Panda robot with variable impedance parameters to complete the peg-in-hole task.

For the admittance model in (1), the desired trajectory x_d is generated by a sequence of the discrete points x_d0, x_d1, and x_d2 combined with the cubic spline interpolation function in MATLAB software. Set the desired interactive force f_d = 0 N, the inertia matrix M = diag(50, 50, 50), the damping matrix B = diag(100, 100, 100), and the stiffness parameter in the z-axis k_z = 200 N/m. For the inner-loop control, the control gain matrices are set to be K_p = diag(50, 50, 50, 50, 50, 50, 50) and K_d = diag(20, 20, 20, 20, 20, 20, 20) as in [21]. Both the critic and actor networks in TD3 have two fully connected layers with 64 units. Table I gives the setting of the network parameters used in the proposed method.

TABLE I. PARAMETER SETTING FOR IMPEDANCE LEARNING

| Name | Parameter | Value |
|---|---|---|
| Learning rate of critic network | α_1 | 1x10^−4 |
| Learning rate of actor network | α_2 | 1x10^−3 |
| Replay buffer | R | 2x10^6 |
| Discount factor | γ | 0.995 |
| ”Soft” updating parameter | μ | 0.005 |
| Weighting coefficient | a | 0.6 |
| Weighting coefficient | b | 50 |
| Success reward | r_final | 0.5 |

## B. Training and Evaluation

There are two evaluation criteria for the proposed method: 1) Whether the learning process of TD3 converges in finite training steps; 2) the performance of the variable admittance controller concerning interactive force and moving trajectory.

Fig. 6 shows the learning process with respect to the reward r, where it takes about 30 episodes for reward convergence. This implies that the agent acquires a rough knowledge of the appropriate actions after about 30 episodes.

Fig. 6. The learning process of the reward r for the proposed method, where the curve is drawn based on discrete reward values of all training episodes.

［图中：红字标注 about 30 episodes for reward convergence；Episode reward 起点约 −780，约 30 回合后在约 −50 附近波动；Average reward 在 30 回合处约 −165，120 回合处约 −60］

Fig. 7 demonstrates the Cartesian desired, reference, and actual trajectories of the robot after training 120 episodes. The total time for completing the peg-in-hole task is about 2.2 s. During 0∼1.5 s, the robot moves along the y-axis, and the reference trajectory x_r is offset by −0.01∼0 m in the x-axis due to the interactive force f_e, which reflects the characteristic of compliance. During 1.5∼2.2 s, the robot moves along the x-axis, and the reference trajectory x_r is also offset slightly because of the interactive force f_e. The position error between actual trajectory x and reference trajectory x_r keeps within 0.008 m, reflecting the effectiveness of inner-loop control.

Fig. 7. Robot Cartesian trajectories by variable admittance control after the learning process. (a) Trajectories in the x-axis. (b) Trajectories in the y-axis.

［图中读数，约值：(a) x_d 前 1.5 s 为 0.552 m，x_r 在约 1.2 s 降至 0.541 m，x 降至 0.544 m；末端 x 约 0.623 m］

Fig. 8 shows the evolution of the stiffness parameters k_x and k_y and the interactive force f_e after reward convergence. At the x-direction, the stiffness k_x keeps low during 0∼0.8 s because of the interactive force f_x exerted by the wall. With the force reduction, k_x increases to a maximum gradually. When insertion starts at t = 1.5 s, k_x remains high to accommodate faster movement. At the y-direction, the stiffness k_y remains high during 0∼1.2 s, and then decreases before insertion to reduce the interactive force f_y exerted by the hole.

Fig. 8. Stiffness parameters and interactive force after the learning process. (a) Stiffness parameters k_x and k_y. (b) Interactive force f_e in x, y-axes.

［图中读数，约值：(a) k_x 除起始瞬间的尖峰外，在约 0.8 s 前低于 70 N/m，约 1.2 s 达最大值 400 N/m，1.5 s 时约 240 N/m，约 1.65 s 回升到 320 N/m；k_y 最大约 470 N/m，约 1.4 s 降到 190～200 N/m。(b) f_x 从 −2 N 变到 1.5 s 前的 −0.08 N；f_y 在 1.5 s 跳到 −0.75 N，末端约 +0.33 N］

## C. Comparison with Fixed Admittance Control

Variable admittance control is able to generate task-specific impedance parameters at different task phases to complete an assembly task effectively. The proposed method is compared with fixed admittance control in Figs. 9 and 10. The interactive force f_e in the red line is generated by a fixed admittance controller that has high stiffness with k_x = k_y = 500 N/m in Fig. 9. It shows that f_e by the variable admittance controller is smaller than that by the fixed one in both the x- and y-axes. In Fig. 10, the Cartesian trajectory x in the red line is generated by a fixed admittance controller that has low stiffness with k_x = k_y = 5 N/m. It shows that x by the fixed admittance controller offsets almost 0.01 m more than that by the proposed method, and the end-effector can not reach the target position within 2.2 s [see Fig. 10(a)]. The difference in the y-axis [see Fig. 10(b)] is smaller than that in the x-axis. Although more offset can reduce the interactive force f_e, it may cause the impossibility of completing the task within the specified time.

Fig. 9. A comparison of interactive forces f_e by the two methods. (a) Interactive force f_e in the x-axis. (b) Interactive force f_e in the y-axis.

［图中读数，约值：(a) f_x 绝对值的最大值，fixed admittance 2.4 N，variable admittance 2.0 N；1.5 s 前 variable 为 −0.6 N，fixed 为 −1.3 N。(b) f_y 在 1.5 s，variable −0.49 N，fixed −0.52 N；其后的正向峰值，variable 0.29 N，fixed 0.24 N］

Fig. 10. A comparison of robot Cartesian trajectories by the two methods. (a) Trajectories in the x-axis. (b) Trajectories in the y-axis.

［图中读数，约值：(a) 2.2 s 末端 x，variable admittance 0.625 m，fixed admittance 0.605 m；约 1.6 s 时分别为 0.545 m 与 0.535 m］

# V. CONCLUSIONS

This paper has presented a variable admittance control method based on a model-free RL algorithm named TD3. The proposed method is applied to a simulation platform of the Panda robot, and its feasibility is evaluated in the peg-in-hole task. Numerical results have verified that the proposed method can reduce the interactive force while ensuring the completion of the assembly task, thereby ensuring the safety of robots and environments. Further work would focus on implementing the proposed method to real-world industrial robots in [22]–[25].
