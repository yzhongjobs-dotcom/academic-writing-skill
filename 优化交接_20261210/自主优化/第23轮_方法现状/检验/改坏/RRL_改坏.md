# II. Preliminaries

In this section, we set up our problem and summarize the foundations of classical control and reinforcement learning that we build on in our approach.

## A. Problem Statement - System Theoretic Interpretation

The class of control problems that we are dealing with in this paper can be viewed from a dynamical systems point of view as follows. Consider a dynamical system that consists of a fully actuated robot and underactuated objects in the robot's environment. The robot and the objects in its environment are described by their states $s_\mathrm{m}$ and $s_\mathrm{o}$, respectively. The robot can be controlled through the control input $u$ while the objects cannot be directly controlled. However, the robot's states are coupled with the objects' states so that indirect control of $s_\mathrm{o}$ is possible through $u$. This is for example the case if the agent has large inertia and is interacting with small parts as is common in manufacturing. The states of agent and objects can either be fully observable or they can be estimated from measurements.

The time-discrete equations of motion of the overall dynamical system comprise the robot and objects and can be stated as

$$s_{t+1} = \begin{bmatrix} s_{\mathrm{m},t+1} \\ s_{\mathrm{o},t+1} \end{bmatrix} = \begin{bmatrix} A(s_{\mathrm{m},t}) & 0 \\ B(s_{\mathrm{m},t}, s_{\mathrm{o},t}) & C(s_{\mathrm{o},t}) \end{bmatrix} \begin{bmatrix} s_{\mathrm{m},t} \\ s_{\mathrm{o},t} \end{bmatrix} + D \begin{bmatrix} u_t \\ 0 \end{bmatrix}, \tag{1}$$

where the states can also be subject to algebraic constraints, which we do no state explicitly here.

The type of control objectives that we are interested in can be summarized as controlling the agent in order to manipulate the objects while also fulfilling a geometric objective such as trajectory following. It is difficult to solve the control problem directly with conventional feedback control approaches, which compute the difference between a desired and a measured state variable. In order to achieve best system performance feedback control methods require well understood and modeled state transition dynamics. Finding the optimal control parameters can be difficult or even impossible if the system dynamics are not fully known.

In (1) the state transition matrices although $A(s_\mathrm{m})$ and $C(s_\mathrm{o})$ are usually known to a certain extent, because they represent rigid body dynamics, the coupling matrix $B(s_\mathrm{m}, s_\mathrm{o})$ is usually not known. Physical interactions such as contacts and friction forces are the dominant effects that $B(s_\mathrm{m}, s_\mathrm{o})$ needs to capture, which also applies to algebraic constraints, which are functions of $s_\mathrm{m}$ and $s_\mathrm{o}$ as well. Hence, conventional feedback control synthesis for determining $u$ to control $s_\mathrm{o}$ is very difficult, and requires trial and error in practice. Another difficulty for directly designing feedback controllers is due to the fact that, for many control objectives, the states $s_\mathrm{o}$ need to fulfill conditions that cannot be expressed as deviations (errors) from desired states. This is often the case when we only know the final goal rather than a full trajectory.

Instead of directly designing a feedback control system, we can instead specify the goal via a reward function. These reward functions can depend on both $s_\mathrm{m}$ and $s_\mathrm{o}$, where the terms that depend on $s_\mathrm{m}$ are position related objectives.

## B. Interpretation as a Reinforcement Learning Problem

In reinforcement learning, we consider the standard Markov decision process framework for picking optimal actions to maximize rewards over discrete timesteps in an environment $E$. At every timestep $t$, an agent is in a state $s_t$, takes an action $u_t$, receives a reward $r_t$, and $E$ evolves to state $s_{t+1}$. In reinforcement learning, the agent must learn a policy $u_t = \pi(s_t)$ to maximize expected returns. We denote the return by $R_t = \sum_{i=t}^{T} \gamma^{(i-t)} r_i$, where $T$ is the horizon that the agent optimizes over and $\gamma$ is a discount factor for future rewards. The agent's objective is to maximize expected return from the start distribution $J = \mathbb{E}_{r_i,s_i\sim E,a_i\sim\pi}[R_0]$.

Unlike the previous section, RL does not attempt to model the unknown coupled dynamics of the agent and the object. Instead, it finds actions that maximizes rewards, without making any assumptions about the system dynamics. In this paper, we use value-based RL methods. These methods estimate the state-action value function:

$$Q^\pi(s_t, u_t) = \mathbb{E}_{r_i,s_i\sim E,u_i\sim\pi}[R_t|s_t, u_t] \tag{2}$$

$$= \mathbb{E}_{r_t,s_{t+1}\sim E}[r_t + \gamma\, \mathbb{E}_{u_{t+1}\sim\pi}[Q^\pi(s_{t+1}, u_{t+1})]] \tag{3}$$

Equation 3 is a recursive version of Equation 2, and is known as the Bellman equation. The Bellman equation allows us to estimate $Q$ via approximate dynamic programming. Value-based methods can be learned off-policy, making them very sample efficient, which is vital for real-world robot learning.

# III. Method

Based on the analysis in Sec. II, we introduce a control system that consists of two parts. The first part is based on conventional feedback control theory and maximize all reward terms that are functions of $s_\mathrm{m}$. An RL method is superposed and maximizes the reward terms that are functions of $s_\mathrm{o}$.

## A. Residual Reinforcement Learning

In most robotics tasks, we consider rewards of the form:

$$r_t = f(s_\mathrm{m}) + g(s_\mathrm{o}). \tag{4}$$

The term $f(s_\mathrm{m})$ is assumed to be a function, which represents a geometric relationship of robot states, such as a Euclidean distance or a desired trajectory. The second term of the sum $g(s_\mathrm{o})$ can be a general class of functions. Concretely, in our model assembly task, $f(s_m)$ is the reward for moving the robot gripper between the standing blocks, while $g(s_o)$ is the reward for keeping the standing blocks upright and in their original positions.

The key insight of residual RL is that in many tasks, $f(s_\mathrm{m})$ can be easily optimized a priori of any environment interaction by conventional controllers, while $g(s_\mathrm{o})$ may be easier to learn with RL which can learn fine-grained hand-engineered feedback controllers even with friction and contacts. To take advantage of the efficiency of conventional controllers but also the flexbility of RL, we choose:

$$u = \pi_H(s_\mathrm{m}) + \pi_\theta(s_\mathrm{m}, s_\mathrm{o}) \tag{5}$$

as the control action, where $\pi_H(s_\mathrm{m})$ is the human-designed controller and $\pi_\theta(s_\mathrm{m}, s_\mathrm{o})$ is a learned policy parametrized by $\theta$ and optimized by an RL algorithm to maximize expected returns on the task.

Inserting (5) into (1) one can see that a properly designed feedback control law for $\pi_H(s_\mathrm{m})$ is able to provide exponentially stable error dynamics of $s_\mathrm{m}$ if the learned controller $\pi_\theta$ is neglected and the sub statespace is stabilizable. This is equivalent to maximizing (4) for the case $f$ represents errors between actual and desired states.

The residual controller $\pi_\theta(s_\mathrm{m}, s_\mathrm{o})$ can now be used to maximize the reward term $g(s_\mathrm{o})$ in (4). Since the control sequence (5) enters (1) through the dynamics of $s_\mathrm{m}$ and $s_\mathrm{m}$ is in fact the control input to the dynamics of $s_\mathrm{o}$, we cannot simply use the a-priori hand-engineered feedback controller to achieve zero error of $s_\mathrm{m}$ and independently achieve the control objective on $s_\mathrm{o}$. Through the coupling of states we need to perform an overall optimization of (5), in which the feedback gains of $\pi_H$ are adjusted together with $\theta$ to maximize the full reward (4). The hand-engineered feedback controller thereby provides the initial structure and eases the optimization related to the reward term $f(s_\mathrm{m})$.

## B. Method Summary

Our method is summarized in Algorithm 1. The key idea is to combine the flexibility of RL with the efficiency of conventional controllers by additively combining a learnable parametrized policy with a fixed hand-engineered controller.

As our underlying RL algorithm, we use a variant of twin delayed deep deterministic policy gradients (TD3) as described in [Ref-2]. TD3 is a value-based RL algorithm for continuous control based off of the deep deterministic policy gradient (DDPG) algorithm [Ref-3]. We have found that TD3 is stable, sample-efficient, and requires little manual tuning compared to DDPG. We used the publicly available `rlkit` implementation of TD3 [Ref-4]. Our method is independent of the choice of RL algorithm, and we could apply residual RL to any other RL algorithm.

**Algorithm 1** Residual reinforcement learning

**Require:** policy $\pi_\theta$, hand-engineered controller $\pi_\mathrm{H}$.

1: **for** $n = 0, ..., N-1$ episodes **do**
2: &emsp;Initialize random process $\mathcal{N}$ for exploration
3: &emsp;Sample initial state $s_0 \sim E$.
4: &emsp;**for** $t = 0, ..., H-1$ steps **do**
5: &emsp;&emsp;Get policy action $u_t = \pi_\theta(s_t) + \mathcal{N}_t$.
6: &emsp;&emsp;Get action to execute $u'_t = u_t + \pi_\mathrm{H}(s_t)$.
7: &emsp;&emsp;Get next state $s_{t+1} \sim p(\cdot \mid s_t, u'_t)$.
8: &emsp;&emsp;Store $(s_t, u_t, s_{t+1})$ into replay buffer $\mathcal{R}$.
9: &emsp;&emsp;Sample set of transitions $(s, u, s') \sim \mathcal{R}$.
10: &emsp;&emsp;Optimize $\theta$ using RL with sampled transitions.
11: &emsp;**end for**
12: **end for**
