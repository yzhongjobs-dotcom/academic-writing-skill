# Three plans, reconstructed from published papers

They show how concrete a cause, how definite an insight and how clear a section
job should be. They were reconstructed from the finished papers, so they record
the argument and not how the authors found it. Take from them the level of
detail and the links between the steps. The number of steps and sections
follows each paper's own content. Each opens with its summary, which a reader
from a neighbouring field can follow: the idea and what it makes possible stand
together there, while the conditions appear in the chain and in the outline.

## E1. A condition. The premise of the usual analysis does not hold

Kronander and Billard, *Stability Considerations for Variable Impedance
Control*, T-RO 2016.

**Summary.** A robot can now be told, before it moves, whether a given variable
stiffness profile is safe to execute: with an energy function that mixes
position and velocity, stability depends only on the profile itself and no
longer on the robot's state.

**Chain**
1. *Requirement.* Stiffness profiles obtained by demonstration, optimization or
   reinforcement learning have to be executed without losing stability.
2. *Difficulty and cause.* The standard proof assumes constant impedance. When
   the stiffness rises while the position error is not zero, energy enters the
   system and the classical energy function may grow. The closest work, the
   energy tank, limits the variation online, so its decision depends on the
   robot's state and the execution of a profile cannot be guaranteed beforehand.
3. *Insight.* Reasonable profiles rarely destabilize in practice, which suggests
   that the energy function is too conservative. With mixed position and
   velocity terms, the condition involves only the profiles and the inertia.
4. *Core design.* A bound that relates stiffness, damping and their rates of
   change.
5. *Gain.* A profile is checked offline, before execution (theorem, for constant
   apparent inertia).

**Core test.** The simulations and the validation procedure both rest on the
state-independent condition. The controller is standard and is therefore not
part of the advance.

**Advance.** Against the tank method [8]: verification before execution in place
of limitation during execution. It costs a constant inertia matrix, which needs
a model and the measured external force; the tank method does not need this.

**Name.** No coined name. "State-independent stability condition" states the
difference from the closest work.

**Outline**

| Section | Job | Takes up |
|---|---|---|
| II Preliminaries | The classical energy function cannot decide the case of varying stiffness | the requirement |
| III-A Conditions | Conditions on the profiles alone are sufficient | the term left undecided in II |
| III-B Validation | The free constant can be chosen from the profile, and a failed profile can be corrected | the condition of III-A |
| IV-A Simulations | On the closest work's own example and under perturbation, the profile is followed where the tank departs from it | the difference in step 2 |
| IV-B Real profiles | The condition is not too conservative to be useful | the obvious doubt about a sufficient condition |
| V Discussion | When to use which method | the cost of the constant inertia |

## E2. Two requirements conflict

Xing et al., *Impedance Learning for Human-Guided Robots in Contact With Unknown
Environments*, T-RO 2023.

**Summary.** A person can guide a robot over an unknown surface with less effort
and smaller error at the same time. The robot follows the motion the person
intends, and learns additional impedance only to cancel what the surface does;
this holds in real carving and grinding, for repeated and for new paths.

**Chain**
1. *Requirement.* A person guides a tool on a surface. The robot should be easy
   to move and the path error small.
2. *Difficulty and cause.* The environment disturbs the tool. To keep the path
   the person must push harder; with less effort the error grows. Controllers
   for the person leave out the environment, and controllers for the
   environment leave out the person.
3. *Insight.* The two aims separate once the person's force alone sets the
   reference motion, and the additional impedance serves only to cancel the
   disturbance.
4. *Core design.* Impedance learning that compensates the disturbance around a
   reference driven by the person's force.
5. *Gain.* Less effort and less error together (experiments with subjects, real
   carving and grinding), with a stability proof.

**Core test.** Without the learned compensation the person carries the
disturbance again. Without the reference set by the person, ease of guidance is
lost. The core is therefore the division of roles, and neither controller alone.

**Advance.** Two learning laws carry out one principle: constant coefficients
for nonrepetitive tasks, and coefficients periodic in space for repetitive ones.
The combination is an advance because the two aims conflict. Against the
velocity-based adaptation [4], no prior knowledge of the task is needed to set
the parameters.

**Outline**

| Section | Job | Takes up |
|---|---|---|
| II Problem | The disturbance is what ties effort to error | the conflict |
| III Nonrepetitive tasks | Cancelling the disturbance restores the motion set by the person | the model of II |
| IV Repetitive tasks | The same principle holds when the coefficients depend on position | the constant coefficients of III |
| V Known virtual disturbance | The learning identifies the disturbance, in both task types | the claims of III and IV |
| VI Real tasks | Effort and error both fall on real surfaces, in both task types | whether V carries over |

## E3. A premise does not hold here. The tool is borrowed

Yang et al., *Spatial Iterative Learning Control for Robotic Path Learning*,
T-CYB 2022.

**Summary.** A robot learns a contact path over repeated trials even though the
person who guides it never moves twice at the same speed, because it learns
along the path, where the task does repeat, and not along time.

**Chain**
1. *Requirement.* Over repeated trials the robot learns the path that gives the
   desired interaction force.
2. *Difficulty and cause.* Iterative learning compares trials at equal times, so
   it assumes that each trial repeats in time. A person moves at a different
   speed each time, and equal times then mean different places.
3. *Insight.* What repeats is the place and not the time: the spatial constraints
   are the same in every trial.
4. *Core design.* The reference is updated along the path, after the dynamics
   have been transformed from time to space.
5. *Gain.* The speed may differ between trials (convergence proof for motion in
   one direction with positive speed; simulation in which time-based learning
   oscillates as the speed changes).

**Core test.** With time as the index, the method is the existing one and fails
when the speed changes.

**Advance.** Spatial iterative learning was known in motion control and is
credited there. The advance is its use for learning a robot's path in contact,
where it removes the assumption of repetition in time.

**Name.** The familiar class "iterative learning control" with the one word that
states the difference, "spatial".

**Outline**

| Section | Job | Takes up |
|---|---|---|
| II Problem | The force depends on the unknown environment and on the reference | the requirement |
| III-A Transformation | The dynamics can be written along the path | the insight |
| III-B, C Law and analysis | The update along the path reaches the desired force | the form of III-A |
| IV Surface exploration | The learning works, and it keeps working when the speed changes, where time-based learning does not | the premise of step 2 |
| V Teaching by demonstration | It works with a person, whose speed cannot be prescribed | the task that motivated the paper |
