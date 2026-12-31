# II. Method

## A. Problem Formulation and Contact Response

Consider a robot performing successive scans of a fixed surface. Let \(\mathbf x\in\Omega\subset\mathbb R^2\) denote the planar location of the tool and \(s\in\mathbb R\) its actual position along the force control axis in a fixed workpiece coordinate frame. The positive axial direction is chosen such that advancing the tool increases the contact force within the operating range. A coarse geometric model provides a nominal axial position \(s_0(\mathbf x)\), which may include a prescribed nominal precompression. The local deviation of the actual surface from the nominal geometry and the contact stiffness are unknown.

We express the actual axial displacement from the nominal position as

\[
z=s-s_0(\mathbf x).
\]

The robot obtains \(z\) from its measured position and the given nominal geometry. The field coordinate \(\mathbf x\) is expressed in the spatial coordinates defined in Appendix A; \(s_0(\mathbf x)\) is evaluated at the corresponding physical location. At a nominal planar location \(\mathbf x^p\), a reference correction \(u\) specifies the axial position reference

\[
s^{\mathrm{ref}}=s_0(\mathbf x^p)+u.
\]

The nominal path of the subsequent motion is available to the controller, whereas the actual positions and forces along this path are unknown.

The objective is to generate the reference correction \(u\) that maintains a desired contact force \(F^\ast\) as the robot traverses the surface along different paths. In mesh iterative learning control [Xia23], the stiffness estimate and reference position are updated separately for each grid cell. We formulate spatial iterative learning as the reconstruction of a continuous-coordinate response field. Each contact measurement constrains the local response through the contact equation. These constraints recursively update the shared spatial response and its local conditional residuals. The controller then evaluates the predicted force error along the nominal path to revise the reference corrections over a rolling horizon.

Denote the actual contact force by \(F\) and the force measurement noise by \(\nu_F\). The actual and measured force errors are given by

\[
e=F-F^\ast,\qquad
e^{m}=F^{m}-F^\ast=e+\nu_F.
\tag{1}
\]

For a locally elastic surface, the contact force depends on the displacement of the tool relative to the undeformed surface and the local stiffness [Xia23]. Within the effective contact range, we model the force error at \(\mathbf x\) by the affine response

\[
f_e(\mathbf x,z)=a(\mathbf x)+k(\mathbf x)z,
\tag{2}
\]

where \(a(\mathbf x)\) is the force error predicted at the nominal axial position and \(k(\mathbf x)\) is the effective contact stiffness. To illustrate the physical meaning of the intercept, let \(s_c(\mathbf x)\) denote the axial position at which contact begins and define \(h(\mathbf x)=s_c(\mathbf x)-s_0(\mathbf x)\). The local elastic relation \(F=k(\mathbf x)[z-h(\mathbf x)]\) then gives \(a(\mathbf x)=-k(\mathbf x)h(\mathbf x)-F^\ast\). Here, \(h(\mathbf x)\) describes the unknown contact onset relative to the nominal position, including the effect of any prescribed nominal precompression. If both response coefficients were known and \(k(\mathbf x)>0\), the axial displacement yielding the desired force would be

\[
z^\ast(\mathbf x)=-\frac{a(\mathbf x)}{k(\mathbf x)}.
\tag{3}
\]

A single force measurement at a given axial displacement cannot determine both coefficients in (2). It does, however, constrain their joint values. This observation allows the robot to update its estimate of the contact response before the two coefficients can be identified separately.

Let \(k_0\) denote the nominal contact stiffness. We define the response coefficients and the observation model as

\[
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
\]

Here, \(i\) indexes the completed contact observations. The effective observation error \(\varepsilon_i\) accounts for measurement noise and deviations from the local response model. Each observation consists of the averages of the actual planar positions, axial displacements from the corresponding nominal positions, and measured forces over the same sampling interval, as described in Appendix A.

The formulation in (4) follows the idea of conditioning a field on indirect observations through a known forward operator [Gu23]. Here, the measured axial displacement determines the observation direction \(\mathbf h_i\), and the measured force constrains the response coefficients at the actual contact location.

## B. Spatial Representation of the Contact Response

We start with a two-output Gaussian process (GP) prior

\[
\boldsymbol{\theta}(\mathbf{x})
\sim\mathcal{GP}\left(
\mathbf 0,\,
\kappa(\mathbf{x},\mathbf{x}')\mathbf P
\right),
\tag{5}
\]

where \(\kappa(\mathbf{x},\mathbf{x}')\) is a normalized spatial covariance function and \(\mathbf P\in\mathbb R^{2\times2}\) is the prior covariance of the two response coefficients. The off-diagonal entries of \(\mathbf P\) describe the prior correlation between the force intercept and the stiffness deviation. We use a prescribed spatial kernel and estimate \(\mathbf P\) offline from simulated force measurements, as described in Appendix A. Both are fixed during online learning.

Direct conditioning of the GP in (5) on the complete contact history requires a dense observation covariance matrix whose dimension increases with every measurement. Partitioning the surface into independent local models reduces the size of each covariance matrix but prevents measurements in one region from informing predictions in another. To retain both spatial information sharing and local dependence, we represent the response by a shared spatial prediction and a locally correlated residual.

### 1) Shared spatial response and local conditional residuals

The decomposition of a spatial process into a coarse prediction and its residual has been used in multiresolution GP approximations [Katzfuss17]. We adopt the partially independent conditional (PIC) approximation [Snelson07] to represent the dependence of the contact responses across the surface.

Let \(\mathbf U=\{\mathbf u_1,\ldots,\mathbf u_M\}\) be a fixed set of spatial anchors and let \(\mathbf f\in\mathbb R^{2M}\) collect the two response coefficients at each anchor. For two sets of locations \(\mathbf X\) and \(\mathbf Y\), denote the matrix of pairwise kernel values by \(\mathbf K_{XY}\). The anchor responses satisfy

\[
\mathbf f\sim\mathcal N
\left(\mathbf0,\mathbf K_{UU}\otimes\mathbf P\right),
\tag{6}
\]

where \(\otimes\) denotes the Kronecker product. Define

\[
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
\]

where \(\mathbf k_{xU}\) is the row vector of kernel values between \(\mathbf x\) and the anchors.

Each location is assigned to the block of its nearest anchor, i.e., \(g(\mathbf x)=\arg\min_j\|\mathbf x-\mathbf u_j\|^2\), with ties resolved by the anchor index. The response field is represented by

\[
\boldsymbol{\theta}(\mathbf x)
=
\mathbf D_0(\mathbf x)\mathbf f+
\boldsymbol{\eta}_{g(\mathbf x)}(\mathbf x),
\tag{8}
\]

where the zero-mean Gaussian residuals are independent of \(\mathbf f\) and have covariance

\[
\begin{aligned}
&\operatorname{Cov}\left[
\boldsymbol{\eta}_{g}(\mathbf x),
\boldsymbol{\eta}_{g'}(\mathbf x')
\right]\\
&\qquad =
\mathbf1_{\{g=g'\}}c(\mathbf x,\mathbf x')\mathbf P.
\end{aligned}
\tag{9}
\]

For two locations in the same block, the covariances of the shared response and the conditional residual sum to the original covariance in (5). For locations in different blocks, their dependence is retained through the common anchor responses. Thus, the anchors allow measurements to inform predictions across blocks, while the residual in (8) preserves local variations within each block.

The response field can be evaluated at arbitrary spatial coordinates. The block assignments specify the conditional dependence of the residuals and do not impose continuity of the predictions across block boundaries.

### 2) Likelihood of contact observations

Consider the \(n_g\) observations in block \(g\). Let \(\mathbf X_g\) collect the contact locations, \(\mathbf r_g\) the observations in (4), and \(\mathbf H_g\in\mathbb R^{n_g\times2}\) the corresponding observation directions, with row \(i\) given by \(\mathbf h_i^{\mathsf T}\). Define

\[
\begin{aligned}
\mathbf W_g&=\mathbf K_{gU}\mathbf K_{UU}^{-1},\\
[\mathbf B_g]_{i,:}
&=[\mathbf W_g]_{i,:}\otimes\mathbf h_i^{\mathsf T},
\end{aligned}
\tag{10}
\]

where \(\mathbf B_g\in\mathbb R^{n_g\times2M}\) maps the anchor responses to the measured quantities.

For inference, the effective observation errors in (4) are modeled as independent zero-mean Gaussian variables with variance \(R>0\). Substituting (8) into (4) yields

\[
\begin{aligned}
\mathbf r_g\mid\mathbf f
&\sim\mathcal N(\mathbf B_g\mathbf f,\mathbf S_g),\\
\mathbf S_g
&=\left(\mathbf K_{gg}-\mathbf W_g\mathbf K_{Ug}\right)
\odot\left(\mathbf H_g\mathbf P\mathbf H_g^{\mathsf T}\right)
+R\mathbf I_{n_g},
\end{aligned}
\tag{11}
\]

where \(\odot\) denotes the Hadamard product. The first factor in the covariance describes the spatial correlation remaining after conditioning on the anchors. The second accounts for the different axial displacements at which the forces were measured. In particular, measurements at different displacements from the nominal position provide different constraints on the same local response coefficients.

The conditional independence in (9) gives the likelihood of the complete observation history \(\mathcal D\) as

\[
p(\mathcal D\mid\mathbf f)
=\prod_g p(\mathbf r_g\mid\mathbf f).
\tag{12}
\]

## C. Recursive Reconstruction From Contact Observations

### 1) Update of the shared response

The likelihood in (12) allows observations collected in different blocks and different passes to update the same set of anchor responses. With the prior in (6), the posterior information matrix and vector are

\[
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
\]

The posterior covariance and mean of the anchor responses are given by

\[
\mathbf V_f=\mathbf J^{-1},
\qquad
\mathbf m_f=\mathbf V_f\mathbf b_f.
\tag{14}
\]

Successive observations in a block are generally correlated through the local residual in (8). To account for this correlation when new measurements become available, we maintain a Cholesky factor \(\mathbf L_g\) of \(\mathbf S_g\) and the whitened observation matrix

\[
\mathbf A_g
=\mathbf L_g^{-1}
\begin{bmatrix}\mathbf B_g&\mathbf r_g\end{bmatrix}.
\tag{15}
\]

Let \([\,\mathbf E_n\ \mathbf y_n\,]\) denote the new rows of (15) obtained by extending the existing factor, as detailed in Appendix B. The update is

\[
\begin{aligned}
\mathbf J^+&=\mathbf J+\mathbf E_n^{\mathsf T}\mathbf E_n,\\
\mathbf b_f^+&=\mathbf b_f+\mathbf E_n^{\mathsf T}\mathbf y_n.
\end{aligned}
\tag{16}
\]

Only the newly completed observations are incorporated at each update. The anchor information and the local factors are retained across successive scans.

For fixed anchors, covariance parameters, block assignments, and observation rows, (16) gives the same posterior as the batch computation in (13)–(14), provided that \(\mathbf K_{UU}\succ0\), \(\mathbf P\succ0\), and \(R>0\). The block factorization in Appendix B establishes this equivalence for the specified PIC model. The dimension of the anchor information matrix remains fixed, although the local factors grow with the number of observations in their respective blocks.

### 2) Local correction of the predicted response

The anchor posterior in (14) provides the shared prediction at a query location \(\mathbf x_\ast\). To recover the local variation in the response, we condition the residual at \(\mathbf x_\ast\) on the measurements in its block \(g=g(\mathbf x_\ast)\).

Let \(\mathbf D_0=\mathbf D_0(\mathbf x_\ast)\) and \(\mathbf S_{\ast0}=c(\mathbf x_\ast,\mathbf x_\ast)\mathbf P\). The conditional cross-covariance between the block observations and the response at the query location is

\[
\mathbf C_{g\ast}
=
\operatorname{diag}
\left(\mathbf k_{g\ast}-\mathbf W_g\mathbf k_{U\ast}\right)
\mathbf H_g\mathbf P.
\tag{17}
\]

Given the anchor responses, the conditional mean is

\[
\begin{aligned}
\mathbb E[\boldsymbol{\theta}_\ast\mid\mathbf f,\mathbf r_g]
={}&\mathbf D_0\mathbf f\\
&+\mathbf C_{g\ast}^{\mathsf T}\mathbf S_g^{-1}
(\mathbf r_g-\mathbf B_g\mathbf f).
\end{aligned}
\tag{18}
\]

The second term uses the part of the measured response that remains after accounting for the shared prediction. Define

\[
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
\]

Integrating the conditional distribution in (18)–(19) over the anchor posterior gives

\[
\boxed{
\begin{aligned}
\boldsymbol{\mu}_\ast
&=\mathbf D_\ast\mathbf m_f+\mathbf c_\ast,\\
\boldsymbol{\Sigma}_\ast
&=\mathbf S_\ast+
\mathbf D_\ast\mathbf V_f\mathbf D_\ast^{\mathsf T}.
\end{aligned}}
\tag{20}
\]

When the query block has not been visited, the local correction terms vanish, and the prediction is obtained from the anchor posterior and the prior conditional covariance. Upon subsequent visits, new measurements also correct the local residual. The conditional distribution in (18) uses the same likelihood as (13) without counting the block observations twice.

### 3) Effect of additional contacts on prediction uncertainty

A standard property of Gaussian conditioning explains how a contact observation affects the uncertainty of a force prediction elsewhere on the surface.

Consider the fixed Gaussian model in (4)–(12) with \(R>0\). For given observation locations and directions, let \(\boldsymbol\Sigma_\ast^-\) and \(\boldsymbol\Sigma_\ast^+\) denote the posterior covariances at \(\mathbf x_\ast\) before and after incorporating an additional group of observations \(\mathbf r_n\). Given the preceding data, let \(\mathbf S_{n\mid o}\) be the predictive covariance of \(\mathbf r_n\) and \(\mathbf C_{\ast n\mid o}\) the cross-covariance between \(\boldsymbol\theta_\ast\) and \(\mathbf r_n\). Gaussian conditioning yields

\[
\boldsymbol\Sigma_\ast^+
=
\boldsymbol\Sigma_\ast^-
-
\mathbf C_{\ast n\mid o}
\mathbf S_{n\mid o}^{-1}
\mathbf C_{\ast n\mid o}^{\mathsf T}.
\tag{21}
\]

For a candidate axial displacement \(z\), let \(\mathbf h=[1,z]^{\mathsf T}\). Since \(\mathbf S_{n\mid o}\succ0\), the reduction in the posterior variance of the modeled force error is

\[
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
\]

The reduction is strictly positive when \(\mathbf C_{\ast n\mid o}^{\mathsf T}\mathbf h\neq\mathbf0\). Thus, an observation can reduce the uncertainty of a force prediction at an unvisited location through the shared spatial response. Within a visited block, the local residual provides an additional source of correlation.

This result concerns the unadjusted Gaussian posterior. Repeated measurements at the same location and axial displacement constrain only one linear combination of the two response coefficients. Separate identification of the local intercept and stiffness requires sufficient variation in the axial displacement at that location.

## D. Rolling-Horizon Reference Generation From Posterior Response Moments

### 1) Reference correction from the predicted force response

The response field in (20) allows the controller to evaluate the force error associated with different axial displacements from the nominal position at a given surface location. For a candidate displacement \(z\), the posterior expected squared force error under the response model is

\[
\begin{aligned}
\mathcal R(z)
&=\mathbb E[(a+kz)^2\mid\mathcal D]\\
&=\mathbb E[k^2\mid\mathcal D]z^2
+2\mathbb E[ak\mid\mathcal D]z
+\mathbb E[a^2\mid\mathcal D].
\end{aligned}
\tag{23}
\]

This criterion accounts for both the predicted force error and the uncertainty of the response coefficients.

For reference generation, we restrict the predicted mean stiffness to a prescribed positive interval. Let \(\boldsymbol\mu=[\mu_a,\mu_{\delta k}]^{\mathsf T}\) and denote the entries of \(\boldsymbol\Sigma\) in (20) by \(\sigma_{aa},\sigma_{ak},\sigma_{kk}\). The adjusted means are

\[
\begin{aligned}
\bar k&=k_0+
\operatorname{clip}(\mu_{\delta k},-\Delta k,\Delta k),\\
\bar a&=\mu_a+
\frac{\sigma_{ak}}{\max(\epsilon_v,\sigma_{kk})}
(\bar k-k_0-\mu_{\delta k}),
\end{aligned}
\tag{24}
\]

where \(0<\Delta k<k_0\) and \(\epsilon_v>0\) is a numerical safeguard. The adjustment of the intercept accounts for its correlation with the stiffness deviation. The covariance and the stored field posterior remain unchanged.

Using these adjusted moments, the controller evaluates the quadratic criterion

\[
\begin{aligned}
\widetilde{\mathcal R}(z)&=qz^2+2bz+\bar a^2+\sigma_{aa},\\
q&=\bar k^2+\sigma_{kk},\\
b&=\bar a\bar k+\sigma_{ak}.
\end{aligned}
\tag{25}
\]

The criterion coincides with (23) when the stiffness projection is inactive. Since \(q>0\), the minimizing axial displacement in the absence of execution constraints is

\[
z^{\mathrm{stat}}=-\frac{b}{q}.
\tag{26}
\]

In the absence of uncertainty and with the projection inactive, (26) reduces to the ideal displacement in (3).

### 2) Reference corrections over the available nominal path

The displacement in (26) cannot generally be attained immediately because some commands have already been committed and the tool motion follows the reference with a delay. We therefore generate the remaining reference corrections over a rolling horizon.

Let \(t\) be the current sampling instant, \(N\) the number of samples in the current pass, \(L_p\) the length of the committed command prefix, and \(N_h\) the maximum prediction horizon. Using zero-based time indices, define

\[
a_t=t+L_p,\qquad
n_t=\min(N-a_t,N_h).
\tag{27}
\]

The commands at indices \(t,\ldots,a_t-1\) are retained. For the subsequent nominal locations \(\mathbf x^p_{a_t},\ldots,\mathbf x^p_{a_t+n_t-1}\), (20) and (24)–(25) provide the risk coefficients \(q_j,b_j\), where \(j=1,\ldots,n_t\) indexes the prediction window. The horizon is shortened at the end of each pass.

To connect the new reference corrections to the last committed command \(c_0=u_{a_t-1}\), we parameterize the correction trajectory by \(K_t=\lceil n_t/B\rceil\) additional knots spaced \(B\) sampling intervals apart. Let \(\mathbf c=[c_1,\ldots,c_{K_t}]^{\mathsf T}\) and define the interpolation matrix by

\[
\begin{aligned}
\Psi_{j\ell}
&=\max\{1-|j/B-\ell|,0\},\\
\boldsymbol\Psi&=[\,\mathbf p\ \mathbf P_u\,],\\
\mathbf u&=\mathbf p c_0+\mathbf P_u\mathbf c,
\end{aligned}
\tag{28}
\]

where \(j=1,\ldots,n_t\) and \(\ell=0,\ldots,K_t\). The \(j\)th entry of \(\mathbf u\) is the candidate axial reference correction at sampling instant \(a_t+j-1\).

### 3) Approximation of the response to candidate reference corrections

The contact model in (2) depends on the actual axial displacement \(z\). To evaluate the force risk of candidate corrections, we propagate the latest available displacement through the known queue of reference corrections. Let \(\zeta_0=z_{t-1}\) for \(t>0\), with \(\zeta_0=0\) at the start of a pass. For the ordered commands in

\[
\mathcal Q_t=
\left(u_{\max(t-2,0)},\ldots,u_{a_t-1}\right),
\]

the propagation is

\[
\zeta_{\ell+1}
=d\zeta_\ell+(1-d)\mathcal Q_t[\ell],
\qquad
d=\exp(-T_s/\tau),
\tag{29}
\]

where \(T_s\) is the nominal sampling period and \(\tau\) is the assumed time constant. Denote the displacement obtained after processing the queue by \(\zeta_t^q\).

For the remaining commands, the current implementation approximates the attainable axial displacement by

\[
\widehat z_{j+\delta\mid t}
=(1-\alpha)\zeta_t^q+\alpha[\mathbf u]_j,
\qquad j=1,\ldots,n_t-\delta.
\tag{30}
\]

We use a fixed response fraction \(\alpha=0.5\) and a two-sample alignment delay \(\delta=2\). The propagated displacement \(\zeta_t^q\) is held fixed when evaluating the candidate corrections within the window. This approximation describes the response to the correction \(u\) relative to the nominal trajectory. It has not been independently calibrated for the force control axis and does not account for tracking errors induced by changes in \(s_0(\mathbf x^p)\).

Substitution of (28) into (30) gives

\[
\begin{aligned}
\widehat{\mathbf z}&=\mathbf A\mathbf c+\mathbf v,\\
\mathbf A&=\alpha\mathbf P_u^{(r)},\\
\mathbf v&=(1-\alpha)\zeta_t^q\mathbf1+
\alpha\mathbf p^{(r)}c_0,
\end{aligned}
\tag{31}
\]

where the superscript \((r)\) denotes the first \(n_t-\delta\) rows. The corresponding risk coefficients are taken from locations \(\delta+1,\ldots,n_t\) in the prediction window. This alignment excludes the first \(\delta\) force predictions that the newly selected commands cannot affect and the last \(\delta\) command effects that fall outside the window.

### 4) Reference optimization and execution

Let \(\mathbf Q=\operatorname{diag}(q_{\delta+1},\ldots,q_{n_t})\) and \(\mathbf b=[b_{\delta+1},\ldots,b_{n_t}]^{\mathsf T}\). Define the first-difference matrix \([\,\mathbf d_0\ \mathbf D\,]\) such that

\[
\mathbf D\mathbf c+\mathbf d_0c_0
=
[c_1-c_0,\ldots,c_{K_t}-c_{K_t-1}]^{\mathsf T}.
\]

To account for the predicted force error and penalize abrupt changes in the reference knots, we solve

\[
\begin{aligned}
\min_{\mathbf c}\quad
\mathcal J_t(\mathbf c)
={}&(\mathbf A\mathbf c+\mathbf v)^{\mathsf T}
\mathbf Q(\mathbf A\mathbf c+\mathbf v)\\
&+2\mathbf b^{\mathsf T}(\mathbf A\mathbf c+\mathbf v)\\
&+\lambda\|\mathbf D\mathbf c+\mathbf d_0c_0\|^2,
\end{aligned}
\tag{32}
\]

where \(\lambda>0\). The first two terms follow from the adjusted risk in (25), with terms independent of the decision variables omitted. The minimizer satisfies

\[
\begin{aligned}
\mathbf M_t
&=\mathbf A^{\mathsf T}\mathbf Q\mathbf A+
\lambda\mathbf D^{\mathsf T}\mathbf D,\\
\mathbf M_t\mathbf c^\ast
&=-\mathbf A^{\mathsf T}(\mathbf b+\mathbf Q\mathbf v)
-\lambda\mathbf D^{\mathsf T}\mathbf d_0c_0 .
\end{aligned}
\tag{33}
\]

For fixed \(c_0\), the matrix \(\mathbf D\) has full column rank. Since \(\mathbf Q\succeq0\), any nonzero vector \(\mathbf y\in\mathbb R^{K_t}\) satisfies

\[
\mathbf y^{\mathsf T}\mathbf M_t\mathbf y
=
\|\mathbf Q^{1/2}\mathbf A\mathbf y\|^2+
\lambda\|\mathbf D\mathbf y\|^2>0.
\tag{34}
\]

Thus, (32) has a unique minimizer for the given response predictions and execution approximation. The resulting reference correction sequence is

\[
\boxed{\mathbf u^\ast=\mathbf p c_0+\mathbf P_u\mathbf c^\ast.}
\tag{35}
\]

The controller replaces only the corrections in the uncommitted window with (35). Limits on the correction magnitude and rate are applied separately during execution. At each nominal location \(\mathbf x^p\), the corresponding axial position reference is obtained by adding the correction to \(s_0(\mathbf x^p)\). After the next group of \(B\) samples has been collected, the measured planar positions, axial displacements, and forces are incorporated through (4) and (16). The updated field is then queried along the remaining nominal path, and (32) is solved again. At the beginning of a new pass, the controller retains the learned field and initializes the correction sequence for that pass.

The covariance reduction in (22) applies to the Gaussian response model before the adjustment in (24), and the uniqueness result in (34) applies to the reference optimization at a given update. Neither property guarantees that the actual force error decreases monotonically over successive passes.

---

# Appendix A. Spatial Coordinates, Covariance Function, and Prior Parameters

## A. Observation Aggregation and Coordinate Transformation

Let \(\mathcal I_i\) contain the \(B\) consecutive host samples associated with observation \(i\). Denote the measured planar position in the workpiece frame by \(\mathbf p_\ell^{m}\) and the measured axial position by \(s_\ell^{m}\), both expressed in millimeters. The axial displacement at each sample is evaluated relative to the nominal position at the measured planar location. The observation supplied to (4) is

\[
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
\]

The simulation supplies \(z_\ell\) directly as the output of the correction servo proxy. The spatial transformation used for both the measured positions and the nominal path is

\[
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
\]

The aggregation in (A1) approximates the response over a short interval by a measurement at its representative position.

The 40 anchors used in (6) are

\[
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
\]

The anchors are fixed independently of the traversal order. Their indices increase first along the first coordinate and then along the second coordinate.

## B. Spatial Covariance Function

The prescribed covariance function combines four spatial kernels and eight directional spectral kernels. Let \(\Delta\mathbf x=\mathbf x-\mathbf x'\) and \(\mathbf L=[108,72]^{\mathsf T}\). The first three kernels are

\[
\kappa_j^{G}(\Delta\mathbf x)
=
\exp\left(-\frac{\|\Delta\mathbf x\|^2}{2\ell_j^2}\right),
\quad j=1,2,3.
\tag{A4}
\]

The fourth kernel is

\[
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
\]

The directional kernels are constructed from the frequency set

\[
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
\]

where \(m,n\) are integers. For direction \(\varphi_j=j\pi/8\), \(j=0,\ldots,7\), define

\[
\widetilde{\boldsymbol\omega}_j=
\begin{bmatrix}
\cos\varphi_j&\sin\varphi_j\\
-\sin\varphi_j&\cos\varphi_j
\end{bmatrix}\boldsymbol\omega .
\]

The spectral weights and corresponding kernels are

\[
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
\]

The normalized spatial covariance function in (5) is

\[
\kappa(\mathbf x,\mathbf x')=
\frac{
\displaystyle\sum_{j=1}^4\kappa_j^G(\Delta\mathbf x)
+\displaystyle\sum_{j=0}^7\kappa_j^S(\Delta\mathbf x)
+\rho\mathbf1_{\{\mathbf x=\mathbf x'\}}
}{12+\rho}.
\tag{A8}
\]

The last term represents a location-specific covariance component shared by repeated observations at exactly the same coordinates. Independent observation noise is included separately in (11). The normalization gives \(\kappa(\mathbf x,\mathbf x)=1\).

## C. Prior Covariance of the Response Coefficients

The covariance \(\mathbf P\) is estimated offline using simulated contact measurements at two axial displacements, \(0\) and \(\Delta z\), relative to the nominal position at each sampled location. Let \(Y_0\) and \(Y_\Delta\) denote the corresponding noisy force errors and define

\[
A_o=Y_0,\qquad
B_o=\frac{Y_\Delta-Y_0}{\Delta z}-k_0.
\]

With independent measurement noise of variance \(\sigma_{\rm off}^2\) at the two positions, the noise-corrected second moments are

\[
\begin{aligned}
P_{aa}&=\overline{A_o^2}-\sigma_{\rm off}^2,\\
P_{ak}&=\overline{A_o B_o}
+\frac{\sigma_{\rm off}^2}{\Delta z},\\
P_{kk}&=\overline{B_o^2}
-\frac{2\sigma_{\rm off}^2}{\Delta z^2},
\end{aligned}
\tag{A9}
\]

where the overbar denotes averaging over the offline measurements. The resulting covariance used with the zero-mean prior in (5) is

\[
\mathbf P=
\begin{bmatrix}
0.9479228791&0.3034855287\\
0.3034855287&0.1719820094
\end{bmatrix}.
\tag{A10}
\]

The entries have units of \(\mathrm N^2\), \(\mathrm N^2/\mathrm{mm}\), and \(\mathrm N^2/\mathrm{mm}^2\) for \(P_{aa}\), \(P_{ak}\), and \(P_{kk}\), respectively. The offline measurements specify a prior for online inference and do not provide a calibration of the surface being scanned.

## D. Parameters of the Current Implementation

| Quantity | Symbol | Value |
|---|---|---:|
| Desired contact force | \(F^\ast\) | \(5\ \mathrm N\) |
| Nominal stiffness | \(k_0\) | \(2\ \mathrm{N/mm}\) |
| Stiffness deviation bound | \(\Delta k\) | \(0.8\ \mathrm{N/mm}\) |
| Number of anchors | \(M\) | 40 |
| Spatial kernel scales | \((\ell_1,\ell_2,\ell_3,\ell_4)\) | \((6,12,17,12)\) |
| Directional kernel scales | \((\ell_\parallel,\ell_\perp)\) | \((24,6.6)\) |
| Location-specific covariance weight | \(\rho\) | 0.457 |
| Offline probe separation | \(\Delta z\) | \(0.8\ \mathrm{mm}\) |
| Offline measurement noise standard deviation | \(\sigma_{\rm off}\) | \(0.055\ \mathrm N\) |
| Assumed observation noise variance | \(R\) | \(0.055^2\ \mathrm N^2\) |
| Variance safeguard | \(\epsilon_v\) | \(10^{-12}\ (\mathrm{N/mm})^2\) |
| Nominal sampling period | \(T_s\) | \(20\ \mathrm{ms}\) |
| Samples per update and knot interval | \(B\) | 8 |
| Committed prefix length | \(L_p\) | 2 samples |
| Maximum prediction horizon | \(N_h\) | 48 samples |
| Queue propagation time constant | \(\tau\) | \(0.4035\ \mathrm s\) |
| Response fraction | \(\alpha\) | 0.5 |
| Prediction alignment delay | \(\delta\) | 2 samples |
| Knot increment weight | \(\lambda\) | \(4\ \mathrm N^2/\mathrm{mm}^2\) |

The spatial kernel scales are expressed in the transformed coordinates in (A2). The assumed observation variance is a parameter of the learning model. The propagation time constant is borrowed from an existing servo identification on the transverse axis. Its applicability to axial reference corrections and to the complete axial motion along the nominal trajectory remains to be established.

---

# Appendix B. Incremental Update of the Conditional Likelihood

Consider a block with existing conditional covariance \(\mathbf S_o=\mathbf L_o\mathbf L_o^{\mathsf T}\). Let \(\mathbf S_n\) be the conditional covariance of the new observations and \(\mathbf C_{on}\) the cross-covariance between the existing and new observations, computed from (11). The augmented covariance is

\[
\mathbf S_+=
\begin{bmatrix}
\mathbf S_o&\mathbf C_{on}\\
\mathbf C_{on}^{\mathsf T}&\mathbf S_n
\end{bmatrix}.
\tag{B1}
\]

Define

\[
\begin{aligned}
\mathbf T&=\mathbf L_o^{-1}\mathbf C_{on},\\
\mathbf L_n&=\operatorname{chol}
(\mathbf S_n-\mathbf T^{\mathsf T}\mathbf T).
\end{aligned}
\tag{B2}
\]

Let \(\mathbf E_o=\mathbf L_o^{-1}\mathbf B_o\) and \(\mathbf y_o=\mathbf L_o^{-1}\mathbf r_o\). The augmented Cholesky factor and the appended whitened rows are

\[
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
\]

For an empty block, the terms involving the existing observations are omitted. By block forward substitution,

\[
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
\]

Writing \(\mathbf B_+=[\,\mathbf B_o^{\mathsf T}\ \mathbf B_n^{\mathsf T}\,]^{\mathsf T}\) and \(\mathbf r_+=[\,\mathbf r_o^{\mathsf T}\ \mathbf r_n^{\mathsf T}\,]^{\mathsf T}\), we obtain

\[
\begin{aligned}
\mathbf B_+^{\mathsf T}\mathbf S_+^{-1}\mathbf B_+
&=\mathbf E_o^{\mathsf T}\mathbf E_o+
\mathbf E_n^{\mathsf T}\mathbf E_n,\\
\mathbf B_+^{\mathsf T}\mathbf S_+^{-1}\mathbf r_+
&=\mathbf E_o^{\mathsf T}\mathbf y_o+
\mathbf E_n^{\mathsf T}\mathbf y_n .
\end{aligned}
\tag{B5}
\]

The first term in each expression has already been incorporated into the information system. Adding the second terms gives precisely the recursive update in (16).

---

