# Robotics Method section: organization and expression

Use with [robotics-paper-workflow.md](robotics-paper-workflow.md) when writing
or revising a Method section, its appendix or its algorithm box in a robotics
or control paper. The exemplar sentences below are quoted from the exemplar
library (codes as in the top-researcher paper profiles and this skill's
P01–P19 analyses). They show decisions and sentence patterns; the scientific
content must always be the author's own.

## 1. Section organization

- **Section opening.** State in one sentence what the section develops, and
  point to the framework figure. Keep an original opening of this form.
  L09: "In this section, an NN-based adaptive controller with dynamic learning
  framework will be introduced."
- **Borrowed methods.** Introduce a borrowed method in the problem-formulation
  section and end it with its equation; the Method section starts from that
  equation. L04: "The adaptive optimal control proposed in Jiang and Jiang
  (2012) is briefly introduced in this subsection, of which the results will be
  used for the development of the impedance adaptation."
- **Order within a subsection.** Follow the algorithm: the model, then what the
  prediction or design is conditioned on, then the law that uses it, then
  maintenance or implementation. Define every construct before it is used.
- **One logic per subsection.** Read the whole subsection before revising one
  paragraph. A paragraph that restates the previous one, or a sentence that
  patches a gap left elsewhere, means the subsection order is wrong.

## 2. Subsection opening (motivation)

- **Length and logic.** Use 50–80 words in three or four sentences:
  1. what existing methods provide;
  2. the problem, with its cause and its consequence;
  3. the proposed design that removes the problem: the new method, one core
     verb that states how it removes the cause (embed, integrate, augment),
     the mechanism as its object, and the named concept through which it does
     so. Do not unfold the design's components or dimensions here.
- **Exemplars:**
  - P03: "Various
    approaches have been proposed for estimating the stiffness of robot
    actuators [13]–[16]. However, these approaches cannot be applied to
    human–robot cooperation due to ignoring the estimation of human intention."
  - ESO paper: "In this section, motivated by the adaptive sliding mode
    observer [41] and the ESO [32], we design an adaptive MIMO-ESO."
  - P17: "In practice, robot manipulators have to interact with various
    payloads. To account for the influence of the unknown payload on the
    manipulator dynamics, an NN-based controller is designed to track the
    reference trajectory generated from the motion model in joint space."
  - L10: "When the robot performs a repetitive task, the environment has
    spatial periodicity, thus, the disturbance can be considered as a function
    of the position as discussed in [26]."
- **Rules:**
  - Make a class of methods the subject, spelled out in full, with citations,
    rather than singling out one paper.
  - State the problem through its mechanism: a fact of the task or data,
    what it makes happen, and the consequence (property, then process, then
    effect). The consequence is an observable behavior of learning or of the
    system in plain words (for example, oscillation or slower convergence),
    not a degree adverb such as "excessively" and not an analysis quantity the
    paper does not define (such as an "effective gain"). A statement of what the prior method lacks ("ignores",
    "does not account for", "depends only on") is not a mechanism. Link the
    cause and the remedy through the same object: the design sentence names
    the phenomenon it removes. Do not judge the other work or exaggerate its
    failure.
  - Use "inspired by" or "motivated by" only when the design actually derives
    from that work.
  - State the motivation once. The Introduction says why the problem matters;
    the subsection opening says what the design must achieve.

## 3. Introducing the core construct

- **Skeleton.** The paragraph has four moves:
  1. the idea itself, in one sentence: which mechanism of the base method is
     given to or embedded in the tool, and through which named construct. A
     property of the borrowed tool may appear only as a means (a prepositional
     phrase), never as a "Since/Because + tool property" preamble followed by
     "X is constructed as Y";
  2. the construction, with the mechanism as subject and a verb such as
     augment, introduce or exploit;
  3. the defining equation with a short where clause;
  4. at most one sentence on what the construct brings, unless the subsection
     opening already says it.
- **Exemplars:**
  - C01: "This fact can be exploited by augmenting the state vector with a
    virtual state that is capable of storing energy that would otherwise be
    lost in dissipation."
  - R13: "This issue can be solved by introducing a determined input–output
    pair (0, 0) into the demonstration set, and we denote the novel
    demonstration set as D̄." This pattern suits adding a single element. For
    a construct with several parts it tends to read as low-level narration;
    prefer the C01 pattern with a concept name.
- **Novelty.** Present the construct as following from the insight, so that the
  reader sees why it is needed and why it works. A borrowed tool appears as the
  means inside the construction sentence. Do not first describe how the tool is
  used originally and then how it is extended. Even when the tool is not the
  author's, the way it is used is the contribution and must read as natural.
- **Roles of the parts.** First place all parts in one conceptual frame in one
  sentence (what they achieve together). Add at most one more sentence on the
  individual parts if needed; do not give each part its own sentence. The
  roles must match the problem and the remedy stated in the subsection
  opening: a part must not be described in the same words as the mechanism
  that causes the problem; if a part is where the problem arises, say how the
  whole construct removes it. The where clause gives only identity and size;
  do not append roles to the end of a where clause.
- **Opening with the prediction or law.** When the core paragraph must open
  with the prediction or the law, that first sentence still names the
  base-method mechanism the construct embeds. A sentence stating only what a
  quantity is conditioned on, with the construct's name as the only new
  element, fails the novelty test.
- **Keep the insight.** Removing a derivation-style preamble does not remove its
  insight. Move the insight into the main clause, with the mechanism or
  construct as subject and a verb that states what it does.
- **Novelty test.** An expert who reads only the first sentence of the
  paragraph must be able to tell what is new. Otherwise rewrite that sentence.
- **Accuracy of the insight.** Every clause of the insight must be true of the
  method as implemented. Check which part of the construct each property comes
  from before attributing it (for example, which component carries
  which kind of information).

## 4. Equations and symbols

- **Before each equation.** One sentence states its purpose or role. R13:
  "Given a demonstration set D, we present the following neural energy
  function to capture demonstration preferences:"
- **Where clauses.** Give each symbol's identity and dimension, not its role. A
  nonstandard symbol may get what it is, its value and why, in one clause. Data
  from a previous trial are identified, not justified. T02: "where νp−1(t) is
  the regression vector containing the signals recorded during the previous
  trial."
- **Reasons.** A design reason, when needed, is one Because or Since clause with
  a citation. L03: "Because arbitrary selection of Md(t) may cause instability
  [42], it is fixed to equal to the apparent inertia and only Cd(t) and Gd(t)
  are updated during the interaction."
- **Derivations.** Write "Based on (10) and (11), the update law in (8)
  becomes" or "Substituting (11) into (10), we obtain". Put constants in the
  where clause, not in the lead-in sentence.
- **Referring to equations.** Write "(15)" or "the update in (15)", not
  "Equation (15)" or "the term in parentheses". Define a symbol for any
  quantity that has a meaning.
- **Revising text.** Do not change equations unless the method changed. Before
  deleting an existing symbol definition, check that the symbol is defined
  elsewhere before its use.

## 5. What to leave out

- Rationale for design details (for example, why a window or block is
  one-sided). Omit it, or fold it into an existing purpose clause.
- Engineering measures such as clipping, gain values and implementation
  tricks. They belong in the experimental setup or nowhere. A heuristic that
  matters must be turned into a principled formulation, of which the
  implementation is a special case.
- Verbal explanations of parameter roles already clear from the equation and
  where clause; restatements of an equation; "not … but …" and "rather than"
  contrasts.
- Trivial consequences, such as a size that does not grow with the number of
  observations. Move them to the complexity analysis.
- Propositions or lemmas, except core guarantees used later. Do not state a
  proposition for a special-case relation, a design detail or a known property
  of a borrowed module; state a special case in one sentence if it is needed.
- Weaknesses that invite further questions. State a limitation only as a
  property of the method itself, and only where it is needed.

## 6. Results, complexity and appendix

- **Formal results.** State them in the main text and put the proofs in the
  appendix. L03: "Proof: See Appendix B." Follow a result with at most one
  sentence on what it means. Claim only the strength the proof supports, with
  its conditions.
- **Complexity.** Give one sentence with the order in parentheses and put the
  derivation in the appendix. T03: "with significantly lower complexity (i.e.,
  O(ndr2))". A trade-off sentence names the benefit, the cost and the true
  cause of the cost.
- **Appendix.** Use a single unnumbered APPENDIX when there is only one, with
  italic run-in labels such as "Proof of Lemma 1:". Follow the order of the main
  text. Open each part with one sentence on what it shows. Analyze the final
  law of the method, not an intermediate version.

## 7. Algorithm box

Each step corresponds to an equation or construct in the main text and uses
the same names. The box includes the paper's new steps, because reviewers use
it to judge what is new.
