# IV. Conclusion

We developed a spatial iterative learning controller for constant force tracking along varying scanning paths on a surface with a coarse geometric reference and unknown local geometric deviations and stiffness. The learned spatial response field allows the controller to predict the contact response from nearby observations and refine local predictions on subsequent visits. As new observations become available, the controller uses these predictions to revise the uncommitted reference corrections within a rolling horizon during the same pass.

In simulation on a single surface, the pooled force RMSE over ten passes under condition A was 0.432 N with the proposed controller and 1.265 N with mesh iterative learning control. Under both path and disturbance conditions, updating the field during each cell visit yielded a lower first-pass RMSE than deferring the update until the end of the visit. The effect on the second pass differed between conditions.

The simulation used a transverse-axis servo model to approximate the axial response to reference corrections alone. The effect of errors in tracking the nominal trajectory therefore remains unresolved. Further work will characterize the physical axial response and evaluate force tracking with the corrections applied to the full nominal trajectory.

## 中文对照

我们提出了一种空间迭代学习控制器，用于在已有粗略几何参考、局部几何偏差和刚度未知的表面上沿变化的扫描路径跟踪恒定力。借助学得的空间响应场，控制器能利用邻近位置的观测预测接触响应，并在复访时细化局部预测。随着新观测到来，控制器利用这些预测，在同一轮扫描中修改滚动时域内尚未提交的参考修正量。

在单个表面的仿真中，条件 A 下十轮合并的力均方根误差为 0.432 N，网格迭代学习控制对应为 1.265 N。在两组路径与扰动条件下，与推迟到每次网格访问结束才更新相比，访问期间更新响应场均降低了首轮误差。第二轮的影响因条件而异。

仿真采用横向轴伺服模型，仅近似轴向对参考修正量的响应。因此，跟踪名义轨迹本身所产生的误差对力控制的影响仍未确定。后续工作将辨识实际轴向响应，并在完整名义轨迹上叠加修正量，评价力跟踪表现。

## 原文

This paper has addressed constant force tracking along varying scanning paths on a surface with a given coarse geometric reference and unknown local geometric deviations and stiffness. The learned contact response field allows measurements at one location to inform force predictions at nearby locations and repeated contacts to refine the local response. By incorporating these predictions into rolling-horizon reference generation, the controller can revise subsequent reference corrections as new observations become available during the same pass. In a ten-pass simulation on one surface, the proposed method reduced the pooled force RMSE by 65.84% relative to mesh iterative learning control.

For the specified Gaussian model and fixed observation directions and locations, the recursive update is equivalent to batch inference, and additional observations cannot increase the unadjusted posterior covariance. The reference optimization also admits a unique solution under the stated conditions. These properties do not establish convergence of the closed-loop force error. The present evaluation is limited to simulation, in which a servo model identified on a transverse axis approximated the response to axial reference corrections. Further work will characterize the physical axial response and evaluate force tracking on a robot executing the complete nominal trajectory with the learned corrections.

## 原文中文对照

本文研究了在给定粗略几何参考、局部几何偏差与刚度未知的表面上，沿变化扫描路径跟踪恒定力的问题。学得的接触响应场使一处测量可用于预测邻近位置的力，并通过重复接触细化局部响应。借助滚动时域参考生成中的这些预测，控制器能在同一轮获得新观测时修改后续参考修正量。单一表面十轮仿真中，与网格迭代学习控制相比，本文方法将合并力均方根误差降低了 65.84%。

对指定高斯模型，在观测方向和位置固定时，递推更新等价于批量推断，新增观测不会增大调整前的后验协方差。在所述条件下，参考优化也有唯一解。这些性质不能证明闭环力误差收敛。目前验证限于仿真，其中采用在横向轴上辨识的伺服模型来近似对轴向参考修正的响应。未来将辨识实际轴向响应，并在机器人执行完整名义轨迹与学得修正量时评价力跟踪。

## 中文提纲与依据

整节重写，仅为审阅候选。任务与已知几何 → 邻域预测及复访 → 同轮可修改范围（式 4、20、27、35，Pan 第 1–3 句）。整体方案对照 → 单改时机的首轮比较 → 次轮分歧（表 I、II，Yang 讨论首段第 5–6 句按证据分开）。代理只执行修正量 → 名义运动误差未计 → 原定验证计划（III-A.2，Jin 与 Liu 末段）。未写入稿件。
