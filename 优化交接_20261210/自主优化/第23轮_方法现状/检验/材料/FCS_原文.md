# II. CONTROL SYSTEM STRUCTURE

A class of controlled plants is characterized by the transfer function $P(s)$

$$P(s) = k_P / [s(1 + T_\Sigma s)] \tag{1}$$

where $k_P$ is the controlled plant gain, and $T_\Sigma$ is the small time constant or the sum of parasitic time constants. $P(s)$ can be viewed as a simplified linearized model of the controlled plant in servo systems with industrial applications [Ref-28]–[Ref-31]. The parameter variance leads to complex and attractive control problems when very good control CS performance indices are required in the conditions of low-cost automation solutions.

PI controllers can cope with the accepted class of plants because they ensure good dynamics with respect to set-point modifications and zero asymptotic error for constant disturbance inputs, including additive ones applied to the plant's input. Proportional controllers are not sufficient in this context. Because the following main control aims:

1) high-performance indices in set-point tracking;
2) regulation with respect to load disturbance inputs

can be fulfilled rather difficultly by PI controllers, one typical approach is to design two-degree-of-freedom (2-DOF) controllers with advantages over the one-degree-of-freedom ones [Ref-32], [Ref-33].

Considering the actuator and measuring element dynamics negligible, such as they can be included to $P(s)$, acceptable CS performance with respect to set-point and load disturbance inputs can be obtained if the plant is included to the 2-DOF CS referred to as set-point filter structure [Ref-34] in strict relation with PI–derivative controllers. One of such structures is shown in Fig. 1, where $r$ is the set point, $d_1$, $d_2$, and $d_3$ are the load disturbance inputs, $F$ is the set-point filter, and $C$ is the main PI controller with the transfer functions

[Fig. 1: Set-point filter CS structure.]

$$\begin{aligned} C(s) &= k_c(1 + T_i s)/s = k_C[1 + 1/(T_i s)], \qquad k_C = T_i k_c \\ F(s) &= 1/(1 + T_i s) \end{aligned} \tag{2}$$

having the parameters $k_C(k_c)$ as the controller gain, $T_i$ as integral time constant, $e$ as the control error, $u$ as the control signal, $y$ as the controlled output, and $r_1$ as the filtered set point.

Good CS performance indices can be ensured with 2-DOF PI controllers tuned in terms of Kessler's symmetrical optimum method referred in [Ref-35]. An improvement can be achieved by the extended symmetrical optimum (ESO) method [Ref-36] that guarantees a good tradeoff to desired CS performance indices by means of a single design parameter. However, the main drawback of 2-DOF linear CS structures is the reduction of the overshoot paid by slower set-point responses, although regulation is done. Therefore, the need for fuzzy control is justified, and it leads to the design of PI-FCs.

The transfer of the linear control design results to the FC design aims a new and attractive low-cost fuzzy control solution to ensure CS performance enhancement. Hence, the combination of the fuzzy control and the ESO method is completely justified.

# III. OVERVIEW ON ILC

The controlled plant is considered to be characterized by the following discrete-time linear time-invariant single-input single-output system:

$$y_j(k) = P(q)u_j(k) + d(k) \tag{3}$$

where

- $d$: exogenous input signal (for example, load disturbance input) that repeats each iteration/trial;
- $j$: index of current iteration;
- $q$: forward time-shift operator;
- $P(q)$: proper rational function of the plant with the relative degree of $m \in N^*$ and the delay of $mT_s$;
- $T_s$: sampling period;
- $k$: index of current sampling interval.

The transfer function $P(q)$ is supposed to be asymptotically stable; if not, it can be stabilized in the first phase in a conventional CS, the ILC being applied afterward like in cascade CSs.

Considering the sequences of $N$ samples of plant inputs and output

$$\begin{aligned} & u_j(k), \quad k \in M_u, \quad d(k), \quad k \in M_d, \quad y_j(k), \quad k \in M_d \\ & M_u = \{0, 1, \ldots, N-1\} \\ & M_d = \{m, m+1, \ldots, N+m-1\} \end{aligned} \tag{4}$$

the control error can be defined as follows:

$$e_j(k) = r(k) - y_j(k), \quad r(k), \quad k \in M_d. \tag{5}$$

The popular quadratic ILC (Q-ILC) algorithm is expressed according to the following:

$$u_{j+1}(k) = Q(q)[u_j(k) + L(q)e_j(k+1)] \tag{6}$$

where $Q(q)$ is the Q-filter, and $L(q)$ is the learning function.

In order to analyze the CS with ILC algorithm in the time-domain, the controlled plant in (3) is expanded as an infinite power series by polynomial division

$$P(q) = p_m q^{-m} + p_{m+1}q^{-m-1} + p_{m+2}q^{-m-2} + \cdots \tag{7}$$

with the Markov coefficients $p_m$, where $m = 1, 2, \ldots$. Next, (3) and (5) are written down for $k \in M_d$, making use of (7). The variables and coefficients are arranged in matrices, resulting in the lifted form of plant dynamics

$$\mathbf{y}_j = \mathbf{P}\mathbf{u}_j + \mathbf{d} \qquad \mathbf{e}_j = \mathbf{r} - \mathbf{y}_j \tag{8}$$

with the matrix $\mathbf{P}$ and vectors defined in the following:

$$\begin{aligned} \mathbf{P} &= \begin{bmatrix} p_m & 0 & \ldots & 0 \\ p_{m+1} & p_m & \ldots & 0 \\ \ldots & \ldots & \ldots & \ldots \\ p_{m+N-1} & p_{m+N-2} & \ldots & p_m \end{bmatrix} \\ \mathbf{y}_j &= [y_j(m) \;\; y_j(m+1) \;\; \ldots \;\; y_j(m+N-1)]^{\mathrm{T}} \\ \mathbf{u}_j &= [u_j(0) \;\; u_j(1) \;\; \ldots \;\; u_j(N-1)]^{\mathrm{T}} \\ \mathbf{d} &= [d(m) \;\; d(m+1) \;\; \ldots \;\; d(m+N-1)]^{\mathrm{T}} \\ \mathbf{e}_j &= [e_j(m) \;\; e_j(m+1) \;\; \ldots \;\; e_j(m+N-1)]^{\mathrm{T}} \\ \mathbf{r} &= [r(m) \;\; r(m+1) \;\; \ldots \;\; r(m+N-1)]^{\mathrm{T}}, \qquad j = 1, 2, \ldots. \end{aligned} \tag{9}$$

The lifted form of the ILC algorithm in (6) can be expressed in a similar manner in situations when $Q(q)$ and $L(q)$ are noncausal functions with the following impulse responses:

$$\begin{aligned} Q(q) &= \cdots + q_{-2}q^2 + q_{-1}q + q_0 + q_1q^{-1} + q_2q^{-2} + \cdots \\ L(q) &= \cdots + l_{-2}q^2 + l_{-1}q + l_0 + l_1q^{-1} + l_2q^{-2} + \cdots. \end{aligned} \tag{10}$$

Thus, the lifted form of (6) is the following:

$$\mathbf{u}_{j+1} = \mathbf{Q}(\mathbf{u}_j + \mathbf{L}\mathbf{e}_j) \tag{11}$$

where the matrices $\mathbf{Q}$ and $\mathbf{L}$ are defined as follows:

$$\begin{aligned} \mathbf{Q} &= \begin{bmatrix} q_0 & q_{-1} & \ldots & q_{-N+1} \\ q_1 & q_0 & \ldots & q_{-N+2} \\ \ldots & \ldots & \ldots & \ldots \\ q_{N-1} & q_{N-2} & \ldots & q_0 \end{bmatrix} \\ \mathbf{L} &= \begin{bmatrix} l_0 & l_{-1} & \ldots & l_{-N+1} \\ l_1 & l_0 & \ldots & l_{-N+2} \\ \ldots & \ldots & \ldots & \ldots \\ l_{N-1} & l_{N-2} & \ldots & l_0 \end{bmatrix}. \end{aligned} \tag{12}$$

In conclusion, (8) and (11) will result in the lifted form of the mathematical model of CS with Q-ILC algorithm

$$\mathbf{u}_{j+1} = \mathbf{Q}(\mathbf{I} - \mathbf{L}\mathbf{P})\mathbf{u}_j + \mathbf{Q}\mathbf{L}(\mathbf{r} - \mathbf{d}). \tag{13}$$

Similar calculations, making use of (3) and (6), will lead to the mathematical model of CS with Q-ILC algorithm expressed in the $z$-domain

$$\begin{aligned} u_{j+1}(z) = {} & Q(z)[1 - zL(z)P(z)]u_j(z) \\ & + zQ(z)L(z)[r(z) - d(z)]. \end{aligned} \tag{14}$$

Equation (14) illustrates the well-accepted result that ILC control is a 2-D system, i.e., information propagation occurs in two independent directions.

The models presented in (13) and (14) outline that the properties of CS also including its transient behavior depend mainly on the matrix $\mathbf{Q}(\mathbf{I} - \mathbf{L}\mathbf{P})$ and the function $Q(z)[1 - zL(z)P(z)]$. Imposing a desired CS behavior (expressed in terms of performance indices) in the conditions of a 2-D system is not a simple task, and a possible solution to deal with it is represented by fuzzy control. The necessary and sufficient condition for the asymptotic stability of the CS with Q-ILC algorithm can be expressed as

$$\rho(\mathbf{Q}(\mathbf{I} - \mathbf{L}\mathbf{P})) < 1 \tag{15}$$

with $\rho$ as the spectral radius. In the case of $N = \infty$, the sufficient asymptotic stability condition for CS with Q-ILC algorithm is as follows:

$$\|Q(z)[1 - zL(z)P(z)]\|_\infty < 1. \tag{16}$$

The asymptotic control error is zero for an asymptotically stable system if and only if the following is fulfilled:

$$Q(1) = 1. \tag{17}$$

If the CS with Q-ILC algorithm is asymptotically stable, then the asymptotic error can be expressed for the lifted form and the $z$-domain one in terms of (18) and (19), respectively,

$$\mathbf{e}_\infty = \left\{\mathbf{I} - \mathbf{P}[\mathbf{I} - \mathbf{Q}(\mathbf{I} - \mathbf{L}\mathbf{P})]^{-1}\mathbf{Q}\mathbf{L}\right\}(\mathbf{r} - \mathbf{d}) \tag{18}$$

$$e_\infty(z) = [1 - Q(z)] / \{1 - Q(z)[1 - zL(z)P(z)]\}[r(z) - d(z)]. \tag{19}$$

The ILC algorithm (6) can be combined with the conventional CSs employing feedback controllers that offer the following CS structures:

1) CS with serial ILC, where the control signal elaborated by the ILC algorithm $u_j(k)$ is added to the reference input before the feedback loop;
2) CS with parallel ILC, where $u_j(k)$ is added to the control signal produced by the feedback controller;
3) CS with current-iteration ILC

$$u_{j+1}(k) = Q(q)[u_j(k) + L(q)e_j(k+1)] + C(q)e_j(k+1) \tag{20}$$

where $C(q)$ stands for the proper rational function of the feedback controller.

These three CS structures can employ simplified ILC algorithms with proportional–derivative (PD)-type learning functions

$$u_{j+1}(k) = u_j(k) + k_p e_j(k+1) + k_d[e_j(k+1) - e_j(k)] \tag{21}$$

$$u_{j+1}(k) = u_j(k) + k_p e_j(k) + k_d[e_j(k+1) - e_j(k)] \tag{22}$$

where $k_p$ is the proportional gain, and $k_i$ is the derivative gain.

# IV. NEW FUZZY CONTROL SOLUTIONS

The proposed FCS structures are fuzzified versions of the three CSs with ILC algorithms described shortly in Section III. They are referred to as FCS with serial ILC [in Fig. 2(a)], FCS with parallel ILC [in Fig. 2(b)], and FCS with current-iteration ILC [in Fig. 2(c)]. The additional blocks in Fig. 2 represent the following: ILCA as ILC algorithm, M as memory, and FC as FC highlighted as nonlinear block. The nomenclature of all variables in Fig. 1 is kept according to the previous sections, and the inputs are assumed to be repetitive.

[Fig. 2: (a) FCS structure with serial ILC. (b) FCS structure with parallel ILC. (c) FCS structure with current-iteration ILC.]

The three FCS structures shown in Fig. 2 make use of FCs to replace the linear block $C$ in Fig. 1 in order to ensure the improvement of CS performance indices in the conditions of low-cost automation solutions. The presentation of the unified design method for all three FCS structures is focused on Takagi–Sugeno PI-FCs that fuzzify the linear PI controllers and play the role of FC in Fig. 2.

This paper suggests Takagi–Sugeno PI-FCs due to their advantage of bumpless interpolators between separately designed linear PI controllers. The PI-FCs are discrete-time controllers with the structure shown in Fig. 3(a), where the block B-FC is the FC without dynamics. The dynamics results by the numerical differentiation of the control error $e_k$ expressed as the rate of control error $\Delta e(k)$ and the numerical integration of the rate of control signal $\Delta u(k)$

[Fig. 3: Takagi–Sugeno PI-FC structure without (a) input and output scaling and (b) input membership functions.]

$$\begin{aligned} \Delta e(k) &= (e(k) - e(k-1))/T_s \\ \Delta u(k) &= (u(k) - u(k-1))/T_s \end{aligned} \tag{23}$$

with the subscript $j$ standing for the current trial will be omitted starting with (22) to simplify the presentation.

B-FC is a nonlinear two-input single-output system, which includes among its nonlinearities the scaling of inputs and output as part of its fuzzification module. The fuzzification is solved in terms of the regularly distributed input membership functions shown in Fig. 3(b). Other membership function distributions can modify the controller's nonlinearities according to the designer's option but aiming the low-cost implementation.

In order to design the Takagi–Sugeno PI-FCs, it is necessary to start with the separate design of two continuous-time linear PI controllers, which are referred to as PI-C$_1$ (with the parameters $k_c^1$ and $T_i^1$) and PI-C$_2$ (with the parameters $k_c^2$ and $T_i^2$). The PI controller parameters should be tuned to ensure small settling time for the linear CS with PI-C$_1$ and small overshoot for the linear CS with PI-C$_2$. The PI-FCs will interpolate between these two separately designed linear PI controllers in order to obtain better CS performance indices in comparison with the CS with 2-DOF PI controllers. Next, two digital PI controllers with the recurrent equations [(24)] are discretized from the continuous-time controllers PI-C$_1$ and PI-C$_2$

$$\Delta u^f(k) = K_P^f\Delta e(k) + K_I^f e(k), \qquad f = \overline{1,2} \tag{24}$$

with the superscript $f$ pointing out one of the two linear PI controllers PI-C$_f$, where $f = \overline{1,2}$. The parameters $K_P^1$, $K_I^1$, $K_P^2$, and $K_I^2$ can be calculated according to (25) in case of Tustin's method

$$\begin{aligned} K_P^f &= k_c^f\left(T_i^f - T_s/2\right) \\ K_I^f &= k_c^f, \qquad f = \overline{1,2}. \end{aligned} \tag{25}$$

B-FC makes use of the MAX and MIN operators in the inference engine, and it employs the weighted average method for defuzzification. The inference engine in B-FC operates in terms of the rule base expressed as the decision table presented in Table I. The $i$th rule in this complete rule base $R^i$, where $i = \overline{1,25}$, has the general form

$$\begin{aligned} R^i : {} & \text{IF } \left(e(k) \text{ IS } E_k^i \text{ AND } \Delta e(k) \text{ IS } DE_k^i\right) \\ & \text{THEN } \Delta u(k) = \Delta u^f(k), \quad f = \overline{1,2}; \quad i = \overline{1,25} \end{aligned} \tag{26}$$

where $i$, $i = \overline{1,25}$ denotes the superscript highlighting the current rule, and $E_k^i$ and $DE_k^i$ are the fuzzy sets of the linguistic terms (LTs) corresponding to the input variables $e(k)$ and $\Delta e(k)$, respectively. The rule consequents are calculated in terms of (24), and Table I points out the possible reduction of the rule base to only two rules.

TABLE I: DECISION TABLE OF B-FC

| $\Delta e(k)$ \ $e(k)$ | NB | NS | ZE | PS | PB |
|---|---|---|---|---|---|
| PB | $\Delta u^1(k)$ | $\Delta u^2(k)$ | $\Delta u^2(k)$ | $\Delta u^1(k)$ | $\Delta u^1(k)$ |
| PS | $\Delta u^2(k)$ | $\Delta u^1(k)$ | $\Delta u^2(k)$ | $\Delta u^2(k)$ | $\Delta u^1(k)$ |
| ZE | $\Delta u^2(k)$ | $\Delta u^2(k)$ | $\Delta u^1(k)$ | $\Delta u^2(k)$ | $\Delta u^2(k)$ |
| NS | $\Delta u^1(k)$ | $\Delta u^2(k)$ | $\Delta u^2(k)$ | $\Delta u^1(k)$ | $\Delta u^2(k)$ |
| NB | $\Delta u^1(k)$ | $\Delta u^1(k)$ | $\Delta u^2(k)$ | $\Delta u^2(k)$ | $\Delta u^1(k)$ |

Because the controlled plant is a continuous-time system and the FC is a discrete-time one, the presence of a zero-order hold in FCS structure is necessary. Choosing the value of $T_s$ in accordance with the requirements of quasi-continuous digital control and taking account of the definitions in (23), it is fully justified to consider that $e(k)$ corresponds to $e(t)$, $\Delta e(k)$ corresponds to $\dot{e}(t)$, and $\Delta u(k)$ corresponds to $\dot{u}(t)$. Accepting this approximation, it is convenient to consider the Takagi–Sugeno PI-FCs as continuous-time FCs with the input variables $e(t)$ and $\dot{e}(t)$, the output variable $\dot{u}(t)$, and the rule bases expressed in (26). This continuous-time characterization will enable the stability analysis of the FCS.

The proposed design method dedicated to the accepted class of Takagi–Sugeno PI-FCs consists of the following design steps.

Step 1) Apply a continuous-time design method to tune the parameters of the continuous-time linear controllers PI-C$_1$ and PI-C$_2$ and the set-point filter $F$ as functions of the desired CS performance indices. Set an adequate value of $T_s$, which is accepted by quasi-continuous digital control, and take account of the necessary presence or the zero-order hold. Next, discretize the transfer function of the plant resulting in $P(q)$, the set-point filter, and the continuous-time PI controllers, and calculate the parameters of the two quasi-continuous digital PI controllers by means of (25).

Step 2) Design one of the ILC algorithms, i.e., set the parameters in $Q(q)$ and $L(q)$ to fulfill the conditions (15)–(17).

Step 3) Set the value of parameter $B_e$ of the Takagi–Sugeno PI-FCs according to the designer's experience, and apply (27) corresponding to the modal equivalence principle [Ref-37] to obtain the value of $B_{\Delta e}$

$$B_{\Delta e} = B_e \cdot \max_{f=\overline{1,2}}\left\{K_I^f/K_P^f\right\}. \tag{27}$$

The three design steps highlight the fact that the only parameter to be determined heuristically is $B_e$. The stability analysis of the FCS to be presented as follows will offer sufficient inequality-type global asymptotic stability conditions. These conditions are useful in setting the value of $B_e$, and they also enable proper parameter setting in the ILC algorithms. To derive the stability conditions, the controlled plant is accepted as characterized by a single-input single-output $n$th order nonlinear system with the state-space model

$$\begin{aligned} \dot{\mathbf{x}} &= \mathbf{f}(\mathbf{x}) + \mathbf{b}(\mathbf{x})u + \mathbf{w} \\ y &= g(\mathbf{x}) + \nu \end{aligned} \tag{28}$$

where $\mathbf{x} = [x_1 \;\; x_2 \;\; \cdots \;\; x_n]^{\mathrm{T}} \in X \subset R^n$ is the state vector, $X$ is the universe of discourse, $\mathbf{w} = [w_1 \;\; w_2 \;\; \cdots \;\; w_n]^{\mathrm{T}}$ and $\nu$ are the continuous load disturbance inputs $g$, and $\mathbf{f}$ and $\mathbf{b}$ are the continuous and nonconstrained nonlinear vector functions

$$\begin{aligned} \mathbf{f}(\mathbf{x}) &= [f_1(\mathbf{x}) \;\; f_2(\mathbf{x}) \;\; \ldots \;\; f_n(\mathbf{x})]^{\mathrm{T}} \\ \mathbf{b}(\mathbf{x}) &= [b_1(\mathbf{x}) \;\; b_2(\mathbf{x}) \;\; \ldots \;\; b_n(\mathbf{x})]^{\mathrm{T}} \end{aligned} \tag{29}$$

the initial state vector $\mathbf{x}_0$ is known, and the independent time variable $t$ related to input (control signal) $u$, controlled output $y$, and state variables is absent in order to ensure the simplicity of presentation. The Takagi–Sugeno FC controlling the plant [(28)] has the same operating mechanism employed in the block B-FC, and the $i$th rule in the rule base $R^i$, $i = \overline{1,n_R}$ is as follows:

$$\begin{aligned} R^i : {} & \text{IF } \left(x_1 \text{ IS } X_1^i \text{ AND } x_2 \text{ IS } X_2^i \text{ AND} \ldots \text{AND } x_n \text{ IS } X_n^i\right) \\ & \text{THEN } u = u^i(\mathbf{x}), \qquad i = \overline{1,n_R} \end{aligned} \tag{30}$$

- $X_l^i$, where $l = \overline{1,n}$: fuzzy sets of the LTs corresponding to the state variables $x_i$;
- $u^i(\mathbf{x})$: control signal elaborated in the rule $R^i$, where $i = \overline{1,n_R}$, with the firing strength $\alpha^i \in [0, 1]$, where $i = \overline{1,n_R}$;
- AND: t-norm;
- $n_R$: number of rules.

For any state vector that collects the FC inputs $\mathbf{x} \in X$, if the firing strength $\alpha^i \in [0, 1]$ corresponding to the fuzzy control rule $R^i$ is zero, then this rule will be referred to as inactive; otherwise, it will be called an active fuzzy rule [Ref-38]. It is assumed that for any $\mathbf{x} \in X$, there exists at least one nonzero $\alpha^i$ among all rules. Therefore, the control signal calculated by the FC can be expressed in (31), considering only all active fuzzy rules under the conditions of the accepted operating mechanism

$$u(\mathbf{x}) = \left[\sum_{i=1,\alpha^i\ne0}^{n_R}\alpha^i(\mathbf{x})u^i(\mathbf{x})\right] \Bigg/ \left[\sum_{i=1,\alpha^i\ne0}^{n_R}\alpha^i(\mathbf{x})\right] \qquad \forall\mathbf{x} \in X. \tag{31}$$

In this context, the notion of active region of the fuzzy control rule $R^i$ is introduced in (32), which is defined as the set

$$X^{iA} = \left\{\mathbf{x} \in X | \alpha^i(\mathbf{x}) \ne 0\right\} \subset X, \qquad i = \overline{1,n_R}. \tag{32}$$

Let the Lyapunov function candidate $V$, which is positive definite, radially unbounded, and continuously partially differentiable, be

$$V : X \to R, \qquad V(\mathbf{x}) = \mathbf{x}^{\mathrm{T}}\mathbf{P}\mathbf{x} \tag{33}$$

where $\mathbf{P} \in R^{n\times n}$ is a positive definite matrix. Accepting the unforced FCS, which is characterized by the absence of load disturbance inputs in (28) ($\mathbf{w} = \mathbf{0}$ and $\nu = 0$), the derivative of $V$ with respect to time $\dot{V}$ can be calculated according to (34), considering the closed-loop system state trajectories subject to the controlled plant dynamics (28)

$$\begin{aligned} \dot{V}(\mathbf{x}) &= F(\mathbf{x}) + B(\mathbf{x})u(\mathbf{x}) \\ F(\mathbf{x}) &= \mathbf{f}^{\mathrm{T}}(\mathbf{x})\mathbf{P}\mathbf{x} + \mathbf{x}^{\mathrm{T}}\mathbf{P}\mathbf{f}(\mathbf{x}) \\ B(\mathbf{x}) &= \mathbf{b}^{\mathrm{T}}(\mathbf{x})\mathbf{P}\mathbf{x} + \mathbf{x}^{\mathrm{T}}\mathbf{P}\mathbf{b}(\mathbf{x}). \end{aligned} \tag{34}$$

The definition of the following sets is needed prior to the formulation of the stability analysis theorem:

$$\begin{aligned} B^0 &= \{\mathbf{x} \in X | B(\mathbf{x}) = 0\} \\ B^+ &= \{\mathbf{x} \in X | B(\mathbf{x}) > 0\} \\ B^- &= \{\mathbf{x} \in X | B(\mathbf{x}) < 0\}. \end{aligned} \tag{35}$$

The new global asymptotic stability analysis approach based on Krasovskii–LaSalle's global invariant set theorem [Ref-27] can be expressed in terms of Theorem 1

*Theorem 1:* Let the FCS be described by the controlled plant in (28) and the Takagi–Sugeno FC with the fuzzy control rules $R^i$, where $i = \overline{1,n_R}$, in (31), and $\mathbf{x} = \mathbf{0}$ an equilibrium point. If a function $V$ exists, as defined in (33), and (36)–(38) are fulfilled

$$F(\mathbf{x}) \le 0 \qquad \forall\mathbf{x} \in B^0 \tag{36}$$

$$\begin{aligned} & u^i(\mathbf{x}) \le -F(\mathbf{x})/B(\mathbf{x}) \quad \text{for } \mathbf{x} \in X^{iA} \cap B^+ \\ & u^i(\mathbf{x}) \ge -F(\mathbf{x})/B(\mathbf{x}) \quad \text{for } \mathbf{x} \in X^{iA} \cap B^-; \quad i = \overline{1,n_R} \end{aligned} \tag{37}$$

$$\begin{aligned} & \{\mathbf{x} \in X | \mathbf{x}(t) = \mathbf{0} \text{ for } t \ge 0\} \subset \left\{\mathbf{x} \in X | \dot{V}(\mathbf{x}) = 0\right\} \\ & \{\mathbf{x} \in X | \exists\mathbf{x}(t) \ne \mathbf{0} \text{ for } t \ge 0\} \not\subset \left\{\mathbf{x} \in X | \dot{V}(\mathbf{x}) = 0\right\} \end{aligned} \tag{38}$$

then, the FCS will be globally asymptotically stable at the origin.

The proof of Theorem 1 is presented in the Appendix. What should be pointed out is that Theorem 1 offers inequality-type sufficient conditions (36)–(38) for the global asymptotic stability of the accepted FCS with Takagi–Sugeno FCs. The main idea is to prove that the Lyapunov function candidate is negative semidefinite in the active region of each fuzzy control rule in order to prove further that the FCS is globally asymptotically stable at the origin in the sense of Lyapunov.

It is important to notice that the absence of load disturbance inputs in (28) and the global asymptotic stability proven in the vicinity of the equilibrium at the origin does not reduce the generality of Theorem 1 and related sufficient inequality-type global asymptotic stability conditions. The stability analysis at other equilibrium points, if they exist for the forced FCS characterized by nonzero inputs, can be performed by expressing the state-space model as a function of error dynamics. This needs the proper definition of nonlinear state transforms or the design of state observers for $n > 2$.

For the accepted servo system controlled by Takagi–Sugeno PI-FCs, in order to apply the global asymptotic stability analysis at the origin in case of quasi-continuous digital control, the state variables are as follows:

$$x_1 = e = r - y \qquad x_2 = \dot{x}_1. \tag{39}$$

Hence, $n = 2$, and the state-space model of the controlled plant can be transformed to (28) with

$$\begin{aligned} & \mathbf{f}(\mathbf{x}) = \begin{bmatrix} x_2 \\ -(1/T_\Sigma)x_2 \end{bmatrix}, \quad \mathbf{b}(\mathbf{x}) = \begin{bmatrix} 0 \\ -k_P/T_\Sigma \end{bmatrix} \\ & \mathbf{w} = \begin{bmatrix} 0 \\ w_2 \end{bmatrix}, \quad g(\mathbf{x}) = -x_1 \\ & \nu = r, \quad w_2 = \ddot{r} + (1/T_\Sigma)\dot{r}_1 - \ddot{d} + \dot{d}/T_\Sigma. \end{aligned} \tag{40}$$

The relationships (39) and (40) are useful in setting the value of $B_e$. The application of Theorem 1 is straightforward by taking account of (39) and (40).
