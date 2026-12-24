R='skill_v3/'
def rd(p): return open(R+p,encoding='utf-8',newline='').read().replace('\r\n','\n')
def wr(p,s): open(R+p,'w',encoding='utf-8',newline='\n').write(s)
def sub(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:60]); return s.replace(a,b)

p='nature-shared/core/robotics-logic-skeletons.md'; s=rd(p)
i=s.index('## LS02｜Abstract'); j=s.index('## LS03',i)
s=s[:i]+'''## LS02｜Abstract

The proposed method is the subject of the abstract. The reader learns what is
proposed, which idea makes it work, what property or ability it therefore has,
and what shows this. A good abstract lets an expert say "it achieves this by
that" after one reading, and makes the expert want to see how.

This pattern comes from a sentence-by-sentence reading of 60 abstracts: 37
co-authored by Yiming Jiang, Chenguang Yang or Yanan Li, and 23 by others. The
record and the counts are in `../../../优化交接_20261210/范文精读/摘要/`.

**Parts, in order**

| Part | What it says | How much |
|---|---|---|
| Opening | The method, for which object and task, under which difficulty; or first the problem that calls for it | 27 open with the method; 33 open with the problem, and 30 of these reach the method after one to three sentences |
| Difference | The one point where the work departs from existing methods | After a method opening, 21 of 27 have no such sentence and 6 have one; the design follows at once |
| Method | One sentence for each design: what is designed, and what it does or guarantees | The body, about three sentences |
| Guarantee | The property that is proved | One sentence (16 papers), a clause of a design sentence, or nothing when the theory is not a contribution |
| Evidence | Platform or task, and the finding | One sentence in 44 papers, two in 10 |

Open with the method when the task and its difficulty are familiar to the field
(uncertain robot dynamics, unknown environments: P05, P09, P17, Fuzzy2023, G02,
G08). Open with the problem when the problem itself is what the reader does not
yet see, as when two goals conflict or a standard analysis fails (R13, G01, K16).

**How deep each part goes.** Depth follows importance:
- A borrowed tool is told by its **role**: what it is used for (P17, the RBFNN
  "to compensate for the effect caused by the dynamic environments").
- A design of the paper is told down to the **property** it brings, one that the
  theory or the experiments can confirm (Fuzzy2023, "such that the tracking
  errors will not violate the prescribed output constraints").
- The core design also gives its **key idea**: which information it uses, or what
  it changes in the structure of the problem (P05, "an integration of the
  historic data of NN regression such that information of the estimate error can
  be utilized to improve the convergence"). Of the 25 abstracts that state a key
  idea, 21 also state an advantage; of the 11 that stop at roles, 5 do. The key
  idea is what makes the novelty visible.

Equations, update steps, derivations and parameters stay in the later sections.
Detailed comparisons with particular papers, and secondary technical benefits,
stay in the contribution list: Fuzzy2023 leaves the relaxed assumption on the
weight estimates there, and L03 the absence of a regressor.

**The advantage.** It is concrete, and it belongs to the design that produces it:

| Kind | Example | Place |
|---|---|---|
| A limitation or requirement removed | G02, "does not require repeating the interaction with the environment in time" | With the design |
| A stronger property | Semiglobal stability "extended to global stability" (Fixed-Time Neural Control) | With the design |
| A new ability | P09, "can deal with unstable situations that are typical of tool use" | With the design |
| Better performance | G03, "outperform conventional controllers in contact tooling" | In the evidence sentence |

One main advantage carries the abstract. The comparison is with a class of
methods ("conventional", "existing"), and when one sentence covers several
classes the stated difference holds for each.

**What links the sentences.** Each design answers a need that is already on the
page: the task, the difficulty, or what the previous design leaves open (G10,
"To ensure the stability, a minimal complementary input is designed"; P17, the
controller tracks the trajectories that the motion model generates). With the
needs visible, a list of modules becomes an argument.

**Length.** 150–200 words, or the journal's limit. The middle half of the 60
abstracts runs from 135 to 174 words, in about seven sentences.

**Writing the outline.** State the core claim in one sentence: what is proposed,
its key idea and its main advantage. Mark each part of the method as borrowed,
own or core, which sets its depth. Then list the sentences; for each, give its
function, the need or object it takes up, the evidence behind it, and the A09
sentence with the same function that it will follow.

**Variant.** A paper whose contribution is a condition or an analysis spends
most of the abstract on the problem chain and gives the method in one sentence
with its distinguishing property (K16: five problem sentences, one
"state-independent stability constraint", p.1).

'''+s[j:]
s=sub(s,'the end). Each paper\'s full','the end); LS02 rests on a wider reading of 60 abstracts. Each paper\'s full')
wr(p,s)

p='nature-shared/core/robotics-writing-examples.md'; s=rd(p)
bank='''### A09｜Sentences by function: the actual English for each step of the outline

For each sentence of the outline (LS02), choose a sentence below with the same
function, keep its construction, and replace its science with the author's.
The quotations are verbatim from published abstracts, apart from repaired line
breaks. When none fits, take the construction from A01–A08.

**Proposing the method** (method, object, task, difficulty)
- "This article presents an adaptive control method for dual-arm robot systems to perform bimanual tasks under modeling uncertainties." (P05)
- "In this article, an adaptive fixed-time fuzzy control scheme is proposed for an uncertain robot manipulator with user-defined performance." (Fuzzy2023)
- "This paper presents a novel human-like learning controller to interact with unknown environments." (P09)
- "This article proposes a spatial learning control system for robots to achieve a desired behavior during interacting with unknown environments." (G08)

**Leading in from the problem** (the ability that exists, then its limit)
- "However, the stability guarantee may sacrifice the demonstration learning accuracy." (R13)
- "However, achieving variable target impedance with guaranteed stability is not trivial, particularly under parametric uncertainty in the robot dynamics." (G01)
- "To this end, this letter proposes a force-dependent variable impedance controller (FVIC) that provides compliance in the presence of reference uncertainty and improves the position tracking accuracy as the certainty of the reference position increases." (FVIC)

**Naming the difference**
- "Different from the traditional symmetric bimanual robot control, we study the dual-arm robot control with relative motions between robotic arms and a grasped object." (P05)
- "Different from existing iterative learning control methods in the literature, this method does not require repeating the interaction with the environment in time" (G02)
- "Compared with the trajectory iteration algorithm based on time domain, which requires maintaining a fixed motion speed for each iteration, the proposed method can remove this limitation" (G08)

**A borrowed tool and its role**
- "In this controller, a radial basis function neural network is used to compensate for the effect caused by the dynamic environments." (P17)
- "Then, adaptive online estimation for impedance parameters is employed to deal with the nonlinear and variable stiffness property of the limb model." (P03)
- "The critic NN is introduced to evaluate the long-time performance of the designed control in the current time step, and the action NN is used to compensate for the unknown dynamics." (AUV neural control)

**A design and the property it brings**
- "A novel symmetrical barrier Lyapunov function is designed based on the error conversion mechanism and the performance function such that the tracking errors will not violate the prescribed output constraints." (Fuzzy2023)
- "A neural learning law is designed to ensure finite-time convergence of the neural weight learning, such that exact matching with the reference model can be achieved after the initial iteration." (G09)
- "A switching mechanism is integrated into the control design such that the semiglobal stability of the conventional NN control systems can be extended to global stability." (Fixed-Time Neural Control)

**A design introduced by its need**
- "To ensure the stability, a minimal complementary input is designed for the learned second-order impedance system." (G10)
- "In addition, to deal with the inevitable dynamic uncertainties, a radial basis function neural network (RBFNN) is employed for the robot, with a novel composite learning law to update the NN weights." (P05)
- "To overcome the potential instability problem in the presence of delayed communication channels, wave variables and their corrections are effectively embedded into the control system" (Teleoperation control)

**The key idea of the core design**
- "The composite learning is mainly based on an integration of the historic data of NN regression such that information of the estimate error can be utilized to improve the convergence." (P05)
- "In this FVIC, the stiffness and damping of the robot are defined as functions of force and force rate, respectively, to ensure compliance and stability." (FVIC)
- "the controller compensates for the disturbance in the environment in interaction tasks by adapting feedforward force and impedance" (P09)
- "the information of parameter estimation error was properly integrated into the proposed identification algorithm, such that enhanced estimation performance was achieved" (finite-time parameter estimation)
- "Any geometric knowledge of contact surfaces is not required by projecting the force into the redundant space of the visual task rather than the surface’s normal space." (Hybrid vision-force control)

**The ability gained**
- "In contrast with conventional learning controllers, the new controller can deal with unstable situations that are typical of tool use and gradually acquire a desired stability margin." (P09)
- "By using the formulation of the GMR result, the regression task can be completed without using the ground-truth information of the human impedance parameters." (G10)
- "In contacting with the environment, the force is estimated by a force observer, so sensing devices are not required." (G08)

**The guarantee**
- "An analysis of the interaction dynamics using Lyapunov theory yields the conditions for convergence of the closed-loop interaction mediated by this controller." (G03)
- "The proposed method can achieve variable active stiffness and damping with guaranteed exponential stability and passivity of the closed-loop system, which ensures safe interaction." (G01)

**The evidence**
- "Comparative simulations and experiments are conducted on a robot platform to verify the effectiveness of the proposed method." (G08)
- "Numerical simulation results demonstrate the validity of the proposed control and learning algorithm." (P05)
- "The implementation of this controller for typical interaction tasks including drilling, cutting, and haptic exploration shows that this controller can outperform conventional controllers in contact tooling." (G03)
- "The numerical simulation and experimental tests demonstrate that the proposed ETANIC scheme can achieve better efficiency for controlling the robotic systems to perform the interaction tasks with the environment in comparison to the adaptive neural IC (ANIC)." (G05)

**Use.** Prefer the plain verbs of these sentences ("used", "employed",
"designed", "developed", "integrated"). Repeating the name of an object links
two sentences more clearly than a connective. Self-praise found in some sources
("novel", "effectively", "properly") adds nothing that the stated property does
not already say, and a guarantee names the property obtained, not only the tool.

'''
s=sub(s,'## 正文：全文与章节组织',bank+'## 正文：全文与章节组织')
s=sub(s,'摘要的信息取舍、方法优势、长度及验证表达由当前 `section/abstract.md` 承担，','摘要写什么、写到哪一层、优势放在哪里及长度由 LS02（robotics-logic-skeletons.md）承担；提纲中每一句的英文从 A09 选取功能相同的原句，再用 A06、A07 核对整段的推进与语言习惯；')
s=sub(s,'A06 默认语言锚点；A07 核心对象／验证实现；','A09 按句子功能选原句；A06 默认语言锚点；A07 核心对象／验证实现；')
wr(p,s)

p='nature-writing/static/fragments/section/abstract.md'; s=rd(p)
i=s.index('Many readers see only'); j=s.index('If the user asks to discuss')
s=s[:i]+'''Many readers see only the abstract. The proposed method, or the main finding, is
its subject: the reader learns what is proposed, which idea makes it work, what
it therefore achieves, and what shows this. A working abstract may be drafted
early from supported author content; align the final abstract with the actual
results, guarantees and boundaries.

## Deciding the content

Write one sentence, for yourself, that states the core claim: what is proposed,
its key idea and its main advantage. Then give each part the depth its
importance deserves. An established tool is told by its role, a design of the
paper by the property it brings, and the core design also by its key idea. How
each step is computed stays in the Method.

State the advantage concretely, as a limitation removed, a stronger property, a
new ability or a better result, next to the design or evidence that supports it.

Read the chosen content as a chain: each sentence takes up the object or the
need left by the one before it, so that each design arrives as an answer.

Aim for 150–200 words unless the journal sets a limit. Length comes from the
choice of content.

'''+s[j:]
i=s.index('Settle the logic with LS02'); j=s.index('## Discovery-centred')
s=s[:i]+'''Settle the logic with LS02 in the shared `robotics-logic-skeletons.md`. Then
write each sentence from an actual sentence with the same function in A09 of
`robotics-writing-examples.md`, with all scientific content replaced by the
author's. A06 is the default anchor for the language of the whole paragraph,
with A07/A02/A04/A05 as further main references.

A method contribution opens with the reference's actual form, `This paper
proposes …` (A06) or `This article presents …` (A07), adapted to the author's
method, object, task and conditions, and the design follows at once. LS02 says
when to open with the problem instead. Name each later scientific object
directly.

'''+s[j:]
wr(p,s)

p='nature-polishing/static/fragments/section/abstract.md'; s=rd(p)
i=s.index('Many readers see only'); j=s.index('Preserve an argument that is already')
s=s[:i]+'''Many readers see only the abstract. The proposed method, or the main finding, is
its subject: the reader learns what is proposed, which idea makes it work, what
it therefore achieves, and what shows this. Follow the journal where it requires
a strict format (see the loaded `journal/*.md` fragment).

## Polishing priorities

Read the draft once as such a reader and state the core claim in one sentence.
Then judge the draft against that claim, content first:

- **The novelty.** The key idea of the core design and its main advantage are on
  the page, stated concretely and next to each other.
- **The depth.** An established tool is told by its role, a design by the
  property it brings, the core design also by its key idea. Computation steps,
  proof detail and parallel results go back to the later sections.
- **The chain.** Each design answers a need already on the page. Supply a missing
  link in the sentence where it belongs, and bring the method forward when the
  background delays it.
- **The length.** 150–200 words unless the journal sets a limit, reached through
  the choice of content.

'''+s[j:]
s=sub(s,'''`robotics-writing-examples.md`: A06 is the default language anchor, with
matching main passages from A07/A02/A04/A05 and local supplements as needed. A''','''`robotics-writing-examples.md`: A09 gives actual sentences by function, and A06
is the default anchor for the language of the whole paragraph, with
A07/A02/A04/A05 as further main references. A''')
wr(p,s)
