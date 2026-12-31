# III. Simulation Studies

We evaluated force tracking on a single simulated surface as the scanning path changed from pass to pass. We first compared the proposed controller with mesh iterative learning control (MILC) [Xia23]. We then examined whether incorporating contact measurements during a cell visit improved tracking and whether the resulting reference corrections were available by their release deadlines.

## A. Simulation Setup and Evaluation

### 1) Surface geometry and contact model

Both controllers used the same nominal axial position $s_0(\mathbf x)$, obtained by bilinear interpolation of coarse CAD heights with a prescribed precompression of 3.45 mm. The CAD knots were spaced 80 mm apart, except for a final 30 mm interval along the $y$-axis. Neither controller had access to the local stiffness or the surface profile between knots.

Figure 1 shows the $480\times350$ mm asymmetric saddle surface used in the simulation. Two materials were joined at $x=0$. The $384\times240$ mm scanning region comprised $8\times5$ square cells. The nominal path on each pass traversed all 40 cells once in a different order, with consecutive cells sharing an edge. A common offset of $+12$ or $-12$ mm along each planar axis was sampled for each pass. The offset could recur across passes. A revisit refers to a subsequent traversal of a grid cell. The probe footprint need not coincide with that of an earlier pass. The nominal scanning speed was 6 mm/s, and the desired axial force was 5 N.

[Fig. 1](https://github.com/yzhongjobs-dotcom/silc-gp/blob/d4460b19c4bf333003236094d922a0f3911eca40/manuscript/figures/fig1.png)

**Fig. 1.** Simulated surface and nominal scanning paths for passes 1 and 10 of condition A. The color scale shows the surface height used in the contact simulation. The dotted rectangle bounds the scanning region, the dashed line denotes the material interface, and white crosses mark the common coarse CAD height samples. Circles and squares indicate the starting and ending positions, respectively.

The simulated plant integrated unilateral contact pressure over a $50\times25$ mm probe footprint. The probe had principal radii of curvature of 100 mm along both axes. Let $H(x,y)$ and $H_0(x,y)$ denote the actual surface height and its coarse CAD approximation, respectively, in the height convention of the simulation. Let $(x,y)$ be the actual probe center coordinates in the workpiece frame, in millimeters. At a point $(\xi,\eta)$ relative to the probe center $(x,y)$, the local compression was

$$
\begin{aligned}
d(\xi,\eta)
=\bigg[&
H(x+\xi,y+\eta)-H_0(x,y)\\
&+d_0+z-\frac{\xi^2}{2R_x}
-\frac{\eta^2}{2R_y}
\bigg]_+ ,
\end{aligned}
\tag{36}
$$

where $[v]_+=\max(v,0)$, $d_0=3.45$ mm, $R_x=R_y=100$ mm, and $z$ is the actual axial displacement from the nominal position. The pressure at each point was proportional to its local compression. The foundation coefficients were selected to give flat-surface tangent stiffnesses of 1.5 and 2.5 N/mm at 5 N on the two sides of the interface. These were prescribed simulation parameters. We split the integration domain at the material interface and applied Gauss–Legendre quadrature of orders 21 and 15 along the two axes.

### 2) Measurement and execution models

The nominal sampling period was 20 ms. Each pass comprised 15,608 samples, grouped into 1,951 consecutive sets of eight for field updates. The simulated measurements included additive Gaussian force noise with a standard deviation of 0.07 N. The actual planar positions incorporated simulated tracking deviations along the $y$-axis and independent positional perturbations with standard deviations of 0.10 and 0.20 mm along the $x$- and $y$-axes, respectively.

We used an existing $y$-axis servo model to approximate the response of the axial displacement $z$ to the reference correction $u$. The proxy had a time constant of 0.4035 s, a delay of 30 ms, a reversal dwell time of 160 ms, and a reversal restart threshold of 1 mm. All methods shared the same correction limits of $\pm3$ mm and 2.5 mm/s. The allowable correction increment was calculated from the simulated sampling interval.

The servo proxy acted only on the correction $u$. The nominal geometry entered the contact calculation through $H_0(x,y)$ in (36). Consequently, the simulation omitted the axial tracking errors associated with following the spatially varying nominal position itself. The response to the complete reference $s_0(\mathbf x^p)+u$ and the applicability of the borrowed servo parameters to the physical $z$-axis remain to be established.

### 3) Controllers and evaluation protocol

MILC [Xia23] maintains an individual reference correction and stiffness estimate for each cell. At the end of a visit, MILC first updates the stiffness estimate if the change in mean axial displacement since the previous visit permits a difference quotient. It then subtracts the mean measured force error divided by the current stiffness estimate from the stored correction. We retained the MILC parameters of the existing implementation without retuning them for these scans. The initial correction was zero, the initial stiffness estimate was 2 N/mm, and its initial variance was $0.4^2$ (N/mm)$^2$. The assumed force noise standard deviation was 0.07 N, the reference gain was one, $\beta=10$, and the stiffness estimate was restricted to $[1.2,2.8]$ N/mm.

The proposed controller used 40 anchors. We estimated the prior covariance in (A10) from 12 batches of synthetic contact response fields generated separately from the test surface. At each sampled location, the noisy force errors at axial displacements of 0 and 0.8 mm provided the paired measurements for the noise-corrected moments in (A9). We fixed the covariance before the test scans. No test measurements entered the estimate. MILC used its own initial stiffness and variance and received no information from these offline measurements. The assumed observation noise variance in the field model was $0.055^2$ N$^2$.

At each update, the proposed controller retained the two committed commands and optimized the subsequent corrections over at most 48 samples, with knots spaced eight samples apart. We used the half-response approximation and a penalty coefficient of 4 N$^2$/mm$^2$ on successive knot increments. For comparison, an earlier implementation (Entry) generated a single correction upon entering each cell and incorporated the observations at the end of the visit.

All controllers retained their learning states across passes. At the beginning of each pass, the axial servo proxy was reinitialized at zero displacement from the nominal position, and the command buffer was reset. Motion between successive scanning paths was excluded from the evaluation. The tracking results in Sections III-B and III-C assume that all corrections were available on time.

We generated two conditions, A and B, using independent pairs of path and noise/servo seeds (42111/44111 and 42113/44113, respectively). All methods were evaluated for two passes under both conditions. Condition A was selected in advance for a ten-pass evaluation of the proposed method and Entry. We subsequently extended the MILC evaluation to ten passes using the same exogenous inputs as the proposed controller. The recorded hashes of the nominal paths, actual planar positions, sampling intervals, measurement ages, and force noise matched across MILC and the proposed controller for every pass. Each controller received the common nominal trajectory and its own measurement history. Future actual positions, forces, and disturbances were unavailable to any controller.

We calculated the force root-mean-square error (RMSE) from the simulated contact force $F_\ell$ before measurement noise was added,

$$
E_{\mathcal I}
=
\sqrt{\frac{1}{|\mathcal I|}
\sum_{\ell\in\mathcal I}(F_\ell-F^\ast)^2},
\tag{37}
$$

where $\mathcal I$ denotes the samples under consideration. Let $p_{x,\ell}^{m}$ denote the physical $x$-coordinate of the probe center at sample $\ell$, expressed in millimeters in the workpiece frame. We evaluated the force RMSE separately for $|p_{x,\ell}^{m}|\leq25$ mm and $|p_{x,\ell}^{m}|>25$ mm. The threshold corresponds to half the probe length along the $x$-axis. We also recorded the force extrema and correction-limit activations. For the simulated contact model, we counted weak-contact samples ($F_\ell\leq0.2$ N) and loss-of-contact samples ($F_\ell\leq0$ N).

## B. Force Tracking Across Changing Scanning Paths

Figure 2 compares the contact force, reference correction $u$, and resulting displacement $z$ on passes 1 and 10 under condition A. On the first pass, each cell was visited only once. MILC therefore applied its initial zero correction throughout the pass, even though it updated each cell's stored correction on departure. The proposed controller generated its first correction from the prior. Before the first field update, the linear term $2bz$ in (25) had $b=P_{ak}\ne 0$ by (A10). With samples numbered from zero, the magnitude of $u$ first exceeded $10^{-7}$ mm at sample 2, before all eight samples for the first observation (samples 0–7) had been collected. The magnitude of $z$ first exceeded the same threshold at sample 28. After each group of eight samples, the controller updated the field and replanned any remaining uncommitted corrections. The first-pass force RMSE was 0.5472 N with the proposed controller and 2.3077 N with MILC.

MILC first applied the learned cell corrections on pass 2. Its RMSE fell to 0.8825 N, compared with 0.4150 N for the proposed controller. By pass 10, both controllers had collected measurements from every cell on nine previous passes. The proposed controller still had a lower RMSE (0.4523 versus 0.8085 N, a reduction of 44.05%).

[Fig. 2](https://github.com/yzhongjobs-dotcom/silc-gp/blob/d4460b19c4bf333003236094d922a0f3911eca40/manuscript/figures/fig2.png)

**Fig. 2.** Contact force and axial displacement relative to the common nominal trajectory for passes 1 and 10 under condition A. The dotted horizontal line indicates the desired force. In the lower panels, solid curves denote the simulated axial displacement $z$, and dashed curves denote the executed reference correction $u$ after limiting. Each panel contains all 15,608 samples of the corresponding pass.

**TABLE I**  
**TEN-PASS FORCE TRACKING UNDER CONDITION A**

| Metric | MILC [Xia23] | Proposed |
|---|---:|---:|
| Pooled RMSE, passes 1–10 (N) | 1.2647 | 0.4321 |
| Pooled RMSE, passes 2–10 (N)<sup>a</sup> | 1.0888 | 0.4173 |
| First-pass RMSE (N) | 2.3077 | 0.5472 |
| Tenth-pass RMSE (N) | 0.8085 | 0.4523 |
| Maximum force (N) | 10.5425 | 7.2029 |
| Minimum force (N) | 1.5108 | 3.0405 |
| Maximum absolute force error (N) | 5.5425 | 2.2029 |
| Weak-contact samples | 0 | 0 |
| Loss-of-contact samples | 0 | 0 |
| Correction magnitude limit activations | 800 | 0 |
| Correction rate limit activations | 5,699 | 882 |

<sup>a</sup> Post hoc analysis excluding the initial pass. Pooled RMSE was calculated over all samples in the indicated passes. Limit activations count samples at which the requested correction exceeded the corresponding bound before clipping. We measured the requested increment relative to the previous executed correction. A sample could contribute to both counts.

Across all 156,080 samples, the proposed controller reduced the pooled force RMSE from 1.2647 to 0.4321 N (65.84%, Table I). To assess how much of the difference persisted after MILC began applying learned corrections, we excluded the first pass in a post hoc analysis. The pooled RMSE for passes 2–10 was 0.4173 N with the proposed controller and 1.0888 N with MILC, a reduction of 61.67%. Both controllers maintained contact throughout the ten passes. The peak force was lower and the correction limits were activated less frequently with the proposed controller.

[Fig. 3](https://github.com/yzhongjobs-dotcom/silc-gp/blob/d4460b19c4bf333003236094d922a0f3911eca40/manuscript/figures/fig3.png)

**Fig. 3.** Force RMSE for each pass under condition A over the entire path, near the material interface, and away from the interface. The regional metrics use the actual planar position of the probe center.

The proposed controller had a lower RMSE on all ten passes both near and away from the interface (Fig. 3). The error did not decrease monotonically. From pass 9 to pass 10, the proposed controller's RMSE increased from 0.2998 to 0.5778 N near the interface but changed only from 0.4311 to 0.4302 N elsewhere. Equation (22) concerns the posterior variance of the modeled force error at a fixed position and displacement. It does not imply a decrease in the tracking error along successive paths.

The proposed controller also had a lower RMSE than MILC on both passes under condition B (Table II). Both conditions used the same surface, and successive passes shared the accumulated learning history. The two passes under condition A were part of the ten-pass sequence. These comparisons describe the tested paths and disturbances on one surface.

## C. Controller Variants and Sensitivity to Execution Parameters

### 1) Controller variants

The two controllers differed in their prior information, response models and reference updates. The comparison in Section III-B therefore measures their overall performance and does not isolate the effect of the prior. To examine the effect of observation timing, we kept the eight-sample replanning interval and deferred field updates until the end of each cell visit. The controller still propagated the latest available displacement in (29) when replanning during a visit. Only observations from completed visits entered the field.

Incorporating observations during each visit reduced the first-pass RMSE from 1.1096 to 0.5472 N under condition A and from 1.0227 to 0.5815 N under condition B (Table II). On pass 2, the RMSE was again lower with within-visit updates under condition A (0.4150 versus 0.8236 N). The decrease was larger away from the interface (0.8841 to 0.4380 N) than near it (0.2536 to 0.2363 N). Under condition B, the ordering reversed on pass 2. Within-visit updates yielded a higher RMSE in both regions and an overall RMSE of 0.4421 N, compared with 0.3892 N for delayed updates.

**TABLE II**  
**FORCE RMSE UNDER TWO PATH AND DISTURBANCE CONDITIONS (N)**

| Method | A, pass 1 | A, pass 2 | B, pass 1 | B, pass 2 |
|---|---:|---:|---:|---:|
| MILC [Xia23] | 2.3077 | 0.8825 | 2.3461 | 0.9105 |
| Entry | 1.2651 | 0.9309 | 0.9549 | 0.8913 |
| Delayed field update | 1.1096 | 0.8236 | 1.0227 | 0.3892 |
| Window-averaged risk coefficients | 0.5324 | 0.4091 | 0.5586 | 0.4327 |
| Recursive first-order prediction | 0.5704 | 0.5757 | 0.5988 | 0.3794 |
| Proposed | 0.5472 | 0.4150 | 0.5815 | 0.4421 |

The three variants between Entry and the proposed controller retain the rolling optimization and change the indicated operation.

To examine the effect of spatial variation within the prediction window, we replaced the position-dependent values of $q$ and $b$ in (25) with their respective window averages. The resulting controller retained the same piecewise-linear correction parameterization and replanning schedule. Its RMSE was slightly lower in all four comparisons. These results provide no separate evidence that retaining the spatial variation of the risk coefficients within each window improves tracking.

We also replaced the half-response approximation with a recursive first-order prediction of the axial displacement. The latter yielded higher RMSE in three of the four comparisons and the lowest RMSE on the second pass under condition B. The relative performance of the two approximations therefore depended on the pass and the test condition.

Entry yielded a pooled ten-pass RMSE of 0.9269 N under condition A. Since Entry differs from the proposed method in both the timing of field updates and reference generation, this comparison characterizes the overall change in implementation. The present variants do not isolate the contributions of the shared spatial model and the local conditional residuals to response reconstruction or the effect of including posterior covariances in (25).

### 2) Sensitivity to the correction limit and servo response

We used the seeds of condition A for both sensitivity tests. Tightening the correction magnitude limit from $\pm3$ to $\pm2$ mm increased the proposed method's first- and second-pass RMSE to 0.6770 and 0.5551 N, respectively. The correction magnitude and rate limits were activated at 3,923 and 4,337 samples over the two passes. MILC requested no corrections beyond the tighter magnitude limit in either pass, and its RMSE remained unchanged. With this tighter limit, averaging the risk coefficients reduced the RMSE on pass 1 (0.6490 versus 0.6770 N) but increased it on pass 2 (0.5621 versus 0.5551 N).

In a separate test, we increased the time constant by 20% to 0.4842 s in both the servo model and the proposed controller’s state propagation. We compared only Entry and the proposed controller in this test. They shared the same exogenous inputs, which differed from those in the nominal runs. The proposed controller yielded RMSEs of 0.5280 and 0.4123 N on the two passes, compared with 1.2688 and 0.9318 N for Entry. This comparison does not isolate the effect of changing the axial time constant or assess prediction under model mismatch.

## D. Computation Time and Delayed Reference Updates

We measured computation times offline in Python 3.12.16. For each active request, we added the time spent processing the preceding observation update to the current query and solve times. The first request incurred no preceding update cost. The proposed controller requested a new reference every eight samples, but the first uncommitted sample was only two sampling intervals ahead. We therefore counted a missed deadline when this sum exceeded the duration of those two intervals (nominally 40 ms), as determined from the simulated timestamps.

**TABLE III**  
**COMPUTATION TIME AND REFERENCE RELEASE DEADLINES OVER TEN PASSES**

| Implementation | Median (ms) | 95th percentile (ms) | 99th percentile (ms) | Maximum (ms) | Missed deadlines / requests |
|---|---:|---:|---:|---:|---:|
| Entry | 658.20 | 2,909.58 | 3,228.95 | 3,632.96 | 351 / 400 |
| Proposed, paired run | 6.39 | 10.67 | 12.56 | 55.70 | 4 / 19,510 |
| Proposed, isolated run | 6.12 | 11.44 | 14.68 | 63.79 | 3 / 19,510 |

The paired run evaluated Entry and the proposed controller in the same process. Both methods used the same two-sample release deadline. Entry requested one correction per cell visit. The isolated run evaluated the proposed controller in a separate process.

The proposed controller missed 4 of 19,510 deadlines in the paired run and 3 of 19,510 in the isolated run (Table III). In the paired run, the 95th percentile of its computation time increased from 3.21 ms on pass 1 to 12.66 ms on pass 10. The maximum over all ten passes was 55.70 ms, recorded on pass 7.

To assess the consequences of late updates, we conducted a discrete-event replay of the first two passes under condition A. A single worker processed requests in order, each using only the observations collected before submission. The controller initially held the correction at zero. A newer plan could replace the uncommitted commands only if it preserved the committed prefix and arrived by the release deadline. After a missed deadline, the controller continued executing the cached commands until a new plan took effect or the cache ran out.

For each of the two passes, we replayed the computation times of the proposed controller recorded on pass 10 of the paired run. The longest computation in this sequence took 27.73 ms. All 3,902 updates met their deadlines, and the force, displacement, and correction sequences matched those of the zero-delay replay. We then increased the service times at four predetermined requests per pass to at least 40, 64, 120, and 200 ms, respectively. Late requests continued to occupy the serial worker. Nine updates missed their deadlines across the two passes, and the controller used the cached reference for 72 samples. The resulting RMSEs were 0.5472 and 0.4149 N.

A separate 1,200 ms interruption exhausted the cached trajectory and stopped the simulation after 8,842 of the 15,608 samples in the first pass.

Thus, within-visit updates improved first-pass tracking in both simulated conditions. In the replay, the cached reference allowed execution to continue through nine late updates. Its finite horizon limited how long execution could continue without a new reference. The timing tests establish neither a hard real-time bound nor the stopping behavior of a physical robot.
