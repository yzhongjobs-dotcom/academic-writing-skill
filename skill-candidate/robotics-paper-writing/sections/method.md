# Method

The Method lets a peer see what each part of the design computes, why it has to
be built that way, and what is then guaranteed. A reader who finishes it could
rebuild the algorithm, explain each key choice without the authors, and say
where the result stops.

This guide comes from a close reading of the whole Method of about 30 published
papers. A page number is given with a quotation; the codes are listed at the
end. Complete passages are in [../examples/method.md](../examples/method.md)
(cards M01–M15) and are read while writing.

## The line of the Method

A Method follows one of two lines, depending on how its parts depend on each other.

**A framework of several parts** is told from the whole to the parts. A diagram and
the paragraph that walks through it along the signal flow come first: what each
block receives, what it computes, what it hands on, and which requirement it
meets. Then each part is developed, and each new part opens with the difficulty
it has to solve in this whole. The steps below are used inside a part.

**A design that grows out of what the previous step lacks** is reached step by
step from what the task requires:

1. **The requirement.** What is given and measured, what is unknown, what has to
   be achieved.
2. **The simplest answer**: the model with only known compensation, the usual
   controller, the ideal law with everything known.
3. **What stops it**: the term it cannot handle, the quantity that is not
   available, the property that is lost.
4. **The construct** that acts at this place, down to the formulas that compute
   with it.
5. **What it achieves**, and under which condition.

P11 shows the line whole. Without disturbance the robot follows the human (3).
With the disturbance the system "could become unstable [...] because of the
undesired terms" (8)–(9). If the disturbance were measurable, one law would
cancel it (10); it "is hard to be accurately estimated", so the impedance is
learned (11)–(12). The closed loop with the learned terms is set beside the
ideal one (14)–(17), the theorem states stability, and the text says what this
means for the user. Every equation answers a question left by the one before.

## What is said about a key design

The few designs on which the contribution rests are explained; the others are
stated. Around the equation of a key design the reader finds four things, in
one to three sentences before it and one to three after it:

| The reader asks | How exemplars answer |
|---|---|
| What is it for? | The obstacle just met, or a purpose clause: "This motivates the search for a less conservative Lyapunov candidate function than (5)" (K16 p.3) |
| How does the formula do it? | The term that acts, and which way the quantity moves: "When the current velocity increases, the learning speed will correspondingly decrease due to the decrease of Λ" (P11 p.5); a steady state or scalar case that makes it visible: "F⊥ is thus proportional to k⊥(z). This is the intuition of why we adapt the stiffness gain" (AER p.4) |
| Why this form and not the obvious one? | The cost of the alternative, through its mechanism: lumping the uncertainty with the disturbance needs a bounded derivative, and that derivative contains accelerations that the switching control makes large (ESO Remark 2, M10) |
| How far does it go? | The condition, the approximation or the price, next to the claim: "the error range must be determined in advance, which requires a higher control performance" (HQP p.5) |

One sentence often answers two of them, and each answer is given once.

### The equation decides the wording

What the text says a design does is read off the equation and the proof, not
off the name of the design or the plan it started from. Before writing about a
key equation, answer on paper:

- From which measured, stored or computed quantities is each term obtained at
  run time, and in which order?
- In which direction does the quantity move when the error grows, shrinks and
  vanishes, and from which initial value?
- What changes in the error dynamics, in the proof or in the result when this
  term is removed?

The verb follows from the answers. *Compensates*, *estimates*, *identifies*,
*converges to*, *bounds* and *minimizes* are different facts, and exemplars
keep them apart. G03 proves that the force and the trajectory converge, then
writes: "However, note that the analysis of Appendix A does not show that F,
K_S, and K_D converge to the respective values", gives the reason from its own
equation (the sum can vanish while the parts do not) and names the condition
under which they do (p.4). The controller is presented as one that compensates
the interaction, which is what it does, and nothing is lost.

The same reading settles what to write when the name, a claim or a proof in the
material goes further than the equation:

- *The result holds under a condition or in a weaker form.* State that condition
  and that form, as an assumption or in the theorem, and use the weaker verb
  everywhere: "The PE condition is necessary to ensure the convergence of the
  estimated parameters. However, this condition is not easy to guarantee" (APE
  p.4); the matching condition "is assumed to be existed that facilitates
  subsequent stability proof" (ESO p.4).
- *A quantity in the formula is not available as written.* Say what stands for it:
  a model "not used in the following robot controller design, but only for
  analysis purpose" (P11 p.3), "the approximation of the gradient" (ILCW), a
  filtered signal that replaces a velocity (APE).
- *A term does less than its name says.* Describe what it does, and rest the
  reason for the design on that. The purpose sentence before the equation, the
  name of the term, the comment after the theorem and the comparison with the
  simpler law then tell one story. If nothing true is left to say for the term,
  it is stated without a role.

In each case the prose stays that of a finished paper: it says what holds and
from what. What the author must supply or decide (an equation that may contain
an error, a contribution worded more strongly than the result) goes at the head
of the notes to the author, with the equation and the wording it affects. A
missing step without which the computation cannot be followed is asked for there
too, and marked in the text at its place, as [../SKILL.md](../SKILL.md)
describes.

## Where the words go

Length follows the number of new parts. One control law with one update law takes
about 1300 to 2400 words, equations and proofs not counted; a framework of several
new parts, an analysis of conditions, or a learning method with its theory takes
about 2700 to 5000. The useful comparison is with the one or two papers of the same
journal whose structure is closest. Within this length the key designs get the
space, and the rest is kept short:

| Kept short | How exemplars do it |
|---|---|
| The rigid-body model, its properties, a standard geometric relation | The equation, the symbols, a citation: about 65 words in K16, 120 in AER. The derivation of a known relation is left out |
| Motivation already given in the Introduction | The survey of methods and its citations stay there. A part opens with the difficulty of this step, in one to three sentences |
| A borrowed tool used as it is | What it takes and gives, its citation, and one reason: about 70 words for the network and PPO in AER. A tool that the paper changes is written to the formula that will be changed, with what it lacks there |
| Algebra | "Substituting (11) into (1) yields" and the final form (P11). A derivation that produces a design quantity stays in the text; one that only serves the proof goes to the appendix |
| Terms of a standard feedback law, filter or cost | The where clause. A sentence on the action is kept for the one term that is new |
| Variants that are not used, tuning history, parameter values | Left out, or given in the experiments |

The role of a design is told at its equation and nowhere else at length: the
overview before it names what each part is responsible for, and the comment after
the theorem speaks of the result. A condition or a limit is told where it arises,
next to the equation or the theorem it concerns, and is not repeated.

**What a user has to choose or change to run the method belongs here.** For a
parameter that trades one property for another, one or two sentences beside its
formula say what increasing and decreasing it bring and what bounds the choice:
"should be manually tuned to be large enough to provide adequate convergence speed"
(P11 p.5). The discretization, approximation, regularization or treatment of a
singular case without which the algorithm does not run on the robot follows the
formula it changes, with what it changes and what this means for the result
above.

## Problem formulation

It fixes what the Method must deliver. Later subsections say which part of this
requirement they take up and why the parts before them do not yet meet it. It
gives the model, what is measured and what is unknown, and ends with the open
part:

- criteria the design has to satisfy, taken up one by one later (AER: three
  criteria that return in the reward; C01: passive, moves along f, tunable
  impedance; G08);
- the unknown that remains once the simple controller is written (G07, P11);
- the open part of a borrowed framework (G10), or the controller with its
  estimates as placeholders (G08);
- the insight from which later constructs take their reason (R13 p.4;
  T02: force tracking restated as learning an impedance policy).

Borrowed models, approximators, lemmas and analysis tools are placed here or in
preliminaries, so that the design sections hold what is new.

## Order of the parts

Parts follow the dependency of the algorithm: a quantity is defined before the
part that uses it. The usual chain is model → data or inputs → what is computed
from them → update or control law → maintenance of what persists → analysis
(M03 shows it inside one subsection). Other orders have their reasons:

- the inner loop first when the analysis of the outer loop assumes it (G07,
  G09); the outer loop first when its output is the reference (L03, P03);
- the baseline and its closed loop, then the new law as a change of it (G05, G06,
  P11, AER);
- the weaker case, then only what the stronger case changes: the second use of a
  tool is written by its difference (G06, APE, P11 Section IV);
- the control law before the law of its estimate, with a sentence that announces
  it (G01, G08); a tool shared by two parts once, in the first (G04).

**The overview of a framework** is written beside its diagram, with the same names
and symbols (HQP p.4, M04; EIS: one part generates subgoals, one keeps them
feasible, one selects the best). Each part then opens from its responsibility.
In a learning framework, the state, the action and each reward or loss term are
explained by the requirement they serve; a network or a known algorithm is
named with its citation, its input and output, and the reason it suits the
task. Training or filtering steps without which the method does not run belong
to the Method; sizes and values go to the experiments.

## Introducing a construct

The need appears in the derivation just before the construct. Choose the route
by which the need really arises:

| Route | Steps | Papers |
|---|---|---|
| Exposed term | Write the existing analysis in the paper's notation and point at the term it cannot handle; the construct removes or uses it | K16, G11, C01, R13 |
| Baseline → obstacle → replacement | The simplest or ideal version; why it is not enough or cannot be realized; the new version as a change of it | G05, G06, P03, G04, AER, C01 |
| Unavailable quantity | A quantity the design needs cannot be measured; a tool or an idea produces it | L03, G07, G08, ESO, P05, P17 |
| Isolate, then learn | The structure leaves the error to depend on one unknown; known, the task is solved; unknown, it has a property through which it is learned | P11, G02, G03, L03 |
| Insight → augmentation | A margin or a free direction is found; the construct exploits it | C01 (M07), G03 |

**How a subsection opens** (settled with the author from 20 papers):

| Kind of subsection | Opening |
|---|---|
| Introduces a core construct that is new relative to existing methods | Existing method class → its limit as a mechanism → purpose → design, at the start (P03, K16, L03, G04, G08, G10, R13) or right before the construct after a baseline (G05, G06, G01, P17). Shorter, and the usual form for the further parts of a framework: an unknown left over → its remedy; an observation → purpose → design |
| Continues a derivation or adds the next construct | From the previous result, or from what the previous construct leaves undone (K16 III-B, C01 III-B; M06) |
| Presents a borrowed module, model or preliminaries | A definition, with at most one sentence on why it is chosen. Its limit is named only when the next step changes it |
| States or analyses a theorem | The theorem, or the result it builds on (M13) |

A paper may also keep all motivation in the Introduction and open every
subsection with a definition or a roadmap (Fuzzy2023, G02, G09).

## Equations and level of detail

- **The core construct** is written to the formula the algorithm computes: the
  data it uses, the error or prediction formed from them, the update (P05
  (44)–(48), T02 (13)–(22), R13 (38)–(40)). An abstract conditional expectation
  or "is learned by" is too shallow.
- **A borrowed module** is written to the formula the method or the theorem uses,
  with its citation. A secondary maintenance step gets its action and formula.
- **After an equation**, the where clause gives the identity of each new symbol
  and the condition on it. An explanation of how the formula acts follows only
  for a key design; repeating the formula in words adds nothing.
- **A reason longer than two or three sentences**, a comparison with the closest
  work at the level of an assumption or a mechanism, and an implementation note
  become a Remark next to the equation (ESO Remark 2, P05 Remark 4, G02).
- **An estimate used later** is followed to its use by its symbol or by a forward
  reference.
- **A concept used by a criterion, a selection rule or a theorem** (a class of
  stability, feasibility, an excitation condition) is given as a formal definition
  before its use, with its relation to the known one.
- **A small example or a sketch** makes an abstract difficulty visible before the
  design that removes it.
- **An algorithm box** serves online optimization, switching between branches and
  learning methods; its lines point to the equations.
- **Outside the Method**: parameter values, tuning history, names of solvers, and
  derivations that only the proof uses (appendix).

## Theory

A new law or condition gets a theorem or proposition right after the construct
it covers, one after the last update law or one per design. A system that
integrates known modules reuses the cited proof and states the result in prose
(P17, G04). A known property or a special case takes one sentence. The theorem
states system, conditions, laws and conclusion with the exact kind of guarantee.
A long proof goes to the appendix; a borrowed theorem is not proved again.

**After the theorem** say in a few sentences what the result means for the use
of the method, and where it stops when a reader could take it for more: a
special case that makes a condition readable (K16, two scalar examples), what
the user gains (P11 p.5), what is not shown (G03 p.4). When there is no proof
and the reader would expect one, as for stability under a learned or varying
controller, say what acts in its place: "This is left as future work. Instead we
discuss here practical measures" (AER p.5). The scope of a result stands here,
next to it; open problems of the whole approach belong to the discussion or
conclusion.

**When the core is a condition**, it is written as a chain: condition → a
construction that satisfies it → the computable formula obtained by inserting
it; each step opens with why the previous one cannot yet be used (G10, K16, R13).

## Writing

1. **Read the equations** as above, in Chinese: for each key design its purpose,
   how the formula acts, why this form, how far it goes; the run-time
   computation from the measured signals to the command, with every missing link.
2. **Section outline.** The subsections in order; for each the question it
   answers, what it produces, what it takes from earlier ones, and whether its
   construct is new or borrowed. Settle which one to three designs are explained
   and which parts are only stated. The author confirms it; when the author is not
   available, go on and list the choices made.
3. **Subsection and paragraph outline.** The opening, the steps to the law or the
   result, the equations in order with what is said before and after each. A
   paragraph makes one point.
4. **Write** paragraph by paragraph from the card of the same function
   ([../SKILL.md](../SKILL.md), step 3).

## Check before delivery

1. **As a peer who has only the page.** For each key design say what it is for,
   how the formula does it, why this form and how far it goes, and point to the
   sentence for each. Follow the computation once from the measured signals to
   the command.
2. **Words against equations.** Take every sentence that says what a term, law or
   theorem does, and find the equation or proof step that shows it. Sentences
   about the same design in the opening, after the equation, after the theorem
   and in the contributions agree.
3. **Conditions.** Every assumption used by the theorem is stated, and none of
   them removes what the design was introduced to handle.
4. **Length.** Count the words. Set the count beside the range for this kind of Method
   and the closest paper of the journal. When the draft is well above, look for
   what the table above keeps short, for a role told twice and for scope repeated in
   several places, and remove those first; the answers to the four questions stay.
5. **Against the exemplars.** Set the draft beside the closest card: how deep each
   design goes, how the need arises, how much is said between equations. Then
   polish with [../expression.md](../expression.md).

## Sources

Confirmed exemplars P03, P05, P17, T02, R13, L03, C01, K16, Fuzzy2023, P11 are
cited in the cards. Others: G01 composite learning impedance control (RA-L 2024);
G02 spatial iterative learning (TCYB 2022); G03 force, impedance and trajectory
learning (T-RO 2018); G04 DTW-ILC polishing (TCST 2024); G05 event-triggered
neural impedance control (TNNLS 2024); G06 fuzzy neural control with impedance
learning (TNNLS 2018); G07 finite-time force tracking (TIE 2024); G08 force
observer and motion adaptation (TCYB 2025); G09 haptic identification (TSMC
2017); G10 optimal variable impedance (RA-L 2022); G11 singular perturbation
synthesis (TIE 2025); AER aerial sliding (RA-L 2022); APE finite-time parameter
estimation (TIE 2018); EIS subgoal planning (TASE 2025); ESO extended state
observer (TIE 2017); HQP obstacle avoidance of mobile manipulators; ILCW
whole-arm manipulation.
