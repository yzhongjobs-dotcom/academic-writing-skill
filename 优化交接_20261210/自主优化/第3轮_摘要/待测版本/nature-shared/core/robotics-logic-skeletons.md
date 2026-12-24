# Robotics paper logic: outlines before prose

Read this file first when a robotics or control paper drafts its Abstract,
contribution list or Method. It covers logic only: what each part says and
leaves out, in what order, how far down each part goes, and what supports each
claim. Sentence patterns and word choice come later, from
[robotics-method-examples.md](robotics-method-examples.md),
[robotics-contribution-examples.md](robotics-contribution-examples.md) and the
A cards of [robotics-writing-examples.md](robotics-writing-examples.md), once
the outline has passed LS01.

Each pattern below was found at the same position in several papers. A count
("7 papers", "10/20") is of the papers in the logic study that show it; a variant is listed with
the papers that use it and the condition under which it is the better choice.
A pattern seen in one paper only is not a pattern. The study read the
Abstract, contributions and whole Method of 20 papers: P03, P05, P17, T02,
R13, L03, C01, K16, Fuzzy2023 (confirmed exemplars) and G01–G11 (sources at
the end); LS02 rests on a wider reading of 60 abstracts. Each paper's full logic skeleton, with page-verified quotes, is in
`../../../优化交接_20261210/逻辑骨架/<code>_*.md`. PDF pages count from the
first page of the file.

## LS01｜The outline workflow

Write three outlines in Chinese, from the section down to the paragraph. The
author confirms two things: the core contribution (what is new, against the
closest work, on which principle) and the section outline. The subsection and
paragraph outlines are self-reviewed and carried through to English without
waiting; a scientific question the material cannot settle is still raised.

1. **Section outline.** The subsections in order; for each, the one question
   it answers, the quantity it produces and which earlier quantity it needs
   (LS04). Mark each construct as new or borrowed, and state where the theorem,
   the proofs and the remarks go (LS08).
2. **Subsection outline.** For each subsection: how it opens (LS10, M03,
   M12, requirement 11), the steps from what is given to the update law or result,
   the equations in order, and for each equation what is said before it and
   after it (LS06, LS07).
3. **Paragraph outline.** For each paragraph: the core point the reader should
   accept after reading it, then its sentences in order, each with what it adds
   toward that point and what it takes up from the sentence before; the level it
   goes down to, and the equations it contains.

**Self-review of an outline.** Read it as a critical expert who sees it for the
first time. At each step, ask what this reader would ask next and whether the
next step answers it; whether the paragraph still makes its point without the
step; and whether the design has become the natural answer by the time it
appears. Rework the steps until the argument persuades, then write.

Every step of every outline carries two tags:
- **Evidence:** where the claim comes from — 代码 (file or function), 证明
  (lemma, theorem or appendix step), 实验 (figure, table or number), or 文献
  (a cited source for a borrowed module). A step with no evidence is either
  removed or raised with the author as an open question; it is not written as
  a claim. A reason or consequence that follows from the material is derived and
  written into the outline; what the material cannot settle becomes a question.
- **Reference:** the pattern of this file and the exemplar paper and position
  it follows (for example "LS05(b), G05 III-B"). When the outline departs from
  the common pattern, it names the variant and the paper that uses it.

An outline item states content, not wording: "说明固定学习率为何难兼顾效率与
稳定（机理：…）" rather than an English sentence. Material the author provides
that the paper should not carry (parameter values, code-level tricks, tuning
history) is listed under "不写" with where it goes instead (experiments,
Remark, appendix, or nowhere).

## LS02｜Abstract

The proposed method is the subject of the abstract. The reader learns what is
proposed, why it is needed, which idea makes it work, what property or ability it
therefore has, and what shows this. A good abstract lets an expert say "it achieves this by
that" after one reading, and makes the expert want to see how.

This pattern comes from a sentence-by-sentence reading of 60 abstracts: 37
co-authored by Yiming Jiang, Chenguang Yang or Yanan Li, and 23 by others. The
record and the counts are in `../../../优化交接_20261210/范文精读/摘要/`.

**Parts, in order**

| Part | What it says | How much |
|---|---|---|
| Opening | The method, for which object and task, under which difficulty; or first the problem that calls for it | 27 open with the method; 33 open with the problem, and 30 of these reach the method after one to three sentences |
| Difference | The difference that the core design makes: what in the existing way of working causes the difficulty, and what this method does instead | After a method opening, 21 of 27 have no such sentence and 6 have one |
| Method | One sentence for each design: what is designed, and what it does or guarantees | The body, about three sentences |
| Guarantee | The name of the property that is proved | One sentence (16 papers), a clause of a design sentence, or nothing when the theory is not a contribution |
| Evidence | Platform or task, and the one conclusion that supports the core claim | One sentence in 44 papers, two in 10; the closing evidence sentence of the 37 has a median of 19 words |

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
- The core design, usually one, also gives its **key idea**: which information
  it uses, or what it changes in the structure of the problem (P05, "an
  integration of the historic data of NN regression such that information of the
  estimate error can be utilized to improve the convergence"). Of the 25 abstracts that state a key
  idea, 21 also state an advantage; of the 11 that stop at roles, 5 do. The key
  idea is what makes the novelty visible.
- The **guarantee** and the **evidence** are told as conclusions: the property by
  its name ("semiglobally uniformly ultimately bounded", "practical fixed-time
  convergence"), the experiments by what they establish about the core claim. A
  condition enters when it is itself the advance, as in G01, "under interval
  excitation that is much weaker than persistent excitation".

Equations, update steps, derivations, parameters, the assumptions of a theorem
and the details of the trials stay in the later sections.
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

One main advantage carries the abstract: the one that the key idea of the core
design produces. It is stated with that design, the opening may announce it, and
the evidence confirms it. What a supporting design achieves is told as its role or
property in its own sentence. The comparison is with a class of
methods ("conventional", "existing"), and when one sentence covers several
classes the stated difference holds for each.

**Why this method.** The difficulty on the page is the one that the key idea of
the core design answers, and it leads to this design rather than to its general
class. It takes one sentence or less, in one of three places: the difficulty named
in the opening; the difference, which gives the cause in the existing way of
working and what the new method does about it (G08, "Compared with the trajectory
iteration algorithm based on time domain, which requires maintaining a fixed
motion speed for each iteration, the proposed method can remove this
limitation"); or, after a problem opening, the problem itself (R13, where
the accuracy lost to the stability guarantee is what the learned certificate
recovers). When a paper differs from existing work in several ways, the abstract
uses the difference its core design makes. The reason is complete when a reader
who knows the other routes sees why they do not serve.

**What links the sentences.** Each design answers a need that is already on the
page: the task, the difficulty, or what the previous design leaves open (G10,
"To ensure the stability, a minimal complementary input is designed"; P17, the
controller tracks the trajectories that the motion model generates). After a
method opening, the second sentence is already a design or the difference (22 of
27). The core design comes as early as it can be understood (P05, P09), and the
other designs follow the order in which each uses the result of the one before
(P17, G10). With the needs visible, a list of modules becomes an argument.

**Writing the outline.** The amount of content is decided here, before any
English.
1. State the core claim in one sentence: the difficulty, what is proposed, its key
   idea and its main advantage. Difficulty and key idea fit each other as question
   and answer.
2. Mark each part of the method as borrowed, own or core, which sets its depth.
3. Lay out about seven sentences: the opening; the reason, where the opening does
   not already give it; the core design in one or two;
   each other design the claim depends on in one, with a borrowed tool as a clause
   of the design that uses it; the guarantee; the evidence. When the material asks
   for more, keep what the core claim depends on and leave the rest to the
   contribution list.
4. For each sentence, give its function, the need or object it takes up, the
   evidence behind it, and the A09 sentence with the same function that it will
   follow.

**Length.** Seven sentences of ordinary length give 150–180 words, where most of
the 60 abstracts lie (median 154, middle half 135–174); 200 words, or the
journal's limit, is the upper bound.

**Variant.** A paper whose contribution is a condition or an analysis spends
most of the abstract on the problem chain and gives the method in one sentence
with its distinguishing property (K16: five problem sentences, one
"state-independent stability constraint", p.1).

## LS03｜Contributions

**Common logic.** The introduction states the limitation of each class of
prior work at the level of its mechanism or assumption, and the
contributions answer those limitations one to one (P03, P05, T02, G10, G07,
Fuzzy2023, R13: 7 papers with an explicit list; G01, G02, G03, G09, K16, L03,
P17 give the same mapping in the last introduction paragraphs). Each class the
introduction criticizes is therefore answered by a contribution, and a class
that no contribution answers is presented as background.

Each contribution carries:
- **What is new**, named by what the construct is and does (the level of the
  abstract plus the operation: "a simple constraint is introduced into the GMM
  optimization step", G10 p.2).
- **Against whom, on principle**: what the closest methods assume, require or
  cannot handle, and what this design removes or adds (G08 "Unlike
  time-dependent trajectory IL methods [22], [23]", p.2; P05 tracking-error
  versus weight convergence; Fuzzy2023 "the assumption that the weight
  estimation is bounded … can be relaxed", p.2). A borrowed tool is
  "introduced" or "employed"; the novelty is placed on how it is used (P05
  contribution 3, P03 BLF, C01 energy tank, G10 Remark 2). The difference is
  stated against the closest work, so a property that the borrowed tool already
  has is credited to the tool.
- **Evidence of the matching type**: a "guarantee" or "ensures" claim has a
  theorem; an "improves" or "faster" claim has a comparison against the
  criticized class (G02 against time-based ILC, G08 against [22], [23], K16
  against the tank of [8]); an efficiency claim has timing (G08 1.73 s versus
  2.11 s). When the method only has a cost decrease or simulation, the
  contribution says so ("in the sense that a defined cost function is
  minimized", L03 p.1).

**Division with the abstract.** The abstract says what the method is and
does; the contribution list adds against whom, the operation that makes it
new, and the theory that backs it. Neither repeats the other's sentences.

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

Decided with the author on 2026-12-10 from the 20 papers (requirement 11):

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
