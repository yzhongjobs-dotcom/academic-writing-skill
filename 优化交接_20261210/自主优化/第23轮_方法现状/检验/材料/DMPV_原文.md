# II. METHODOLOGY

In this part, the EMG-based variable stiffness estimation method is introduced in Section II-A. Then, the teleoperation control strategy is developed for dual-arm imitation movement in Section II-B. In Section II-C, the DMPs framework for skill representation is finally presented.

## A. EMG-Based Variable Stiffness Estimation

This modality is developed to enable the robot to learn a proper stiffness regulation strategy from the human tutor during demonstrations. To do so, the human tutor's limb endpoint stiffness is estimated first. The EMG signals extracted from the tutor's arm are used to monitor the muscle activation for the stiffness estimation. Subsequently, the estimated human endpoint stiffness profile is transferred to the robot as the gains in the joint impedance controller.

The conservative congruence transformation between the Cartesian stiffness and the stiffnesses of human arm is defined as follows [Ref-26]:

$$K_{\mathrm{en}} = J_h^{+T}(q_h)\Big[K_j - \frac{\partial J_h^{+T}(q)F_{\mathrm{ex}}}{\partial q_h}\partial q_h\Big]J_h^{+}(q_h) \tag{1}$$

where $K_{\mathrm{en}} \in \mathbf{R}^{6\times 6}$ and $K_j \in \mathbf{R}^{7\times 7}$ are the human arm endpoint stiffness and joint stiffness, respectively. $J_h^{+T} \in \mathbf{R}^{6\times 7}$ denotes the pseudoinverse of the human arm Jacobian matrix, which represents the arm posture, and $q_h \in \mathbf{R}^7$ represents the arm joint angles. $F_{\mathrm{ex}} \in \mathbf{R}^6$ is the external force that is applied at the human arm endpoint.

Generally speaking, the joint stiffness of human arm $K_j$ is related to the muscle cocontraction activity, the posture of human arm, the muscle stretch reflex, etc. In this paper, a verified effective and simplified estimation model of human arm joint stiffness is employed [Ref-27], [Ref-28], where joint stiffness $K_j$ is represented as multiplication of a muscle cocontraction indicator $\alpha(p)$ and an intrinsic constant stiffness $\overline{K_j}$, which can be identified at the condition of minimal muscle cocontractions, namely $K_j = \alpha(p)\overline{K_j}$. The coefficient $\alpha(p)$ can be obtained by

$$\alpha(p) = 1 + \frac{\lambda_1(1 - e^{-\lambda_2 p})}{(1 + e^{-\lambda_2 p})} \tag{2}$$

where $\lambda_1$ and $\lambda_2$ are positive constant coefficients to be estimated, and $p$ is an indicator used to represent muscle activation level. The indicator $p$ can be obtained in a two-step way: a low-pass filter (finite impulse response filter with a cutoff frequency of 100 Hz) and a moving average technique are first used to extract an envelope of the raw EMG signals from each of $N$ channels using an EMG extraction device MYO. There are total $N = 8$ channels of the EMG signals used in this paper. MYO is worn on the upper arm to collect raw EMG data from the muscles, as shown in Fig. 2. An example of EMG envelope is shown in Fig. 3.

[Fig. 2: Position of the eight-channel MYO for stiffness estimation.]

[Fig. 3: Example of EMG enveloping by using a low-pass filter and moving average method. The blue line represents the raw EMG signals. The red line is the filtered stiffness coefficient representing limb muscle activities.]

The moving average process takes the following equation:

$$f(A_t) = \frac{1}{W}\sum_{k=0}^{W-1}\mathrm{EMG}(A_{t-k}) \tag{3}$$

where $f(A_t)$ represents the amplitude of the envelope, $W$ represents the window size, which is set at 40 samples (at a sampling rate of 100 Hz). $\mathrm{EMG}(A_k)$ indicates the amplitude of the raw EMG signal, which is detected from one channel. $k$ and $t$ are the sampling point and time, respectively. Then, the indicator $p$ can be calculated by summing the absolute values of the amplitudes of the envelope of the EMG signals, as shown in the following equation [Ref-13]:

$$p = \sum_{i=1}^{N}|f_i(A_t)|. \tag{4}$$

Therefore, there are three parameters, i.e., the constant coefficients $\lambda_1$, $\lambda_2$, and the intrinsically constant joint stiffness matrix $\overline{K_j}$, that have to be estimated. These parameters can be estimated by minimizing the Frobenius norm of the following expression which is derived from (1):

$$\Big\|\alpha(p)\overline{K_j} - \frac{\partial J_h^{+T}(q)F_{\mathrm{ex}}}{\partial q_h} - J_h^{T}(q_h)\overline{K_{\mathrm{en}}}J_h(q_h)\Big\| \tag{5}$$

where the human arm Cartesian stiffness $\overline{K_{\mathrm{en}}} \in \mathbf{R}^{6\times 6}$ can be identified in an indirect way [Ref-27].

The human arm Jacobian $J_h$ is responsible for considering the geometrical change of the endpoint stiffness profile. To calculate $J_h$, a human arm kinematic model, i.e., the D–H model, is utilized to represent the simplified human arm kinematics (see [Ref-29] for details). It represents the human arm as a model with 7 degrees of freedom (DoFs) : 3 DoFs on the shoulder, 2 DoFs on the elbow, and 2 DoFs on the wrist. The calculation of the human arm joint angles is realized by measuring the quaternions obtained from two inertial measurement units, and then converting them to the joint angles according to [Ref-12].

## B. Dual-Arm Control Strategy for Demonstration

A teleoperation-based kinesthetic teaching strategy is utilized for the realization of human-to-robot skills transfer in a teaching phase based on a dual-arm robot platform. A dual-arm control strategy is accordingly designed to achieve this goal. One of the two arms is used as the master arm and the other as the slave arm, and the master arm is connected to the human tutor's hand by using a mechanical coupling interface. The human tutor takes the master arm to move and the robot slave arm synchronously follows the motion to execute a specific task. Compared to the traditional way of demonstration, in which the human tutor may hold and drive the slave arm directly, this indirect way of demonstration (teleoperation) can make the human tutor adapt his muscle activity and the corresponding Cartesian stiffness more naturally. This process can be considered as imitation learning.

A haptic feedback mechanism integrated into the dual-arm control is provided to the human tutor, which contributes to stimulating the human tutor's muscle activation for the stability improvement of the task execution. A virtual spring-damping system is attached between the robot two arms. The human tutor's hand is connected to the robot master arm using a mechanical interface [Ref-13]. The slave arm follows the motion of the master arm in both Cartesian space and joint space under the designed control mode. Due to the movement tracking error between the two arms, a virtual resistance force is generated as haptic feedback and provided to the human tutor. Thus, the tutor is able to "feel" the motion error in a real-time manner and can regulate his muscle strength to compensate for the error. We leave the detail of the dual-arm control strategy to [Ref-13].

## C. Dynamical Movement Primitives for Skill Representation

In this section, the DMPs model learned from multiple demonstrations is first introduced for position trajectory adaptation. Furthermore, this DMPs framework is also extended for the stiffness adaptation.

### 1) DMPs for Trajectory Planning

Generally, DMPs models can be classified into two types, i.e., the *Discrete* DMPs and the *Rhythmic* DMPs with respect to different kinds of tasks. For the realization of the experimental task, i.e., the cutting task, the former type is used in this paper. A typical DMPs mode can be seen as a spring-damping system, which is derived by a canonical system. The model is defined as follows [Ref-18]–[Ref-19]:

$$\tau\dot{v} = k(g - x) - d\dot{x} + (g - x_0)f(s) \tag{6}$$

$$\tau\dot{x} = v \tag{7}$$

where $x$ denotes the position of the robot endpoint or joint angle, and $v$ is the velocity. $k$ and $d$ represent the spring and damping coefficients of the system, respectively. The positive constant $\tau$ is the temporal scaling coefficient. By adjusting the coefficient $\tau$, duration of a task would be accordingly changed. $x_0$ and $g$ denote the initial and goal position, respectively. The external force term $f(s)$ is a nonlinear continuous bounded function. $s$ is the state of a first-order dynamic system, i.e., the canonical system, which shares the same temporal constant $\tau$

$$\tau\dot{s} = -\alpha_s s, \quad s \in [0, 1]; \quad s(0) = 1 \tag{8}$$

where the predefined constant is represented by $\alpha_s$.

The state $s$ can be seen as a phase variable, which is set to monotonically decrease from 1 to 0. When $s$ converges to zero, the external force term vanishes at the target point [see (9)]. Due to the canonical system, the DMPs model depends not on time but on the state $s$, which makes it possible to easily generalize the model to be suitable for other situations without changing the movement trajectory.

The nonlinear function $f(s)$ is defined by

$$f(s) = \sum_{i=1}^{N}\gamma_i\phi_i(s)s \tag{9}$$

with

$$\phi_i(s) = \frac{\exp(-h_i(s - c_i)^2)}{\sum_{j=1}^{N}\exp(-h_j(s - c_j)^2)} \tag{10}$$

where $\phi_i(s)$ is considered as a normalized radial basis function with the center $c_i$ and the width $h_i$. Each basis function $h_i$ is weighted by $\gamma_i$. $N$ denotes the number of the Gaussian functions that need to be used in the model. The parameters $c_i$, $h_i$, and $N$ are determined in accordance to the situation of a task.

A supervised learning process is needed for parameter estimation. Given a single demonstration, we obtain the target force $f_{\mathrm{target}}(s)$ as follows:

$$f_{\mathrm{target}}(s) = \frac{\tau\dot{v} + d\dot{x} - k(g - x)}{g - x_0}. \tag{11}$$

Then, the weights $\gamma$ of DMPs model are calculated using locally weighted regression

$$\min\Big(\sum\left(f_{\mathrm{target}}(s) - f(s)\right)^2\Big). \tag{12}$$

There are three basic advantages of the DMPs model, which are follows:

1) the generated movement adapts to a new goal $g$ with a smooth trajectory, which is similar to the original one; thus, the model is spatially generalized;
2) the model can be generalized in temporal dimension just by changing the temporal constant $\tau$ without affecting the shape of the movement trajectory; and
3) by adding coupling terms to the differential equation (6), the modified model is then able to have other abilities such as avoiding static or moving obstacles [Ref-21] and robustness to external perturbations [Ref-30].

### 2) DMPs for Stiffness Schedule

In [Ref-17], [Ref-22], and [Ref-31], the control policy $K$ (i.e., the gain of the robot joint impedance controller) is represented by a function approximator

$$K = \sum_{i=1}^{M}\omega_i\varphi_i(s) \tag{13}$$

where $\varphi_i(s)$ are basis functions. $\omega_i$ are weighting parameters, which are calculated via a supervised learning algorithm and optimized via a reinforcement learning algorithm.

In fact, the function approximator is analogous to the force function, i.e., $f(s)$ in (9). Their framework only utilized a part of the DMPs model due to the lack of a reference stiffness profile that can be used for imitation learning. Therefore, it is only able to inherit parts of the merits of the DMPs model. There are three shortcomings of this framework, which are as follows.

1) The initial stiffness is set to be a constant value, and it needs a learning process for the robot to obtain a variable stiffness profile. Thus, their framework is not efficient in transferring skills from humans to a robot.
2) The stiffness cannot be directly generalized to other situations, i.e., the amplitude and duration cannot be easily adjusted to suit for similar tasks with different requirements.
3) It is not allowed to be used in such scenarios where it only has one shot to finish a task because the trial-and-error process is needed to learn the stiffness. Taking the example of cutting, we would like the robot to cut an object in one time but not try several times to achieve a proper stiffness profile. Many similar examples can be found in industrial applications.

In order to overcome these shortcomings, we extend the framework in this paper based on the idea that a complete motion process of a robot should include both position trajectories and stiffness profiles. Robots, just like humans, should be capable of both trajectory adaptation and stiffness adaptation such that they are able to learn and generalize highly humanlike skills. To that end, representation of trajectories and stiffness profiles can be treated equally. Inspired by [Ref-19], our extended framework can be described as:

$$\dot{s} = h(s) \tag{14}$$

$$\dot{x} = g_1(x, s, \gamma) \tag{15}$$

$$\dot{p} = g_2(p, s, \omega) \tag{16}$$

where $h(s)$ is the canonical system and it is represented by (8). Equations (15) and (16) show the two transform systems that one is used to encode position trajectories and another one for stiffness profiles. The output of the stiffness DMPs model, i.e., $\Omega_i = \{p_i, \dot{p}_i\}$ is also obtained from (18). Note that these two transform systems are driven by the same canonical system such that the phase synchronization can be guaranteed. It means that the appropriate stiffness can be provided to the robot arm when it is needed. We use the notation $p$ to represent the stiffness because the variable stiffness is evaluated from EMG signals and it can be seen as a stiffness indicator (see Section II-A). We compute the stiffness DMPs model using the indicator [see (4)] instead of the gains of all joints to reduce the computations.

The whole framework is demonstrated in Fig. 4 that is modified from [Ref-22]. The calculation procedure for stiffness DMPs is similar to the process of movement DMPs and only needs minor modifications, i.e., replacing the input $x$ with $p$ and choosing proper parameters, such as the spring and damping coefficients, and the number of basis functions.

[Fig. 4: Extended framework of the DMPs system. Two sets of transform systems are used to represent for position trajectories and stiffness profiles, respectively. The two systems are driven by the same canonical system using the same temporal scaling coefficient $\tau$ in order to satisfy phase synchronization.]

To learn the weights from multiple demonstrations, we take a direct way to determine the weights. First, each demonstration is evaluated with a score of the scale from 1 to 10 according to its corresponding performance. For each demonstration, a coefficient $\kappa_i$ is related to the scores $\pi_i$ and defined as follows:

$$\kappa_i = \frac{\pi_i}{\sum_{i=1}^{L}\pi_i} \tag{17}$$

where $L$ is the total number of the demonstrations. Then, the final DMPs output $\Omega = \{x, \dot{x}, p\}$ is computed as

$$\Omega = \sum_{i=1}^{L}\kappa_i\Omega_i. \tag{18}$$

Thus, the multiple demonstrations can be integrated together to yield a final output.
