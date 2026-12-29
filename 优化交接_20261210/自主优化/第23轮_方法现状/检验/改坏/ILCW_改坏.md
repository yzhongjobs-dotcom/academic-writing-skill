# II. QUASI-STATIC MANIPULATION

## A. Assumption

For the planar robotic hand system composed of two one-degree-of-freedom fingers (Fig. 1), we assume that 1) the friction between all bodies is negligible, 2) the object, fingers, and fixed environment are rigid polygons, and 3) each joint is assigned velocity control or torque control. Assumption 1 is set for the purpose of simplifying our discussion.

[Fig. 1: Whole-arm object manipulation from an initial grasp to a goal grasp by a velocity-controlled finger and a torque-controlled finger]

## B. Manipulation Model

The kinematics and statics of the robotic hand system are formulated to obtain a quasi-static manipulation model. To plan quasi-static manipulation based on a forward kinematics approach, the velocity of the object must be uniquely determined for a given velocity of a subset of joints.

Relative motions between two rigid bodies at $n$ frictionless contact points are constrained in the normal direction of the contact surface. Categorizing two fingers as a velocity-controlled finger and a torque-controlled finger yields the following kinematic constraints:

$$\begin{bmatrix} \boldsymbol{G}_n^T & -\boldsymbol{J}_{nT} \end{bmatrix} \begin{bmatrix} \dot{\boldsymbol{x}}_O \\ \dot{\theta}_T \end{bmatrix} = \boldsymbol{J}_{nV}\dot{\theta}_V \tag{1}$$

where $\dot{\theta}_V$ and $\dot{\theta}_T$ are the joint velocities of the velocity-controlled finger and the torque-controlled finger, respectively, $\boldsymbol{J}_{nV}$ and $\boldsymbol{J}_{nT} \in \Re^{n\times 1}$ are the normal Jacobian matrices corresponding to $\dot{\theta}_V$ and $\dot{\theta}_T$, respectively, $\boldsymbol{x}_O \in \Re^3$ is the position and orientation of the object, and $\boldsymbol{G}_n \in \Re^{3\times n}$ is the normal grasp matrix. If matrix $\begin{bmatrix} \boldsymbol{G}_n^T & -\boldsymbol{J}_{nT} \end{bmatrix} \in \Re^{n\times 4}$ in (1) is nonsingular, then the velocity of the object can be derived uniquely from (1) for a given joint velocity of the velocity-controlled finger, $\dot{\theta}_V$.

To perform quasi-static manipulation, the remaining torque-controlled finger must apply the joint driving torque to satisfy static equilibrium. The maximum and minimum joint torques of the torque-controlled finger that satisfy the equilibrium conditions are obtained by solving the following quadratic programing problem

$$\begin{aligned} \text{maximize} \quad & \tau_T^2 \quad \left(\text{or minimize } \tau_T^2\right) \\ \text{subj. to} \quad & \begin{bmatrix} \boldsymbol{G}_n \\ -\boldsymbol{J}_{nT}^T \end{bmatrix} \boldsymbol{f}_n = \begin{bmatrix} -\boldsymbol{g}_O \\ g_T - \tau_T \end{bmatrix} \\ & \boldsymbol{f}_n > \boldsymbol{0} \\ & -\tau_{limit} \le \tau_T \le \tau_{limit} \end{aligned} \tag{2}$$

where $\tau_T$ is the joint driving torque of the torque-controlled finger, $\boldsymbol{f}_n \in \Re^n$ is the normal contact compressive force vector, $\boldsymbol{g}_O \in \Re^3$ is the gravity force vector applied to the object, $\tau_{limit}$ is the limitation torque of the actuators, and $g_T$ is the joint torque induced by gravity, respectively.

The torque range, $\mathcal{T}$, which is applicable for quasi-static manipulation, is bounded by the maximum and minimum joint torques, $\tau_{Tmax}$ and $\tau_{Tmin}$, as in

$$\mathcal{T} = \{\tau_T \mid \tau_{Tmin} \le \tau_T \le \tau_{Tmax}\} \tag{3}$$

The optimal joint torque is determined within the torque range to enhance manipulation stability.

We summarize the control strategies for whole-arm manipulation based on the above manipulation model. First, the formulations (1) and (2) imply that the joint velocity, $\dot{\theta}_V$, of the velocity-controlled finger and the joint torque, $\tau_T$, of the torque-controlled finger can be regarded as inputs of the manipulation system. The velocity of the object, $\dot{\boldsymbol{x}}_O$, can be considered to be an output of the manipulation system. Second, the velocity-controlled finger provides a kind of artificial geometric constraint for the object, and the torque-controlled finger applies an appropriate contact force to the object to maintain equilibrium. The details are shown in [Ref-7].

# III. FINGER CONTROL MODES

This section presents a novel method for the assignment of control modes to each finger. A velocity-controlled finger is used as supporting planes to guide and constrain an object into a desired configuration in order to enhance robustness against modeling error. The object is geometrically constrained not only by the environment but also by the velocity-controlled finger.

Geometric constraints imposed on the object by the velocity-controlled finger and the environment are formulated as follows. Extracting the submatrices $\boldsymbol{G}_V$ and $\boldsymbol{G}_E$, which correspond to the velocity-controlled finger and the environment, from the grasp matrix, $\boldsymbol{G}_n$, in (1) yields the following constraint matrix:

$$\boldsymbol{G}_C = \begin{bmatrix} \boldsymbol{G}_E & \boldsymbol{G}_V \end{bmatrix}^T \tag{4}$$

Let $\Delta\boldsymbol{x}_O$ be the infinitesimal displacement of the object. When the object maintains contact with the velocity-controlled finger and the environment even if the object changes its location slightly, the following geometric constraint is satisfied:

$$\boldsymbol{G}_C^T \Delta\boldsymbol{x}_O = \boldsymbol{0} \tag{5}$$

If $\boldsymbol{G}_C$ has full rank, (5) has only one solution $\Delta\boldsymbol{x}_O = \boldsymbol{0}$. This means that the position and orientation of the object are uniquely determined as long as the object is in contact with the velocity-controlled finger and the environment. Similar formulation is found in the problem of a fixturing layout [Ref-13].

Consider two cases of control mode assignment for the planar grasp of an object shown in Fig. 2(a). The lines at the contact points indicate the contact normal. The constraint of the contact of a line segment is equivalent to the conjugation of the constraint at both endpoints of the line segment.

[Fig. 2: Geometric constraints imposed on the object by the velocity-controlled finger and the environment]

When the velocity control mode and the torque control mode are assigned to the left and right fingers, respectively, the object is uniquely positioned and cannot move without breaking contact with the left finger and/or the environment because $\boldsymbol{G}_C$ has full rank. To manipulate the object while maintaining this geometric constraint, neither the positioning errors of the velocity-controlled finger nor the uncertainties of the object shape are allowed; thus, it becomes difficult to control the velocity-controlled finger.

Conversely, when the velocity control mode and the torque control mode are assigned to the right and left fingers, respectively, the object can rotate while in contact with the right finger and the environment. The rank of $\boldsymbol{G}_C$ is not full. Even if positioning errors and shape errors occur, the object may be manipulated while maintaining contact with the velocity-controlled finger and the environment by the torque-controlled finger pushing the object compliantly against the velocity-controlled finger and the environment.

To achieve the above compliant manipulation by the torque/velocity-controlled fingers, the finger control modes are determined as shown below. First, consider two grasps in which the velocity control mode is assigned to either the right or the left finger, and calculate the rank of $\boldsymbol{G}_C$ for each grasp. Next, select a grasp that has a smaller rank. For the grasp of Fig. 2(a), the velocity control mode should be assigned to the right finger, as explained above. When both grasps have the same rank for whichever finger is velocity-controlled (Fig. 2(b)), the control mode can be determined on the basis of the control strategy.

The above discussion suggests that the control mode for each finger should be appropriately changed in the course of the manipulation according to the change of contact states. Fig. 3 demonstrates the necessity of switching finger control modes. The object is rotated counterclockwise around the vertex contacting the environment. The velocity control mode and the torque control mode are initially assigned to the left and right fingers, respectively, based on the above procedure. When the contact state is changed from the left grasp to the right grasp, the finger control modes should be interchanged between the left and right fingers. The above method is incorporated into the manipulation planning algorithm [Ref-7], as discussed later.

[Fig. 3: Switching finger control modes]

# IV. ITERATIVE LEARNING CONTROL

A novel iterative learning control scheme is presented. The scheme consists of two types of controllers which have been already proposed so far. The PD-type iterative learning controller [Ref-14] is used for the velocity-controlled finger to follow the desired trajectory, and the optimization-based iterative learning controller [Ref-15] is used for the torque-controlled finger to maintain the equilibrium conditions. The whole-arm manipulation is achieved by the coordination of the two iterative learning controllers.

## A. Velocity-controlled Finger

The velocity-controlled finger acts as a supporting surface. The control objective is to make the velocity-controlled finger track a desired trajectory perfectly in order to guide the object into the desired configuration. In practice, the velocity-controlled finger is subjected to forces applied by the torque-controlled finger through the object as well as the object weight, and these forces vary irregularly from one trial to the next. The feedback gain cannot be increased arbitrarily because of the limitation of actuator torques, unmodeled dynamics, and nonlinearity. It is therefore difficult to suppress the effect of these forces by using conventional feedback control methods alone. For this reason, an iterative learning controller, which finds the feedforward control input through a sequence of repetitive operations, is used together with a feedback controller to compensate for them.

The control input torque to the velocity-controlled finger at the $k$th trial is given by

$$u_k = k_P e_k + k_D \dot{e}_k + \tau_{V,k} \tag{6}$$

where subscript $k$ is the trial number, $e_k = \theta_{Vd} - \theta_{V,k}$ is the error signal between the desired joint angle and the measured one, and $k_P$ and $k_D$ are feedback gains. The first and second terms of the right-hand side represent the feedback control signals and the third term, $\tau_{V,k}$, shows the feedforward control signal. It is assumed that the desired joint trajectory is generated by the manipulation planner in advance.

An iterative learning control scheme is applied to obtain the above feedforward control signal. A discrete-time updating law is given by

$$\begin{aligned} \tau_{V,k+1}(t) = {} & \tau_{V,k}(t) + k_{LP} e_k(t+1) \\ & + k_{LD}(e_k(t+1) - e_k(t)) \end{aligned} \tag{7}$$

where $t$ is the discrete time index, and $k_{LP}$ and $k_{LD}$ are the learning gains with positive constants, respectively. The feedforward control signal for the $k+1$th trial is determined by adding the control signal at the previous trial to the proportional and derivative contribution of the sampled tracking error at the previous trial. This type of iterative learning control scheme is called PD-type iterative learning control, which does not require an accurate model for implementation. It has been shown that the error converges to zero by properly choosing the learning gains [Ref-14].

The algorithm is formulated as shown below:

1) Conduct the $k$th trial of manipulation by applying the control signal obtained from (6) to the velocity-controlled finger. During the trial, an entire time sequence of error data is stored.
2) The feedforward control signal for the next trial is calculated by substituting the stored data into (7).
3) Set $k \leftarrow k+1$, and go back to step 1.

The feedforward control signal at the first trial is set as $\tau_{V,1}(t) = 0$ for all $t$. Thus, in the early stage of learning, the feedback control signal is dominant over the feedforward learning control signal. However, as the number of trials increases, the feedforward learning control signal becomes dominant.

## B. Torque-controlled Finger

The torque-controlled finger applies a contact force to an object to maintain equilibrium during quasi-static manipulation. The torque range that satisfies the equilibrium conditions can be derived from (2) and (3). In practice, all the joint torques within the torque range obtained sometimes do not act in equilibrium because of modeling errors and control errors. The control objective is to find a feasible joint torque trajectory that can make the object follow the desired motion certainly using real robotic fingers.

An optimization-based iterative learning control scheme is employed to achieve the objective. The following quadratic cost function is given to minimize the object tracking error:

$$J_k(t) = \frac{1}{2}\boldsymbol{e}_{O,k}(t+1)^T \boldsymbol{W} \boldsymbol{e}_{O,k}(t+1) \tag{8}$$

where $\boldsymbol{e}_{O,k}(t) = \boldsymbol{x}_{Od}(t) - \boldsymbol{x}_{O,k}(t)$ is the error signals between the desired posture (position and orientation) of the object and the measured one, and $\boldsymbol{W}$ is a weighting matrix with positive definite that determines the importance of errors. It is assumed that the desired object trajectory and the torque range are generated by the manipulation planner in advance and that the object posture during a trial is available from visual sensors.

Several techniques can find an optimal solution that minimizes the cost function. The steepest descent method is employed, which is one of the basic techniques used for solving unconstrained minimization problems. This method is based on finding solutions iteratively to reduce the cost function and can be formulated without requiring an accurate model of the controlled system as shown below. A method based on optimization principles is presented in [Ref-16]. This method can select control parameters automatically, however an accurate model of the system is required in advance.

The updating law for joint torque, $\tau_{T,k}(t)$, to reduce $J_k(t)$ is given by

$$\tau_{T,k+1}(t) = \tau_{T,k}(t) - Q\left[k_{LT}\frac{\Delta J_k(t)}{\Delta\tau_{T,k}(t)}\right] \tag{9}$$

where $\Delta J_k(t)/\Delta\tau_{T,k}(t)$ is the approximation of the gradient of $J_k(t)$ with respect to $\tau_{T,k}(t)$, $k_{LT}$ is a positive scalar that defines the step length, and $Q[\ ]$ is a zero-phase low-pass filter to improve robustness to uncertainties at high frequencies. The joint torque derived from (9) is used directly as the feedforward control input signal for quasi-static manipulation and dynamic manipulation, which is discussed later.

The algorithm is formulated as shown below:

1) Conduct the first trial ($k = 1$) of manipulation by applying an appropriate joint torque trajectory $\tau_{T,1}(t)$, which is determined based on the results of manipulation planning. An entire time sequence of $J_1(t)$ is stored during the trial.
2) Set an appropriate joint torque trajectory $\tau_{T,2}(t)(\neq \tau_{T,1}(t))$, which is determined based on the results of manipulation planning, for the second trial ($k = 2$).
3) Conduct the $k$th trial of manipulation by applying a given joint torque trajectory $\tau_{T,k}(t)$. An entire time sequence of $J_k(t)$ is stored during the trial.
4) To calculate the joint torque for the next trial, the following steps are executed for the entire time sequence.
   a) Compute $\Delta J_k(t)/\Delta\tau_{T,k}(t)$ using the Adams-Moulton schemes, where $\Delta J_k(t) = (J_k(t) - J_{k-1}(t))/J_1(t)$ and $\Delta\tau_{T,k}(t) = (\tau_{T,k}(t) - \tau_{T,k-1}(t))/\tau_{T,1}(t)$.
   b) If the condition for convergence given by $|\Delta J_k(t)| \le \varepsilon_J$ is satisfied, the update for time $t$ is not performed. Otherwise, compute the joint torque for the next trial by substituting the gradient approximation, $\Delta J_k(t)/\Delta\tau_{T,k}(t)$, into (9).
   c) If the updated control input goes beyond the torque range for the quasi-static manipulation case or enters the torque range for the dynamic manipulation case, then the joint torque is set as $\tau_{T,k+1}(t) = \tau_{T,k}(t)$.
5) Set $k \leftarrow k+1$, and go back to step 3.

As mentioned above, the novel control scheme consists of two types of iterative learning controllers. Both iterative learning controllers may have convergence differences. A convergence analysis should be performed to show that the object tracking errors converge to zero by the repetition of trials. In this paper, instead of the theoretical analysis, we conduct experiments to show the validity of the controller described by (7) and (9).
