# 局部匿名比较

仅用同一目录的 input.md 核对事实。每组 A/B 同题，内容是局部小节，不要求背景或其他模块。按事实、逻辑、表达顺序评，硬伤直接判负。检查要求、理由、核心公式能否复现及结论范围，段落与相邻句是否连贯，词语是否自然。缺资料如实保留的局部占位不加减分，不能替作者补算法。对每对分别给出总评、逻辑、表达各自优胜方 A 或 B，把握、位置、具体依据、影响、硬伤与双方可改处。两稿接近也选较佳者并标低把握。

## 第1对 题甲

### 稿 A

### Estimation of the End-Effector Wrench

To estimate the contact wrench without a force sensor at the end effector, we first estimate the state $x_k\in\mathbb R^d$ that determines the external joint torques $H_kx_k$. The virtual measurement of this state is given by

$$
y_k=C_kx_k+v_k,\qquad C_k=E_{1,k}H_k,\qquad v_k\sim\mathcal N(0,R_k),
$$

where $C_k$ is known. The Gaussian process prediction of the residual in the preceding section provides the measurement noise covariance $R_k$.

Given the state mean $m_{k-1}$ and covariance $V_{k-1}$ at the previous sampling instant, the time update yields

$$
m^-=S_km_{k-1},\qquad B=S_kV_{k-1}S_k^\top+Q,
$$

where $S_k$ is the known state transition matrix. Since only a nominal value $Q$ is available for the process noise covariance, we use $B$ as the prior mean of the prediction error covariance $P$. Specifically, we assign an inverse Wishart prior to $P$ [47] and model the predicted state conditional on $P$ as

$$
P\sim\mathcal{IW}(d+\rho+1,\rho B),\qquad
x_k\mid P\sim\mathcal N(m^-,P),
$$

where $\rho>0$ and the two arguments of $\mathcal{IW}$ denote the degrees of freedom and the scale matrix, respectively.

We approximate the joint posterior of $x_k$ and $P$ by the product $q(x_k)q(P)$ using variational inference [10,46]. Let $m^i$ and $V^i$ denote the mean and covariance of the Gaussian factor $q(x_k)$ at iteration $i$, with $(m^0,V^0)=(m^-,B)$. For $i=0,\ldots,N-1$, we use the second moment $A_i$ of the prediction error $x_k-m^-$ under this factor to update $q(P)$. The updated factor and its mean $D_i$ are given by

$$
\begin{aligned}
A_i&=V^i+(m^i-m^-)(m^i-m^-)^\top,\\
q_i(P)&=\mathcal{IW}(d+\rho+2,\rho B+A_i),\\
D_i&=\mathbb E_{q_i}[P]=\frac{\rho B+A_i}{\rho+1}.
\end{aligned}
$$

The first iteration gives $D_0=B$. In subsequent iterations, a larger $\rho$ gives more weight to $B$ relative to $A_i$.

In the state update, we approximate the expected precision $\mathbb E_{q_i}[P^{-1}]$ by $D_i^{-1}$. The resulting gain and state moments are

$$
\begin{aligned}
K_i&=D_iC_k^\top(C_kD_iC_k^\top+R_k)^{-1},\\
m^{i+1}&=m^-+K_i(y_k-C_km^-),\\
V^{i+1}&=D_i-K_iC_kD_i.
\end{aligned}
$$

The gain is recomputed at each iteration for the same innovation $y_k-C_km^-$. After $N$ iterations, the pair $(m_k,V_k)=(m^N,V^N)$ enters the next time update. With $\hat x_k=m_k$, the six-dimensional contact wrench is estimated as

$$
\hat w_k=(J_k^\top)^\dagger H_k\hat x_k,
$$

where $J_k$ is the manipulator Jacobian and $\dagger$ denotes the Moore–Penrose pseudoinverse.

### 稿 B

In the absence of an end-effector force sensor, we infer the contact wrench from the external joint torques $H_kx_k$. To estimate these torques, we use the virtual measurement
$$
y_k=C_kx_k+v_k,\qquad C_k=E_{1,k}H_k,\qquad v_k\sim\mathcal N(0,R_k),
$$
where $x_k\in\mathbb R^d$ is the external torque state and $C_k$ is known. The Gaussian process model in the preceding section predicts the residual and provides the measurement noise covariance $R_k$. For the process noise, only a nominal covariance $Q$ is available.

Given the state estimate $m_{k-1}$ and its covariance $V_{k-1}$, the known state transition matrix $S_k$ yields the predicted mean and nominal prediction error covariance
$$
m^-=S_km_{k-1},\qquad B=S_kV_{k-1}S_k^\top+Q.
$$
Since $B$ depends on the nominal value of $Q$, we use it as the prior mean of the prediction error covariance $P$ and estimate $P$ jointly with $x_k$. The conditional state prediction and the inverse Wishart prior [47] are
$$
x_k\mid P\sim\mathcal N(m^-,P),\qquad
P\sim\mathcal{IW}(d+\rho+1,\rho B),\quad \rho>0,
$$
where the two arguments of $\mathcal{IW}$ denote the degrees of freedom and the scale matrix, respectively.

Using variational inference [10,46], we approximate the joint posterior given the measurements through time $k$ by $q(x_k)q(P)$. We initialize the Gaussian state factor $q^i(x_k)=\mathcal N(m^i,V^i)$ with $(m^0,V^0)=(m^-,B)$. For $i=0,\ldots,N-1$, we update the covariance factor using the second moment $A_i$ of the prediction error under $q^i(x_k)$,
$$
\begin{aligned}
A_i&=\mathbb E_{q^i(x_k)}[(x_k-m^-)(x_k-m^-)^\top]\\
   &=V^i+(m^i-m^-)(m^i-m^-)^\top,\\
q^{i+1}(P)&=\mathcal{IW}(d+\rho+2,\rho B+A_i).
\end{aligned}
$$
The state update requires the expected precision $\mathbb E_{q^{i+1}(P)}[P^{-1}]$. We approximate it by $D_i^{-1}$, where
$$
D_i=\mathbb E_{q^{i+1}(P)}[P]=\frac{\rho B+A_i}{\rho+1}.
$$
Increasing $\rho$ gives greater weight to the nominal covariance $B$ relative to $A_i$. The resulting gain and state update are
$$
\begin{aligned}
K_i&=D_i C_k^\top(C_kD_i C_k^\top+R_k)^{-1},\\
m^{i+1}&=m^-+K_i(y_k-C_km^-),\\
V^{i+1}&=D_i-K_i C_kD_i .
\end{aligned}
$$
Since $A_0=B$, the first update uses the nominal covariance. Subsequent iterations adjust the gain while retaining the same innovation $y_k-C_km^-$.

After $N$ iterations, we set $(m_k,V_k)=(m^N,V^N)$ for the next time update. With $\hat x_k=m_k$, the estimated six-dimensional contact wrench at the end effector is
$$
\hat w_k=(J_k^\top)^\dagger H_k\hat x_k,
$$
where $J_k$ is the manipulator Jacobian and $\dagger$ denotes the Moore–Penrose pseudoinverse.

## 第2对 题乙

### 稿 A

### Iterative Adjustment of the Reference Trajectory

The aerial robot repeats the contact detection task along a prescribed minimum-jerk trajectory $p_t$ [35,36]. On trial $j$, we scale the displacement along $p_t$ by a scalar $\zeta^j$ while keeping the initial position and duration fixed. This gives the reference trajectory
$
\begin{aligned}
p_r^j(t)&=p_t(t_0)+[p_t(t_f)-p_t(t_0)](10s^3-15s^4+6s^5)\zeta^j,\\
s&=\frac{t-t_0}{t_f-t_0},\qquad t_0\le t\le t_f.
\end{aligned}
$
With $\zeta^0=1$, the initial reference coincides with the task trajectory.

The admittance filter converts $p_r^j$ into the position command $p_c$. To evaluate the resulting motion, we use the measured position $p$ and contact force $f_e$ to compute the trial cost [14]
$
W_j=W(\zeta^j)=\int_{t_0}^{t_f}
\left(\|p-p_t\|_Q^2+\|f_e\|_R^2\right)\,dt,
$
where the positive definite diagonal matrices $Q$ and $R$ weight the tracking error and contact force, respectively. Thus, even as the reference changes, the tracking error is measured relative to the prescribed task trajectory. We seek to minimize $W(\zeta)$ without knowledge of the environmental inertia, damping, or stiffness.

Let $W^\ast$ denote the minimum cost. Following [37], we specify the desired evolution of the cost error as
$
W_{j+1}-W^\ast=\bar\delta(W_j-W^\ast),\qquad |\bar\delta|<1.
$
For a nonzero change in $\zeta$, let $g_j$ denote the secant slope of the cost between trials $j$ and $j+1$. Substituting $W_{j+1}=W_j+g_j(\zeta^{j+1}-\zeta^j)$ into the desired relation gives
$
g_j(\zeta^{j+1}-\zeta^j)=-(1-\bar\delta)(W_j-W^\ast).
$
The minimum $W^\ast$ is unknown, and $g_j$ depends on the outcome of the next trial. We use $W_j$ in place of the cost error and set the learning rate inversely proportional to the magnitude of the slope between trials $j-2$ and $j-1$. For $j\ge 2$ and a well-defined, nonzero slope, the update is
$
\begin{aligned}
\epsilon^j&=\frac{\mu}{\left|\dfrac{W_{j-1}-W_{j-2}}{\zeta^{j-1}-\zeta^{j-2}}\right|},
\qquad 0<\mu\le 1,\\
\zeta^{j+1}&=\zeta^j-\epsilon^jW_j.
\end{aligned}
$
For $W_j>0$, the update decreases $\zeta$ regardless of the sign of the past slope. Substituting the update into the secant relation gives $W_{j+1}-W_j=-g_j\epsilon^j W_j$. A decrease in cost thus requires $g_j>0$, and the update alone does not ensure the desired contraction.

### 稿 B

### Iterative Adjustment of the Reference Trajectory

In repeated aerial contact inspection, the admittance filter maps the reference trajectory $p_r$ to the position command $p_c$. Even under perfect tracking of $p_c$, contact forces can cause the actual position $p$ to deviate from $p_r$. We therefore adjust $p_r$ between trials while keeping the task trajectory $p_t$ fixed.

The task trajectory follows a minimum-jerk profile [35,36] from $p_t(t_0)$ to $p_t(t_f)$. On trial $j$, we scale the reference displacement from the initial position by a scalar $\zeta^j$,
$$
p_r^j(t)=p_t(t_0)+[p_t(t_f)-p_t(t_0)]
(10s^3-15s^4+6s^5)\zeta^j,\qquad
s=\frac{t-t_0}{t_f-t_0}.
$$
With $\zeta^0=1$, the initial reference coincides with $p_t$. Subsequent changes in $\zeta^j$ shift the reference endpoint along the line through the task endpoints while preserving the duration and normalized time profile.

To balance tracking accuracy against contact force, we seek to minimize the cost $W(\zeta)$ over $\zeta$. On each trial, we evaluate the cost [14] from the measured position $p^j$ and contact force $f_e^j$ as
$$
W_j=W(\zeta^j)=\int_{t_0}^{t_f}
\left(\|p^j(t)-p_t(t)\|_Q^2+\|f_e^j(t)\|_R^2\right)\,dt,
$$
where $Q$ and $R$ are positive definite diagonal matrices. The position error is thus measured relative to the same task trajectory on every trial.

Let $W^\ast$ denote the minimum cost. Following [37], we seek a contraction of the cost error of the form
$$
W_{j+1}-W^\ast=\bar\delta(W_j-W^\ast),\qquad |\bar\delta|<1.
$$
For a nonzero change in $\zeta$, let $g_j$ denote the slope between successive trials, so that $W_{j+1}-W_j=g_j(\zeta^{j+1}-\zeta^j)$. For $g_j\ne0$, the desired change in the reference parameter would then be
$$
\zeta^{j+1}-\zeta^j=-\frac{1-\bar\delta}{g_j}(W_j-W^\ast).
$$
The minimum cost is unknown, and $g_j$ depends on the outcome of trial $j+1$. To update the reference without knowing the inertia, damping, or stiffness of the environment, we use the measured cost $W_j$ and a learning rate inversely proportional to the magnitude of the slope between trials $j-2$ and $j-1$. The updated parameter for trial $j+1$ is given by
$$
\begin{aligned}
\zeta^{j+1}&=\zeta^j-\epsilon^j W_j,\\
\epsilon^j&=\frac{\mu}{\left|(W_{j-1}-W_{j-2})/
(\zeta^{j-1}-\zeta^{j-2})\right|},\qquad 0<\mu\le1.
\end{aligned}
$$
The learning rate is defined for $j\ge2$ when the two earlier trials differ in both parameter and cost. [Evidence needed: initial learning rates and the update for a zero or undefined slope.]

For $W_j>0$, the absolute value in the denominator ensures that $\zeta^{j+1}<\zeta^j$ regardless of the sign of the past slope. Substitution into the cost difference gives
$$
W_{j+1}-W_j=-g_j\epsilon^j W_j.
$$
Thus, the cost decreases only if $g_j>0$. Moreover, if $W^\ast>0$, the parameter update remains nonzero even at the minimum for any positive learning rate. The update alone therefore does not guarantee the desired contraction.

## 第3对 题甲

### 稿 A

### Estimation of the End-Effector Wrench

In the absence of a force sensor at the end effector, we estimate the external joint torques $H_kx_k$ from the virtual measurement
$
y_k=C_kx_k+v_k,\qquad C_k=E_{1,k}H_k,\qquad v_k\sim\mathcal N(0,R_k),
$
where $x_k\in\mathbb R^d$ is the torque state and $C_k$ is known. The Gaussian process model in the preceding section predicts the residual and provides the measurement noise covariance $R_k$. For the process noise covariance, however, only a nominal value $Q$ is available.

Given the state mean $m_{k-1}$ and covariance $V_{k-1}$ at the previous time step, the known transition matrix $S_k$ yields the predicted mean and nominal prediction covariance
$
m^-=S_km_{k-1},\qquad B=S_kV_{k-1}S_k^\top+Q.
$
To account for the uncertainty in the prediction covariance $P$, we assign it an inverse Wishart prior [47] with mean $B$. The resulting prediction model is
$
x_k\mid P\sim\mathcal N(m^-,P),\qquad
P\sim\mathcal{IW}(d+\rho+1,\rho B),\qquad \rho>0,
$
where the two arguments of $\mathcal{IW}$ specify the degrees of freedom and the scale matrix, respectively.

We use variational inference [10,46] to approximate the joint posterior of $x_k$ and $P$ by $q(x_k)q(P)$. Let $q_i(x_k)=\mathcal N(m^i,V^i)$, with $(m^0,V^0)=(m^-,B)$. At each iteration $i=0,\ldots,N-1$, the second moment of the prediction error under $q_i(x_k)$ determines the scale matrix of the covariance factor,
$
\begin{aligned}
A_i&=\mathbb E_{q_i(x_k)}[(x_k-m^-)(x_k-m^-)^\top]\\
   &=V^i+(m^i-m^-)(m^i-m^-)^\top,\\
q_i(P)&=\mathcal{IW}(d+\rho+2,\rho B+A_i).
\end{aligned}
$
The mean of $q_i(P)$ is a weighted average of $B$ and $A_i$,
$
D_i=\mathbb E_{q_i(P)}[P]=\frac{\rho B+A_i}{\rho+1}.
$
In the state update, we approximate the expected precision $\mathbb E_{q_i(P)}[P^{-1}]$ by $D_i^{-1}$. The resulting gain and state moments are
$
\begin{aligned}
K_i&=D_iC_k^\top(C_kD_iC_k^\top+R_k)^{-1},\\
m^{i+1}&=m^-+K_i(y_k-C_km^-),\\
V^{i+1}&=D_i-K_iC_kD_i.
\end{aligned}
$
After $N$ iterations, we set $m_k=m^N$ and $V_k=V^N$. We use the state estimate $\hat x_k=m_k$ to recover the six-dimensional contact wrench at the end effector as
$
\hat w_k=(J_k^\top)^\dagger H_k\hat x_k,
$
where $J_k$ is the manipulator Jacobian and $\dagger$ denotes the Moore–Penrose pseudoinverse.

### 稿 B

### Estimation of the End-Effector Wrench

In the absence of a force sensor at the end effector, we estimate the external joint torques $H_k x_k$ from the virtual measurement
$$
y_k=C_k x_k+v_k,\qquad C_k=E_{1,k}H_k,\qquad
v_k\sim\mathcal N(0,R_k),
$$
where $x_k\in\mathbb R^d$ is the torque state and $C_k$ is known. We obtain the measurement noise covariance $R_k$ from the Gaussian process prediction of the residual in the preceding section.

Given the previous state mean $m_{k-1}$ and covariance $V_{k-1}$, we compute the predicted mean $m^-$ and nominal prediction error covariance $B$ as
$$
m^-=S_km_{k-1},\qquad B=S_kV_{k-1}S_k^\top+Q,
$$
where $S_k$ is the known state transition matrix and $Q$ is the nominal process noise covariance. To account for uncertainty in $Q$, we assign the prediction error covariance $P$ an inverse Wishart prior [47] with mean $B$. The conditional state prediction and the prior are
$$
x_k\mid P\sim\mathcal N(m^-,P),\qquad
P\sim\mathcal{IW}(d+\rho+1,\rho B),\quad \rho>0,
$$
where the two arguments of $\mathcal{IW}$ denote the degrees of freedom and the scale matrix, respectively.

We use variational inference [10,46] to approximate the joint posterior of $x_k$ and $P$ by $q(x_k)q(P)$. Starting with $(m^0,V^0)=(m^-,B)$, we update the two factors in turn for $i=0,\ldots,N-1$. Under $q^i(x_k)=\mathcal N(m^i,V^i)$, the second moment of the prediction error $x_k-m^-$ is
$$
A_i=V^i+(m^i-m^-)(m^i-m^-)^\top.
$$
The resulting covariance factor and its mean are
$$
q^i(P)=\mathcal{IW}(d+\rho+2,\rho B+A_i),\qquad
D_i=\mathbb E_{q^i(P)}[P]=\frac{\rho B+A_i}{\rho+1}.
$$
Thus, $\rho$ weights the nominal covariance relative to the current second moment. Since $A_0=B$, the first measurement update uses $D_0=B$.

In the state update, we approximate the expected precision $\mathbb E_{q^i(P)}[P^{-1}]$ by $D_i^{-1}$. The gain and the moments of $q^{i+1}(x_k)$ are then given by
$$
\begin{aligned}
K_i&=D_i C_k^\top(C_kD_i C_k^\top+R_k)^{-1},\\
m^{i+1}&=m^-+K_i(y_k-C_km^-),\\
V^{i+1}&=D_i-K_iC_kD_i.
\end{aligned}
$$
Each iteration recomputes the gain for the same innovation $y_k-C_km^-$ and measurement noise covariance $R_k$. After $N$ iterations, we retain $(m_k,V_k)=(m^N,V^N)$ for the next prediction. With $\hat x_k=m_k$, the estimated six-dimensional contact wrench at the end effector is
$$
\hat w_k=(J_k^\top)^\dagger H_k\hat x_k,
$$
where $J_k$ is the manipulator Jacobian and $\dagger$ denotes the Moore–Penrose pseudoinverse.

## 第4对 题乙

### 稿 A

### Iterative Adjustment of the Reference Trajectory

In repeated aerial contact inspection, the task trajectory $p_t$ is prescribed, whereas the contact force depends on the unknown inertia, damping, and stiffness of the environment. We adjust the displacement of the reference trajectory $p_r$ supplied to the admittance filter while retaining the minimum-jerk time profile of $p_t$ [35,36]. On trial $j$, the reference is given by

$$
\begin{aligned}
p_r^j(t)&=p_t(t_0)+[p_t(t_f)-p_t(t_0)]
(10s^3-15s^4+6s^5)\zeta^j,\\
s&=\frac{t-t_0}{t_f-t_0},\qquad t_0\le t\le t_f.
\end{aligned}
$$

The scalar $\zeta^j$ determines the endpoint of the reference while leaving its initial position unchanged. With $\zeta^0=1$, the initial reference coincides with $p_t$.

To balance tracking accuracy and contact force, we seek to minimize the cost $W(\zeta)$ [14]. We evaluate the cost on trial $j$ from the measured position $p$ and contact force $f_e$ as

$$
W_j=W(\zeta^j)=\int_{t_0}^{t_f}
\left(\|p(t)-p_t(t)\|_Q^2+\|f_e(t)\|_R^2\right)\,dt,
$$

where $Q$ and $R$ are positive definite diagonal matrices and $\|a\|_Q^2=a^\top Qa$. The tracking error is thus evaluated against the same task trajectory on every trial.

Let $W^\ast$ denote the minimum cost. Following [37], we specify the desired evolution of the cost error as

$$
W_{j+1}-W^\ast=\bar\delta(W_j-W^\ast),\qquad |\bar\delta|<1.
$$

For distinct successive values of $\zeta$, define the secant slope $g_j$ by $W_{j+1}-W_j=g_j(\zeta^{j+1}-\zeta^j)$. The desired change in cost then requires

$$
g_j(\zeta^{j+1}-\zeta^j)=-(1-\bar\delta)(W_j-W^\ast).
$$

The minimum $W^\ast$ is unknown, and $g_j$ depends on the outcome of trial $j+1$. In the implemented update, we use the measured cost $W_j$ in place of the cost error and set the learning rate from the magnitude of the secant slope $g_{j-2}$ between trials $j-2$ and $j-1$. For $j\ge 2$ with $g_{j-2}$ finite and nonzero, the update is

$$
\begin{aligned}
\epsilon^j&=\frac{\mu}{\left|(W_{j-1}-W_{j-2})/(\zeta^{j-1}-\zeta^{j-2})\right|},
\qquad 0<\mu\le1,\\
\zeta^{j+1}&=\zeta^j-\epsilon^jW_j.
\end{aligned}
$$

[Evidence needed: Initial updates for $\zeta^1$ and $\zeta^2$.]

For a fixed positive cost, a larger slope magnitude yields a smaller change in $\zeta$ for the next trial. Since the update uses $W_j$ itself, it decreases $\zeta$ whenever $W_j>0$, even at a positive minimum. Hence, the update alone does not guarantee the desired contraction of the cost error.

### 稿 B

In repeated trials of the aerial contact inspection task, we adjust the reference $p_r$ supplied to the admittance filter while keeping the task trajectory $p_t$ fixed. The task trajectory follows a minimum-jerk profile [35,36] from $p_t(t_0)$ to $p_t(t_f)$. On trial $j$, we scale its displacement from the starting point by a scalar $\zeta^j$ to obtain
$$
\begin{aligned}
p_r^j(t)&=p_t(t_0)+[p_t(t_f)-p_t(t_0)]
(10s^3-15s^4+6s^5)\zeta^j,\\
s&=\frac{t-t_0}{t_f-t_0},\qquad \zeta^0=1 .
\end{aligned}
$$
The initial reference therefore coincides with $p_t$. Varying $\zeta^j$ changes the terminal displacement without changing the motion duration.

The admittance filter converts $p_r^j$ into the position command $p_c$. To balance tracking accuracy against contact force, we evaluate the cost [14] from the measured position $p$ and contact force $f_e$ on trial $j$,
$$
W_j=W(\zeta^j)=\int_{t_0}^{t_f}
\left(\|p-p_t\|_Q^2+\|f_e\|_R^2\right)\,dt,
$$
where $Q$ and $R$ are positive definite diagonal matrices and $\|a\|_Q^2=a^\top Qa$. Since the tracking error is measured relative to $p_t$, all trials are evaluated against the same trajectory.

Our objective is to minimize $W(\zeta)$. Let $W^\ast$ denote its minimum. Following [37], we seek a contraction of the cost error of the form
$$
W_{j+1}-W^\ast=\bar\delta(W_j-W^\ast),\qquad |\bar\delta|<1.
$$
For two distinct successive values of $\zeta$, define the secant slope $g_j$ by
$$
W_{j+1}-W_j=g_j(\zeta^{j+1}-\zeta^j).
$$
The desired change in $\zeta$ would then satisfy
$$
g_j(\zeta^{j+1}-\zeta^j)=-(1-\bar\delta)(W_j-W^\ast).
$$
The minimum cost is unknown, and $g_j$ depends on the outcome of the next trial. Since the environmental inertia, damping, and stiffness are unknown, we estimate the sensitivity of the cost to $\zeta$ from trials $j-2$ and $j-1$. For $j\geq 2$ and a finite, nonzero secant slope $g_{j-2}$, we use the measured cost $W_j$ in the update
$$
\begin{aligned}
\epsilon^j&=\frac{\mu}{\left|(W_{j-1}-W_{j-2})/(\zeta^{j-1}-\zeta^{j-2})\right|},
\qquad 0<\mu\leq 1,\\
\zeta^{j+1}&=\zeta^j-\epsilon^j W_j .
\end{aligned}
$$
The magnitude of $g_{j-2}$ scales the learning rate, but the update always decreases $\zeta$ when $W_j>0$. Substitution gives $W_{j+1}-W_j=-g_j\epsilon^j W_j$, so a positive cost decreases if and only if $g_j>0$. Even at $W_j=W^\ast>0$, the update changes $\zeta$. Thus, the learning law alone does not guarantee the desired contraction.