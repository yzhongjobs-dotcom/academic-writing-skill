# Method

The Method presents the algorithm and its theory. This guide rests on the whole
Method of 20 papers: P03, P05, P17, T02, R13, L03, C01, K16, Fuzzy2023
(confirmed exemplars) and G01–G11 (sources at the end). A count ("7 papers",
"10/20") is of the papers that show the pattern; a pattern seen in one paper only
is not a pattern. The complete skeletons with page-verified quotations are in
`../../../优化交接_20261210/逻辑骨架/<code>_*.md`.

## What the Method holds

- The algorithm and its theory. Engineering measures such as clipping, mirror
  descent or prior-mean settings go to the experimental setup when they are
  needed at all.
- The core construct is carried to the formulas that compute with it (for a
  learner fed with designed data, its posterior and the statistics the new data
  enter, as in M13), not stopped at an abstract conditional expectation. An
  inherited, non-core module gets only its maintenance action and the formula
  the text needs; quantities defined in the appendix are not expanded again.
- Propositions and lemmas carry core guarantees. A special-case relation, a
  property of a design detail or a known property of a borrowed module takes at
  most one sentence.

## Three outlines

Write three outlines in Chinese, from the section down to the paragraph. The
author confirms the section outline; the subsection and paragraph outlines are
self-reviewed and carried through to English.

1. **Section outline.** The subsections in order; for each, the one question
   it answers, the quantity it produces and which earlier quantity it needs
   (LS04). Mark each construct as new or borrowed, and state where the theorem,
   the proofs and the remarks go (LS08).
2. **Subsection outline.** For each subsection: how it opens (LS10, M03,
   M12), the steps from what is given to the update law or result,
   the equations in order, and for each equation what is said before it and
   after it (LS06, LS07).
3. **Paragraph outline.** For each paragraph: the core point the reader should
   accept after reading it, then its sentences in order, each with what it adds
   toward that point and what it takes up from the sentence before; the level it
   goes down to, and the equations it contains.

Each paragraph's sentences are carried by what they say, not by a sentence of
their own per step: a step that explains why a construct works is usually
carried by the verb of the construction sentence and by its equation (C01 s7,
M13, K04).

## LS04｜Order of the Method section

**Common logic.** Subsections follow the algorithm's dependency: a
quantity is defined before the subsection that uses it. The usual chain is
model → the data or inputs the method uses → what is computed from them → the
update or control law → maintenance of a persistent model → analysis (T02,
P05, P17, R13, G02, G03, G08, C01, P03, G04). M14 shows this chain inside one
learning subsection.

**Variants, each with its reason:**
- **Premise order instead of signal order:** an analysis that assumes the
  inner loop tracks well writes the inner loop first even though the outer
  loop produces its command (G07, G09).
- **Architecture order:** outer loop, whose output is the inner loop's
  reference, then the inner loop (L03, P03: reference generation before the
  dynamics it does not need).
- **Baseline then modification:** the continuous or ideal law and its closed
  loop, then the new law written as a replacement (G05 ANIC → ETANIC, G06
  model-based → fuzzy NN, P03).
- **Weak case then strong case:** the second subsection states what it shares
  with the first and develops only the increment (G06 output → full-state
  constraints).
- **Control law before estimator:** adaptive control may use the estimate in
  the control law before its update law is given; a roadmap sentence at the
  head of the section then announces the order (G01, G08 placeholders).
- **A shared tool first:** an operator used by two later subsections is
  defined once, in the first subsection (G04 fDTW, G08 space transformation).

**Borrowed material is separated by position.** Borrowed models,
approximators, lemmas and analysis tools go to a preliminaries subsection or
to the problem formulation, so the Method holds what is new (P05 II-C,
Fuzzy2023 II-B, G04 II-A, G05 II-B, G06 II-C; L03 opens each section with a
"Preliminary" subsection). A borrowed module still appears down to the
formula the method computes with when the method or the theorem depends on
it (G08 RLS, G07 DOB, P05 command filter).

## LS05｜Problem formulation that fixes the skeleton

**Common logic (7 papers).** The last part of the problem formulation states
what the Method must deliver, so each Method subsection answers one stated
requirement and none of them needs its own motivation paragraph:
- the properties the controller must satisfy (C01: passive, moves along f,
  tunable impedance; G08: three requirements matching the three
  contributions);
- the open part of a borrowed framework (G10: feasibility of the CLF-based
  optimization);
- the time schedule of the method (G09: learn the model in the first trial,
  identify from the second);
- a design choice derived from a short analysis (G07: steady-state error →
  k = 0, which exposes the unknown the outer loop must compensate);
- the controller skeleton with the estimates as placeholders (G08);
- the key insight from which every later construct takes its reason (R13:
  "different energy functions V(x) will lead to totally different qualities of
  the learned ADS", p.4; T02: the force-tracking problem restated as learning
  an impedance policy).

## LS06｜How a new construct is introduced

**Common logic (all 20).** The need for a construct appears in the derivation
just before it, not in a separate paragraph of advantages. Five routes occur;
choose the one that matches how the need actually arises in the author's
derivation:

| Route | Steps | Papers |
|---|---|---|
| (a) Exposed term | Write the existing analysis or model in the paper's own notation and point at the term it cannot handle; the construct removes or uses that term. | K16 (stiffness-derivative term), G11 (coupling term), C01 III-C (the term that must cancel), R13 II |
| (b) Baseline → obstacle → replacement | Give the simplest, continuous or ideal version; one sentence on why it is not enough or not realizable; the new version written as a change of the baseline. | G05, G06, P03, G01, G04 (simple law → force reliability → weighted law), C01 III-A–B |
| (c) Unavailable quantity | A quantity the design needs is unmeasurable or unknown; a tool or an idea from another setting produces it. | L03 (environment gradient → betterment), G07 (unknown term → DOB), G08 (acceleration → spatial filtering), P05 III-B, P17 III-A |
| (d) Isolate, then learn | Design the structure so that the error depends on one unknown; if it were known the task is solved; it is unknown but has a property (periodic, invariant); learn it through that property. | G02, G03, L03 IV-B ("we need to find something inherently invariant", p.5) |
| (e) Insight → augmentation | A property wider than expected (a margin, a free direction) is stated; the construct exploits it. | C01 ("This dissipated energy provides in a sense a passivity margin"; M05), G03 II-C (human experiments) |

In every route the construct is then described by what it is and does, and
the reason is the sentence right before its equation. A construct that is
new relative to the paper's own baseline, rather than to the literature,
takes route (b) inside the subsection (G05, G06).

## LS07｜Before and after an equation; how far down each part goes

**Before a key equation:** one sentence of purpose, or the baseline
being modified, or the obstacle that forces it. Nothing else.

**After it:** the identity of each new symbol, the condition on its
parameters, and at most one design reason, kept next to the equation (G01,
G02, G04 "the engineering meaning of the new parameter"). A reason that needs
more than one sentence, a comparison with an assumption, or an implementation
note becomes a Remark next to the equation (G02 Remarks 1–4, P05 Remarks 3–5,
T02 Remark 1, M14).

**Level of detail:**
- The core construct is written down to the formula the code computes: the
  data it uses, the prediction or error formed from them, and the update
  (P05 (44)–(48), T02 (13)–(22), G01 (11)–(17), R13 propositions). An
  abstract form alone is too shallow.
- A borrowed module is written to the formula the method uses, with its
  citation and one sentence on why it was chosen (G04 "the DTW-based GMM
  method [20] is introduced", p.3; G09 "According to [11], let us define",
  p.7), never with an account of its own limitations.
- A non-core maintenance step (pruning, window, threshold) gets the action
  and its formula, without the reasoning that led to it.
- Left out of the Method: parameter values (to the experiments), gain-tuning
  rules (to a Remark or the experiments: Fuzzy2023 Remark 3), detection and
  numerical-solution details, and derivations needed only by the proof (to
  the appendix; G08 places a secondary weight law in the appendix with a
  forward reference).
- When an estimate feeds a later design, the Method says where it goes, by its
  symbol in the later equation or by a forward reference at the point of use
  (G08 placeholders, G09 "They both will be designed latter").

## LS08｜Theory, properties and remarks

**Placement.** The theorem comes right after the construct it covers:
either one theorem after the last update law (P05, G01, G02, G03, G08, T02) or
one per design subsection (G06, P03, C01). A long proof goes to the appendix
(K16, L03, G03, G07, G08, P03); a short one stays (P05, G01, G02, R13).
Analysis tools and borrowed lemmas are stated before the design, in the
preliminaries, in general notation, so that they use no quantity the design
defines later (L03 III-A); a lemma about the design's own quantities follows
their definition.

**After a theorem:** one sentence or a short subsection on what the result
means, special cases, and what it does not guarantee (K16 scalar examples,
G03 III "parameters converge only under PE", G01 III-C per mode).

**Remarks** carry design reasons, assumption comparisons and implementation
notes (P05, G02, T02, R13). The principle-level comparison with the closest
work sits either next to the assumption it concerns (G02 Remark 2) or after
the proof, because its evidence is a term of the proof (P05 Remark 6,
Fuzzy2023 Remark 2). Limitations go to the discussion or conclusion (K16,
G10, G04).

**Strength matches contribution type.** A new learning law or condition gets
a formal theorem or proposition; a system that integrates known modules
reuses the cited proof and states the result in prose (P17 "We follow the
stability analysis in [24]", p.6; G04).

## LS09｜A theoretical condition written as a chain

For a paper whose core is a condition: condition → a construction that
satisfies it → the computable formula obtained by plugging it in. Each step
opens with why the previous one is not yet usable (G10 Proposition 1 →
Proposition 2 → Theorem 1; K16 Theorem 1 → choice of α that satisfies part of
it → an offline eigenvalue check; R13 Propositions 1–7 assembled by a theorem
whose proof is one line). A borrowed theorem is not re-proved: the system is
brought into its form, and its premises become the sub-goals of the design
(G11 Tikhonov theorem → fast and slow controllers).

## LS10｜How a Method subsection opens

Decided with the author on 2026-12-10 from the 20 papers (the author's requirement on subsection openings):

| Kind of subsection | Opening | Papers |
|---|---|---|
| Introduces a core construct that is new relative to existing methods | Existing method class → limit as a mechanism → purpose → design. At the subsection's start in 7 papers (P03 III, K16 III, L03 IV-B, G04 III-C, G08 III-B, G10 II, R13 II); right before the construct, after a baseline, in 4 (G05, G06, G01, P17). Shorter routes: an unknown left over → its remedy (P05 III-B, G07, T02); a task need or observation → purpose → design (P17 IV, G03 II-C, K16 III-A). | 11/20 use the full chain, always at this kind of subsection, once or twice per paper (G08 and L03 twice, one for each new design) |
| Continues a derivation, adds the next construct, rewrites a model | From the previous result or its dependency (K16 III-B, G08 III-C, G02 III-B, C01 III-D); a shortfall of the previous construct leads to the next one (C01 III-B, M07) | all 20 |
| Presents a borrowed module, model or preliminaries | A definition, with at most one sentence on why the module is chosen, never its limits (G04 II-A, Fuzzy2023, G09 IV-B) | all 20 |
| States or analyses a theorem | The theorem directly, or from the result it builds on (M12); the principle-level comparison with the closest work may follow the proof (P05 Remark 6, Fuzzy2023 Remark 2) | all 20 |

Three papers (Fuzzy2023, G02, G09) keep all motivation in the Introduction and
open every Method subsection with a definition or roadmap.

## Sources of the logic study

| Code | Paper | Venue |
|---|---|---|
| G01 | Composite Learning Variable Impedance Robot Control With Stability and Passivity Guarantees | RA-L 2024 |
| G02 | Spatial Iterative Learning Control for Robotic Path Learning (Yang et al.) | TCYB 52(7), 2022 |
| G03 | Force, Impedance, and Trajectory Learning for Contact Tooling and Haptic Identification | T-RO 34, 2018 |
| G04 | Human–Robot Interactive Skill Learning and Correction for Polishing Based on DTW-ILC | TCST 2024 |
| G05 | Event-Triggered Adaptive Neural Impedance Control of Robotic Systems | TNNLS 2024 |
| G06 | Adaptive Fuzzy Neural Network Control for a Constrained Robot Using Impedance Learning | TNNLS 2018 |
| G07 | Neural Learning-Based Adaptive Force Tracking Control for Robots With Finite-Time Prescribed Performance Under Varying Environments | TIE 2024 |
| G08 | Force Observer-Based Motion Adaptation and Adaptive Neural Control for Robots in Contact With Unknown Environments | TCYB 2025 |
| G09 | Haptic Identification by ELM-Controlled Uncertain Manipulator | TSMC 2017 |
| G10 | An Optimal Variable Impedance Control With Consideration of the Stability | RA-L 2022 |
| G11 | Modern Compliant Robot Control: Exploring Benefits From Singular Perturbation Synthesis | TIE 2025 |

The confirmed exemplars (P03, P05, P17, T02, R13, L03, C01, K16, Fuzzy2023)
are cited as in the Method, contribution and abstract card files.
