# II. Method

## A. Problem Formulation and Contact Response

Consider a robot that scans a fixed surface along paths that vary from pass to pass. The objective is to maintain a constant contact force $F^\ast$ by adjusting the axial position reference of the tool. A coarse geometric model specifies the nominal axial position $s_0(\mathbf x)$ at each planar location $\mathbf x\in\Omega\subset\mathbb R^2$. The nominal position may include a prescribed precompression. The local surface deviations and contact stiffness are unknown.

Let $s$ denote the actual axial position in the workpiece frame, with the positive direction chosen to increase the contact force within the operating range. At the measured planar location $\mathbf x$, the axial displacement from the nominal position is

$$
z=s-s_0(\mathbf x).
$$

At a planned location $\mathbf x^p$, a correction $u$ specifies the axial position reference

$$
s^{\mathrm{ref}}=s_0(\mathbf x^p)+u.
$$

Both locations are expressed in the coordinates of Appendix A. The nominal path ahead is known, but the displacement attained at each location depends on how the tool follows the reference.

A correction learned for one grid cell [Xia23] does not specify how the force varies with displacement at a neighboring location. We therefore learn the force response as a function of both location and displacement. Each completed contact observation updates the response field. The controller uses the updated field to evaluate candidate displacements along the nominal path and revise the uncommitted corrections within the same pass.

Let $F$ and $F^m$ denote the actual and measured contact forces, respectively. With measurement noise $\nu_F$, the corresponding force errors are

$$
e=F-F^\ast,\qquad
e^{m}=F^{m}-F^\ast=e+\nu_F.
\tag{1}
$$

For a locally elastic contact [Xia23], we approximate the force error over the operating range by

$$
f_e(\mathbf x,z)=a(\mathbf x)+k(\mathbf x)z,
\tag{2}
$$

where $a$ is the modeled force error at the nominal position and $k$ is the effective contact stiffness. For example, if contact begins at $s_c$, the elastic relation $F=k(z-h)$ with $h=s_c-s_0$ gives $a=-kh-F^\ast$. The intercept thus depends on both stiffness and the offset of the contact onset from the nominal position. If both coefficients were known and $k>0$, the displacement required to attain $F^\ast$ would be

$$
z^\ast(\mathbf x)=-\frac{a(\mathbf x)}{k(\mathbf x)}.
\tag{3}
$$

A single force measurement cannot determine both coefficients in (3). It does constrain their linear combination at the measured displacement.

Let $k_0$ denote the nominal stiffness. Subtracting $k_0z_i$ from the measured error at the $i$th contact observation gives the linear observation model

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

Each row in (4) represents one group of $B$ consecutive samples ($B=8$ in simulation). As in (A1), we transform the mean measured planar position to obtain $\mathbf x_i$ and average the axial displacements and forces over the same group to obtain $z_i$ and $F_i^m$. The effective error $\varepsilon_i$ accounts for measurement noise and the approximation of the response over the group by its value at a single location.

The measured displacement determines the row $\mathbf h_i^{\mathsf T}$ through which the field is observed. We use the idea of conditioning a field on indirect observations [Gu23] with the contact relation in (4) as the observation operator.

## B. Spatial Representation of the Contact Response

To use observations at one location to predict the response at another, we place a two-output Gaussian process (GP) prior on the coefficients in (4),

$$
\boldsymbol{\theta}(\mathbf{x})
\sim\mathcal{GP}\left(
\mathbf 0,\,
\kappa(\mathbf{x},\mathbf{x}')\mathbf P
\right),
\tag{5}
$$

where $\kappa$ is a normalized spatial kernel and $\mathbf P\succ0$ is the $2\times2$ prior covariance of the intercept and stiffness deviation. We prescribe $\kappa$ and estimate $\mathbf P$ offline from simulated force measurements (Appendix A). Both remain fixed during scanning.

Conditioning (5) directly on all observations requires a dense covariance matrix that grows with each observation. Fitting independent models to smaller regions would preclude sharing information across regions. We use a common set of anchors to share information across the surface and retain the residual correlations within each region.

### 1) Shared spatial response and local conditional residuals

A spatial process can be decomposed into a coarse prediction and its residual [Katzfuss17]. We use the partially independent conditional (PIC) approximation [Snelson07] for the residual dependence.

Let $\mathbf U=\{\mathbf u_1,\ldots,\mathbf u_M\}$ be a fixed set of spatial anchors and let $\mathbf f\in\mathbb R^{2M}$ collect the two response coefficients at each anchor. For two sets of locations $\mathbf X$ and $\mathbf Y$, denote the matrix of pairwise kernel values by $\mathbf K_{XY}$. The anchor responses satisfy

$$
\mathbf f\sim\mathcal N
\left(\mathbf0,\mathbf K_{UU}\otimes\mathbf P\right),
\tag{6}
$$

where $\otimes$ denotes the Kronecker product. For $\mathbf K_{UU}\succ0$, define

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

where $\mathbf k_{xU}$ is the row vector of kernel values between $\mathbf x$ and the anchors.

Each location is assigned to the block of its nearest anchor, i.e., $g(\mathbf x)=\arg\min_j\|\mathbf x-\mathbf u_j\|^2$, with ties resolved by the anchor index. The response field is represented by

$$
\boldsymbol{\theta}(\mathbf x)
=
\mathbf D_0(\mathbf x)\mathbf f+
\boldsymbol{\eta}_{g(\mathbf x)}(\mathbf x),
\tag{8}
$$

where the zero-mean Gaussian residuals are independent of $\mathbf f$ and have covariance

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

Within a block, adding the covariance of the residual to that of the shared prediction recovers the covariance in (5). Across blocks, only the common anchors contribute to the covariance. The model can be queried at arbitrary coordinates, although the predictions need not be continuous across block boundaries.

### 2) Likelihood of contact observations

Collect the $n_g$ contact locations and observations in block $g$ in $\mathbf X_g$ and $\mathbf r_g$, respectively. Let $\mathbf H_g\in\mathbb R^{n_g\times2}$ contain the corresponding rows $\mathbf h_i^{\mathsf T}$. Using local row indices within each block, define

$$
\begin{aligned}
\mathbf W_g&=\mathbf K_{gU}\mathbf K_{UU}^{-1},\\
[\mathbf B_g]_{i,:}
&=[\mathbf W_g]_{i,:}\otimes\mathbf h_i^{\mathsf T},
\end{aligned}
\tag{10}
$$

where the subscript $g$ denotes $\mathbf X_g$ in kernel matrices. The matrix $\mathbf B_g\in\mathbb R^{n_g\times2M}$ maps the anchor responses to the conditional observation means.

For given locations and displacements, we model $\varepsilon_i$ as independent zero-mean Gaussian errors of variance $R>0$, independent of the field. Substituting (8) into (4) yields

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

where $\odot$ denotes the Hadamard product. For observations $i$ and $j$, the residual covariance $c(\mathbf x_i,\mathbf x_j)\mathbf P$ enters (11) through its projection onto $\mathbf h_i$ and $\mathbf h_j$.

For the given observation design, (9) yields the likelihood of the observations $\mathcal D$ in all blocks,

$$
p(\mathcal D\mid\mathbf f)
=\prod_g p(\mathbf r_g\mid\mathbf f).
\tag{12}
$$

## C. Recursive Reconstruction From Contact Observations

### 1) Update of the shared response

Combining the block likelihoods in (12) with the prior in (6) gives the posterior information matrix and vector of the anchor responses,

$$
\begin{aligned}
\mathbf J
&=\mathbf J_0+
\sum_g\mathbf B_g^{\mathsf T}
\mathbf S_g^{-1}\mathbf B_g,\\
\mathbf b_f
&=\sum_g\mathbf B_g^{\mathsf T}
\mathbf S_g^{-1}\mathbf r_g,\\
\mathbf J_0
&=\mathbf K_{UU}^{-1}\otimes\mathbf P^{-1}.
\end{aligned}
\tag{13}
$$

The posterior covariance and mean of the anchor responses are given by

$$
\mathbf V_f=\mathbf J^{-1},
\qquad
\mathbf m_f=\mathbf V_f\mathbf b_f.
\tag{14}
$$

Although the blocks are conditionally independent, successive observations in the same block share a residual process. To account for their correlation, we factor $\mathbf S_g=\mathbf L_g\mathbf L_g^{\mathsf T}$ and store the lower triangular Cholesky factor $\mathbf L_g$ and the whitened rows

$$
\mathbf A_g
=\mathbf L_g^{-1}
\begin{bmatrix}\mathbf B_g&\mathbf r_g\end{bmatrix}.
\tag{15}
$$

Appending observations to the block leaves the old rows of (15) unchanged (Appendix B). Let $[\,\mathbf E_n\ \mathbf y_n\,]$ denote the appended rows. Starting from $(\mathbf J_0,\mathbf0)$, we update (13) by

$$
\begin{aligned}
\mathbf J^+&=\mathbf J+\mathbf E_n^{\mathsf T}\mathbf E_n,\\
\mathbf b_f^+&=\mathbf b_f+\mathbf E_n^{\mathsf T}\mathbf y_n.
\end{aligned}
\tag{16}
$$

The controller retains the anchor information and each block’s locations, observation directions, interpolation weights, and factors across passes.

For fixed anchors, covariance parameters, block assignments, and observation rows, (16) gives the batch posterior in (13)–(14) under the PIC model. The anchor information matrix has dimension $2M\times2M$. Each local factor grows with the number of observations in its block.

### 2) Local correction of the predicted response

The anchor posterior in (14) provides the shared prediction at a query location $\mathbf x_\ast$. To recover the local variation in the response, we condition the residual at $\mathbf x_\ast$ on the measurements in its block $g=g(\mathbf x_\ast)$.

Let $\boldsymbol\theta_\ast=\boldsymbol\theta(\mathbf x_\ast)$, $\mathbf D_0=\mathbf D_0(\mathbf x_\ast)$, and $\mathbf S_{\ast0}=c(\mathbf x_\ast,\mathbf x_\ast)\mathbf P$. Given $\mathbf f$, the cross-covariance of $\mathbf r_g$ and $\boldsymbol\theta_\ast$ is

$$
\mathbf C_{g\ast}
=
\operatorname{diag}
\left(\mathbf k_{g\ast}-\mathbf W_g\mathbf k_{U\ast}\right)
\mathbf H_g\mathbf P.
\tag{17}
$$

Conditioning on the block observations gives

$$
\begin{aligned}
\mathbb E[\boldsymbol{\theta}_\ast\mid\mathbf f,\mathbf r_g]
={}&\mathbf D_0\mathbf f\\
&+\mathbf C_{g\ast}^{\mathsf T}\mathbf S_g^{-1}
(\mathbf r_g-\mathbf B_g\mathbf f).
\end{aligned}
\tag{18}
$$

Only the discrepancy $\mathbf r_g-\mathbf B_g\mathbf f$ contributes to the local correction. To separate the dependence on $\mathbf f$, define

$$
\begin{aligned}
\mathbf D_\ast&=\mathbf D_0-
\mathbf C_{g\ast}^{\mathsf T}\mathbf S_g^{-1}\mathbf B_g,\\
\mathbf c_\ast&=\mathbf C_{g\ast}^{\mathsf T}
\mathbf S_g^{-1}\mathbf r_g,\\
\mathbf S_\ast&=\mathbf S_{\ast0}-
\mathbf C_{g\ast}^{\mathsf T}
\mathbf S_g^{-1}\mathbf C_{g\ast}.
\end{aligned}
\tag{19}
$$

The conditional mean in (18) is $\mathbf D_\ast\mathbf f+\mathbf c_\ast$, with conditional covariance $\mathbf S_\ast$. Averaging over the anchor posterior in (14) gives the posterior mean and covariance of $\boldsymbol\theta_\ast$,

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

In an unvisited block, $\mathbf D_\ast=\mathbf D_0$, $\mathbf c_\ast=\mathbf0$, and $\mathbf S_\ast=\mathbf S_{\ast0}$. Observations elsewhere can still change the prediction through $\mathbf m_f$ and $\mathbf V_f$. Once the block is visited, (18) also corrects the local residual conditional on the same anchors.

### 3) Effect of additional contacts on prediction uncertainty

The effect of a new observation on a force prediction depends on the displacement at which the prediction is evaluated.

Consider the fixed Gaussian model in (4)–(12) with $R>0$. For given observation locations and directions, let $\boldsymbol\Sigma_\ast^-$ and $\boldsymbol\Sigma_\ast^+$ denote the posterior covariances at $\mathbf x_\ast$ before and after incorporating an additional group of observations $\mathbf r_n$. Given the preceding data, let $\mathbf S_{n\mid o}$ be the predictive covariance of $\mathbf r_n$ and $\mathbf C_{\ast n\mid o}$ the cross-covariance between $\boldsymbol\theta_\ast$ and $\mathbf r_n$. Gaussian conditioning yields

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

For a candidate axial displacement $z$, let $\mathbf h=[1,z]^{\mathsf T}$. Since $\mathbf S_{n\mid o}\succ0$, the reduction in the posterior variance of the modeled force error is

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

The variance decreases strictly if and only if $\mathbf C_{\ast n\mid o}^{\mathsf T}\mathbf h\ne\mathbf0$. In particular, a contact in another block can reduce the uncertainty of a force prediction through the shared anchors.

This result concerns the unadjusted posterior. Repeated measurements at the same location and displacement constrain only one linear combination in (4). Estimating both coefficients from measurements at that location alone requires variation in the axial displacement.

## D. Rolling-Horizon Reference Generation From Posterior Response Moments

### 1) Force-error risk at a given displacement

For a candidate displacement $z$, the variance in (22) contributes to the expected squared force error along with the squared posterior mean. At each planned location, (2) and (20) give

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

The coefficient of $z^2$ includes the stiffness variance, and the coefficient of $2z$ includes the covariance between the intercept and stiffness. Both can therefore affect the choice of displacement.

For reference generation, we restrict the predicted mean stiffness to a prescribed positive interval. Let $\boldsymbol\mu=[\mu_a,\mu_{\delta k}]^{\mathsf T}$ and denote the entries of $\boldsymbol\Sigma$ in (20) by $\sigma_{aa},\sigma_{ak},\sigma_{kk}$. The adjusted means are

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

where $0<\Delta k<k_0$ and $\epsilon_v>0$ bounds the denominator away from zero. The intercept adjustment follows the linear regression of the intercept on stiffness when $\sigma_{kk}\ge\epsilon_v$. We retain the covariance in (20) and use the adjusted means only for reference generation.

Using these adjusted moments, the controller evaluates the quadratic criterion

$$
\begin{aligned}
\widetilde{\mathcal R}(z)&=qz^2+2bz+\bar a^2+\sigma_{aa},\\
q&=\bar k^2+\sigma_{kk},\\
b&=\bar a\bar k+\sigma_{ak}.
\end{aligned}
\tag{25}
$$

The criterion coincides with (23) when the stiffness projection is inactive. Since $q>0$, the minimizing axial displacement in the absence of execution constraints is

$$
z^{\mathrm{stat}}=-\frac{b}{q}.
\tag{26}
$$

In the absence of uncertainty and with the projection inactive, (26) reduces to the ideal displacement in (3).

### 2) Reference corrections over the available nominal path

Setting $u=z^{\mathrm{stat}}$ does not generally produce the displacement in (26). The tool responds to the reference with a delay, and the next few commands have already been committed. We therefore optimize the corrections that can still be revised over a rolling horizon.

The controller retains the field across passes and clears the correction buffer at the start of each pass. The simulated axial servo starts each pass at zero displacement. Each pass comprises $N$ samples in complete groups of $B$. At $t=0,B,\ldots,N-B$, the controller uses only observations completed before $t$. Given a committed prefix of $L_p$ samples and a maximum horizon of $N_h$ samples, the first revisable index and the window length are

$$
a_t=t+L_p,\qquad
n_t=\min(N-a_t,N_h).
\tag{27}
$$

We retain the entries at $t,\ldots,a_t-1$. At each nominal location $\mathbf x^p_{a_t+j-1}$, $j=1,\ldots,n_t$, we evaluate $q_j,b_j$ using (20) and (24)–(25). The window shortens near the end of the pass.

To connect the new reference corrections to the last committed command $c_0=u_{a_t-1}$, we parameterize the correction trajectory by $K_t=\lceil n_t/B\rceil$ additional knots spaced $B$ sampling intervals apart. Let $\mathbf c=[c_1,\ldots,c_{K_t}]^{\mathsf T}$ and define the interpolation matrix by

$$
\begin{aligned}
\Psi_{j\ell}
&=\max\{1-|j/B-\ell|,0\},\\
\boldsymbol\Psi&=[\,\mathbf p\ \mathbf P_u\,],\\
\mathbf u&=\mathbf p c_0+\mathbf P_u\mathbf c,
\end{aligned}
\tag{28}
$$

where $j=1,\ldots,n_t$ and $\ell=0,\ldots,K_t$. The $j$th entry of $\mathbf u$ is the candidate axial reference correction at sampling instant $a_t+j-1$.

### 3) Predicted displacement under a candidate reference

We initialize the motion prediction with the most recent displacement sample, $\zeta_0=z_{t-1}$ for $t>0$, and set $\zeta_0=0$ at the start of a pass. The group mean $z_i$ in (4) is used for field estimation. To account for the assumed two-sample delay, we propagate $\zeta_0$ through the last two applied corrections, when available, followed by the two committed corrections awaiting execution. For the ordered queue

$$
\mathcal Q_t=
\left(u_{\max(t-2,0)},\ldots,u_{a_t-1}\right),
$$

we use the recursion

$$
\zeta_{\ell+1}
=d\zeta_\ell+(1-d)\mathcal Q_t[\ell],
\qquad
d=\exp(-T_s/\tau),
\tag{29}
$$

where $T_s$ is the nominal sampling period and $\tau$ is the assumed time constant. Denote the displacement obtained after processing the queue by $\zeta_t^q$.

For each candidate correction, we approximate the displacement after a delay of $\delta$ samples by

$$
\widehat z_{j+\delta\mid t}
=(1-\alpha)\zeta_t^q+\alpha[\mathbf u]_j,
\qquad j=1,\ldots,n_t-\delta.
\tag{30}
$$

We set $\delta=2$ and $\alpha=0.5$. Equation (29) ends at the last committed correction, so every prediction in (30) uses the same $\zeta_t^q$. This approximation describes motion relative to the nominal trajectory and omits tracking errors due to variations in $s_0(\mathbf x^p)$.

Substitution of (28) into (30) gives

$$
\begin{aligned}
\widehat{\mathbf z}&=\mathbf A\mathbf c+\mathbf v,\\
\mathbf A&=\alpha\mathbf P_u^{(r)},\\
\mathbf v&=(1-\alpha)\zeta_t^q\mathbf1+
\alpha\mathbf p^{(r)}c_0,
\end{aligned}
\tag{31}
$$

where $(r)$ selects the first $n_t-\delta$ rows. We pair these rows with the risks at indices $\delta+1,\ldots,n_t$ in the window. Under (30), the first $\delta$ displacements are unaffected by the new commands, and the last $\delta$ commands take effect beyond the window.

### 4) Reference optimization and execution

Let $\mathbf Q=\operatorname{diag}(q_{\delta+1},\ldots,q_{n_t})$ and $\mathbf b=[b_{\delta+1},\ldots,b_{n_t}]^{\mathsf T}$. Define the first-difference matrix $[\,\mathbf d_0\ \mathbf D\,]$ such that

$$
\mathbf D\mathbf c+\mathbf d_0c_0
=
[c_1-c_0,\ldots,c_{K_t}-c_{K_t-1}]^{\mathsf T}.
$$

To account for the predicted force error and penalize abrupt changes in the reference knots, we solve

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

where $\lambda>0$. The first two terms follow from the adjusted risk in (25), with terms independent of the decision variables omitted. The minimizer satisfies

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

For fixed $c_0$, the matrix $\mathbf D$ has full column rank. Since $\mathbf Q\succeq0$, any nonzero vector $\mathbf y\in\mathbb R^{K_t}$ satisfies

$$
\mathbf y^{\mathsf T}\mathbf M_t\mathbf y
=
\|\mathbf Q^{1/2}\mathbf A\mathbf y\|^2+
\lambda\|\mathbf D\mathbf y\|^2>0.
\tag{34}
$$

Thus, (32) has a unique minimizer for the given response predictions and execution approximation. The resulting reference correction sequence is

$$
\boxed{\mathbf u^\ast=\mathbf p c_0+\mathbf P_u\mathbf c^\ast.}
\tag{35}
$$

The controller writes (35) to buffer entries $a_t,\ldots,a_t+n_t-1$. At each sample from $t$ to $t+B-1$, the execution layer clips the buffered correction to the intersection of the magnitude and rate limits. The maximum change from the previous applied correction (initially zero) is the rate limit times the actual sampling interval. The applied value replaces the buffered value and drives the simulated servo.

The $B$ position and force measurements yield one observation through (A1) and (4). After updating the field by (16), the controller can revise the part of the previous plan that overlaps the next uncommitted window.

The variance reduction in (22) holds for the unadjusted Gaussian posterior. The uniqueness result in (34) applies to a single optimization before the execution limits are imposed. Neither result establishes convergence of the closed-loop force error.

---

# Appendix A. Spatial Coordinates, Covariance Function, and Prior Parameters

## A. Observation Aggregation and Coordinate Transformation

Let $\mathcal I_i$ contain the $B$ consecutive host samples associated with observation $i$. Denote the measured planar position in the workpiece frame by $\mathbf p_\ell^{m}$ and the measured axial position by $s_\ell^{m}$, both expressed in millimeters. The axial displacement at each sample is evaluated relative to the nominal position at the measured planar location. The observation supplied to (4) is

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

The simulation supplies $z_\ell$ directly as the output of the correction servo proxy. The spatial transformation used for both the measured positions and the nominal path is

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

The aggregation in (A1) approximates the response over a short interval by a measurement at its representative position.

The 40 anchors used in (6) are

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

The anchors are fixed independently of the traversal order. Their indices increase first along the first coordinate and then along the second coordinate.

## B. Spatial Covariance Function

The prescribed covariance function combines four spatial kernels and eight directional spectral kernels. Let $\Delta\mathbf x=\mathbf x-\mathbf x'$ and $\mathbf L=[108,72]^{\mathsf T}$. The first three kernels are

$$
\kappa_j^{G}(\Delta\mathbf x)
=
\exp\left(-\frac{\|\Delta\mathbf x\|^2}{2\ell_j^2}\right),
\quad j=1,2,3.
\tag{A4}
$$

The fourth kernel is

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

The directional kernels are constructed from the frequency set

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

where $m,n$ are integers. For direction $\varphi_j=j\pi/8$, $j=0,\ldots,7$, define

$$
\widetilde{\boldsymbol\omega}_j=
\begin{bmatrix}
\cos\varphi_j&\sin\varphi_j\\
-\sin\varphi_j&\cos\varphi_j
\end{bmatrix}\boldsymbol\omega .
$$

The spectral weights and corresponding kernels are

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

The normalized spatial covariance function in (5) is

$$
\kappa(\mathbf x,\mathbf x')=
\frac{
\displaystyle\sum_{j=1}^4\kappa_j^G(\Delta\mathbf x)
+\displaystyle\sum_{j=0}^7\kappa_j^S(\Delta\mathbf x)
+\rho\mathbf1_{\{\mathbf x=\mathbf x'\}}
}{12+\rho}.
\tag{A8}
$$

The last term represents a location-specific covariance component shared by repeated observations at exactly the same coordinates. Independent observation noise is included separately in (11). The normalization gives $\kappa(\mathbf x,\mathbf x)=1$.

## C. Prior Covariance of the Response Coefficients

The covariance $\mathbf P$ is estimated offline using simulated contact measurements at two axial displacements, $0$ and $\Delta z$, relative to the nominal position at each sampled location. Let $Y_0$ and $Y_\Delta$ denote the corresponding noisy force errors and define

$$
A_o=Y_0,\qquad
B_o=\frac{Y_\Delta-Y_0}{\Delta z}-k_0.
$$

With independent measurement noise of variance $\sigma_{\rm off}^2$ at the two positions, the noise-corrected second moments are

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

where the overbar denotes averaging over the offline measurements. The resulting covariance used with the zero-mean prior in (5) is

$$
\mathbf P=
\begin{bmatrix}
0.9479228791&0.3034855287\\
0.3034855287&0.1719820094
\end{bmatrix}.
\tag{A10}
$$

The entries have units of $\mathrm N^2$, $\mathrm N^2/\mathrm{mm}$, and $\mathrm N^2/\mathrm{mm}^2$ for $P_{aa}$, $P_{ak}$, and $P_{kk}$, respectively. The offline measurements specify a prior for online inference and do not provide a calibration of the surface being scanned.

## D. Parameters of the Current Implementation

| Quantity | Symbol | Value |
|---|---|---:|
| Desired contact force | $F^\ast$ | $5\ \mathrm N$ |
| Nominal stiffness | $k_0$ | $2\ \mathrm{N/mm}$ |
| Stiffness deviation bound | $\Delta k$ | $0.8\ \mathrm{N/mm}$ |
| Number of anchors | $M$ | 40 |
| Spatial kernel scales | $(\ell_1,\ell_2,\ell_3,\ell_4)$ | $(6,12,17,12)$ |
| Directional kernel scales | $(\ell_\parallel,\ell_\perp)$ | $(24,6.6)$ |
| Location-specific covariance weight | $\rho$ | 0.457 |
| Offline probe separation | $\Delta z$ | $0.8\ \mathrm{mm}$ |
| Offline measurement noise standard deviation | $\sigma_{\rm off}$ | $0.055\ \mathrm N$ |
| Assumed observation noise variance | $R$ | $0.055^2\ \mathrm N^2$ |
| Variance safeguard | $\epsilon_v$ | $10^{-12}\ (\mathrm{N/mm})^2$ |
| Nominal sampling period | $T_s$ | $20\ \mathrm{ms}$ |
| Samples per update and knot interval | $B$ | 8 |
| Committed prefix length | $L_p$ | 2 samples |
| Maximum prediction horizon | $N_h$ | 48 samples |
| Queue propagation time constant | $\tau$ | $0.4035\ \mathrm s$ |
| Response fraction | $\alpha$ | 0.5 |
| Prediction alignment delay | $\delta$ | 2 samples |
| Knot increment weight | $\lambda$ | $4\ \mathrm N^2/\mathrm{mm}^2$ |

The spatial kernel scales are expressed in the transformed coordinates in (A2). The assumed observation variance is a parameter of the learning model. The propagation time constant is borrowed from an existing servo identification on the transverse axis. Its applicability to axial reference corrections and to the complete axial motion along the nominal trajectory remains to be established.

---

# Appendix B. Incremental Update of the Conditional Likelihood

Consider a block with existing conditional covariance $\mathbf S_o=\mathbf L_o\mathbf L_o^{\mathsf T}$. Let $\mathbf S_n$ be the conditional covariance of the new observations and $\mathbf C_{on}$ the cross-covariance between the existing and new observations, computed from (11). The augmented covariance is

$$
\mathbf S_+=
\begin{bmatrix}
\mathbf S_o&\mathbf C_{on}\\
\mathbf C_{on}^{\mathsf T}&\mathbf S_n
\end{bmatrix}.
\tag{B1}
$$

Define

$$
\begin{aligned}
\mathbf T&=\mathbf L_o^{-1}\mathbf C_{on},\\
\mathbf L_n&=\operatorname{chol}
(\mathbf S_n-\mathbf T^{\mathsf T}\mathbf T).
\end{aligned}
\tag{B2}
$$

Let $\mathbf E_o=\mathbf L_o^{-1}\mathbf B_o$ and $\mathbf y_o=\mathbf L_o^{-1}\mathbf r_o$. The augmented Cholesky factor and the appended whitened rows are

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

For an empty block, the terms involving the existing observations are omitted. By block forward substitution,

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

Writing $\mathbf B_+=[\,\mathbf B_o^{\mathsf T}\ \mathbf B_n^{\mathsf T}\,]^{\mathsf T}$ and $\mathbf r_+=[\,\mathbf r_o^{\mathsf T}\ \mathbf r_n^{\mathsf T}\,]^{\mathsf T}$, we obtain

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

The first term in each expression has already been incorporated into the information system. Adding the second terms gives precisely the recursive update in (16).

---

# References

**[Xia23]** J. Xia, K. N. D. Widanage, R. Zhang, R. Parween, H. Godaba, N. Herzig, R. P. Glovnea, D. Huang, and Y. Li, “[Human-Robot Collaboration for Unknown Flexible Surface Exploration and Treatment Based on Mesh Iterative Learning Control](https://doi.org/10.1109/IROS55552.2023.10341612),” in *Proc. IEEE/RSJ Int. Conf. Intell. Robots Syst. (IROS)*, 2023, pp. 7923–7930.

**[Gu23]** J. Gu, K.-C. Wang, and S. Yeung, “[Generalizable Neural Fields as Partially Observed Neural Processes](https://openaccess.thecvf.com/content/ICCV2023/papers/Gu_Generalizable_Neural_Fields_as_Partially_Observed_Neural_Processes_ICCV_2023_paper.pdf),” in *Proc. IEEE/CVF Int. Conf. Comput. Vis. (ICCV)*, 2023.

**[Katzfuss17]** M. Katzfuss, “[A Multi-Resolution Approximation for Massive Spatial Datasets](https://doi.org/10.1080/01621459.2015.1123632),” *J. Amer. Stat. Assoc.*, vol. 112, no. 517, pp. 201–214, 2017.

**[Snelson07]** E. Snelson and Z. Ghahramani, “[Local and Global Sparse Gaussian Process Approximations](https://proceedings.mlr.press/v2/snelson07a.html),” in *Proc. 11th Int. Conf. Artif. Intell. Statist. (AISTATS)*, vol. 2, 2007, pp. 524–531.
