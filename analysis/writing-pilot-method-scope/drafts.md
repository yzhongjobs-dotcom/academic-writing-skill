# Actual writing outputs

The draft sections below preserve the returned prose and equations. Consultation notes are summarized in the [pilot record](README.md); the mapping was opened after the writing calls. No blind reading was run.

## Linen — baseline

### Mesh iterative learning control baseline

The mesh iterative learning control (MILC) baseline uses the nominal paths in Section III-A to determine cell visits in the simulated scans. Each cell \(c\) is initialized with correction \(u_c=0\), stiffness estimate \(\hat{k}=2\,\mathrm{N/mm}\), and \(J=0.4^2\,(\mathrm{N/mm})^2\).

At the end of a visit with \(n\) samples, MILC computes the mean measured axial displacement and mean force error with equal sample weights,
\[
\bar z=\frac{1}{n}\sum_{\ell=1}^{n}z_\ell,\qquad
\bar e=\frac{1}{n}\sum_{\ell=1}^{n}(F_\ell^{\mathrm m}-F^*),
\]
where \(F_\ell^{\mathrm m}\) is the recorded force and \(F^*\) is the target force. A minus subscript denotes the preceding visit to the same cell. If that visit exists and \(\lvert\Delta\bar z\rvert>10^{-10}\,\mathrm{mm}\), where \(\Delta\bar z=\bar z-\bar z_-\), MILC updates the stiffness estimate using the force-error difference quotient,
\[
\begin{aligned}
V &= \frac{\beta^2\sigma_F^2}{(\Delta\bar z)^2}
       \left(\frac{1}{n_-}+\frac{1}{n}\right),\\
G &= \frac{J\beta}{\beta^2J+V},\\
\hat k^+ &= \operatorname{clip}\!\left(
  \hat k+G\beta\left(\frac{\bar e-\bar e_-}{\Delta\bar z}-\hat k\right),
  1.2,\,2.8\right),\\
J^+ &= (1-\beta G)^2J+G^2V.
\end{aligned}
\tag{C1}
\]
Here \(V\) is the scaled difference-quotient noise variance, \(G\) is the gain, \(\beta=10\), and \(\sigma_F=0.07\,\mathrm N\). The clipping bounds are in \(\mathrm{N/mm}\). When the update condition is unmet, \(\hat k^+=\hat k\) and \(J^+=J\).

At the end of every visit, including the first, MILC stores \((\bar z,\bar e,n)\) and updates the correction using the resulting stiffness estimate,
\[
u_c^+ = u_c-\frac{\bar e}{\hat k^+}.
\]
The stored \(u_c^+\) determines the requested correction on the next visit to the cell. The common magnitude and rate limits apply during execution.

## Reed — trial

### Mesh iterative learning control baseline

The mesh iterative learning control (MILC) baseline updates a stored axial correction for each cell in the simulated scans. The nominal paths determine the cell visits (Section III-A). For a visit with \(n\) samples, let \(z_\ell\) denote the measured axial displacement, \(F_\ell^m\) the recorded force, and \(F^\star\) the target force. At the end of the visit, MILC computes the equally weighted means
\[
\bar z=\frac{1}{n}\sum_{\ell=1}^{n}z_\ell,
\qquad
\bar e=\frac{1}{n}\sum_{\ell=1}^{n}(F_\ell^m-F^\star).
\]

A minus subscript denotes the preceding visit to the same cell. If that visit exists and \(\lvert\Delta\bar z\rvert>10^{-10}\,\mathrm{mm}\), where \(\Delta\bar z=\bar z-\bar z_-\), MILC updates the stiffness estimate \(\hat k\) and its associated variance \(J\) as
\[
\begin{aligned}
V &= \frac{\beta^2\sigma_F^2}{(\Delta\bar z)^2}
     \left(\frac{1}{n_-}+\frac{1}{n}\right),\\
G &= \frac{J\beta}{\beta^2J+V},\\
\hat k^+ &= \operatorname{clip}\!\left(
    \hat k+G\beta\left(\frac{\bar e-\bar e_-}{\Delta\bar z}-\hat k\right),
    1.2,\,2.8\right),\\
J^+ &= (1-\beta G)^2J+G^2V .
\end{aligned}
\tag{C1}
\]
Here \(V\) is the scaled noise variance of the difference quotient, and \(G\) is the update gain. The parameters are \(\beta=10\) and \(\sigma_F=0.07\,\mathrm{N}\). Stiffness values and clipping bounds are expressed in \(\mathrm{N/mm}\). Each cell starts with \(u_c=0\), \(\hat k=2\,\mathrm{N/mm}\), and \(J=0.4^2\,(\mathrm{N/mm})^2\). If the condition for (C1) fails, MILC sets \(\hat k^+=\hat k\) and \(J^+=J\).

At the end of every visit, including the first, MILC stores \((\bar z,\bar e,n)\) and updates the cell’s correction using the resulting stiffness estimate,
\[
u_c^+=u_c-\frac{\bar e}{\hat k^+}.
\]
The stored \(u_c^+\) determines the requested correction on the next visit to that cell. The common magnitude and rate limits apply during execution.

## Glass — trial

### Mesh Iterative Learning Control Baseline

The simulated scans used mesh iterative learning control (MILC) as a baseline. The nominal paths determine the cell visits as described in Section III-A. Each cell \(c\) is initialized with \(u_c=0\), a stiffness estimate \(\hat{k}=2\,\mathrm{N/mm}\), and \(J=0.4^2\,(\mathrm{N/mm})^2\). At the end of a visit with \(n\) samples, MILC computes the mean axial displacement and mean force error with equal sample weights:

\[
\bar z=\frac{1}{n}\sum_{l=1}^{n}z_l,
\qquad
\bar e=\frac{1}{n}\sum_{l=1}^{n}\left(F_l^{m}-F^\ast\right),
\]
where \(z_l\) and \(F_l^{m}\) are the measured axial displacement and recorded force at sample \(l\), and \(F^\ast\) is the target force.

If the same cell has a previous visit and \(\lvert\Delta\bar z\rvert>10^{-10}\,\mathrm{mm}\), MILC uses the change in mean force error divided by the change in mean displacement to update \(\hat{k}\):

\[
\begin{aligned}
V &= \frac{\beta^2\sigma_F^2}{(\Delta\bar z)^2}
       \left(\frac{1}{n_-}+\frac{1}{n}\right),\\
G &= \frac{J\beta}{\beta^2J+V},\\
\hat{k}^{+} &= \operatorname{clip}\!\left(
  \hat{k}+G\beta\left(\frac{\bar e-\bar e_-}{\Delta\bar z}-\hat{k}\right),
  1.2,\,2.8\right),\\
J^{+} &= (1-\beta G)^2J+G^2V .
\end{aligned}
\tag{C1}
\]
The subscript \( - \) denotes the last visit to the same cell, and \(\Delta\bar z=\bar z-\bar z_-\). Here \(V\) is the scaled difference-quotient noise variance, \(G\) is the gain, \(\beta=10\), and \(\sigma_F=0.07\,\mathrm{N}\). The clipping bounds are in \(\mathrm{N/mm}\). If either prerequisite fails, MILC retains the current values of \(\hat{k}\) and \(J\).

At the end of every visit, including the first, MILC uses the resulting stiffness estimate to update the reference correction,
\[
u_c^{+}=u_c-\frac{\bar e}{\hat{k}^{+}},
\]
and stores \((\bar z,\bar e,n)\) for the next visit to the cell. The stored \(u_c\) determines the correction requested on that visit. The common magnitude and rate limits apply during execution.
