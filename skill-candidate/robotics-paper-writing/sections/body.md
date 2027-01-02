# Body sections: whole manuscript, Related Work, paragraphs and sentences

Read once for any body part of a robotics or control paper (Introduction,
Method, Experiments, Related Work, conclusion) and for whole-manuscript
reasoning. The examples below show decisions under particular technical
conditions; none is a required sentence pattern. Concrete English comes from
`../examples/body.md`, and for the Introduction from `../examples/introduction.md`.
PDF page numbers count from the first PDF page; they record where a point was
observed and need not be opened while writing.

## Evidence and manuscript prose

- Distinguish an author-supported study limitation from missing information in
  the task input. An omitted test, result, or proof detail does not establish
  that the study did not perform it. State a scientific limitation only when
  author evidence supports it; otherwise bound the claim to the evidence given
  and request the missing information in author notes outside the manuscript.
- Keep descriptions of supplied materials, drafting uncertainty, requests for
  author confirmation, and submission-readiness advice outside manuscript prose,
  in notes outside the manuscript. The prose should state the scientific
  problem, design, evidence, and supported scope. Retain necessary technical
  conditions and local evidence/citation placeholders.

## Whole manuscript

A reader meets the core of the paper several times. In good papers every meeting
says the same thing at a different depth: the Introduction gives the difficulty
and its consequence, the Method the mechanism that answers it, the theorem the
exact condition, the experiment the phenomenon this mechanism predicts, and the
Conclusion the ability gained. In P06, too much stiffness makes the robot jam
and a uniform reduction makes it stop before an obstacle; the Method adapts the
stiffness by direction for this reason, and the ablation without it stops at the
first obstacle. The contributions and the Method subsections follow the same
order of tasks (P11, CL-VIC, AFTAC); the experiments follow it too, or the order
of their own questions when one experiment tests several designs together.

Parts written one at a time lose this correspondence, although each reads well
alone. The pass below restores it on the complete text. It replaces the drafting
steps of `SKILL.md`: it changes what breaks the correspondence and leaves a
passage that is right as it stands.

**1. Read from the Abstract to the Conclusion without editing.** Write one
sentence on what the core design is, what it gives and what shows it, first from
the Abstract and Conclusion alone, then from the Method and Experiments alone.
The two sentences should be the same. If they differ, settle which core the
design and the evidence support before touching any detail.

**2. Lay the paper out in five lists.** Each entry has its position in the text
and its source, which is an equation, a theorem, a table or the raw data, never
another sentence of the paper: sentences that agree with one another can all be
wider than the data.

| List | What to collect | When it holds |
|---|---|---|
| Claims | Every claim of the Abstract, the contributions and the Conclusion, with the design that realizes it and the theorem, figure or table that shows it | No cell is empty, and the evidence tests this claim. A claim without evidence is supplied from the author's material, stated as a property of the design, or removed. The effect of one component is claimed from a comparison that changes only this component (P05, P17 and CL-VIC each include one); when two were changed together, the effect belongs to both |
| Numbers | Every value and every "smaller", "faster" or "more accurate", above all in the Abstract, the section summaries and the Conclusion | Recomputed from the table: value, metric, phase or time interval, task and subjects, comparator, simulation or robot. The sentence names the scope over which the number was computed. AFTAC gives its force error with the interval, the surfaces, the metric and the compared controller |
| Conditions | Every guarantee, with what converges, to what, and under which conditions | One standard statement is taken from the theorem. Other places may shorten it, and none is stronger. A condition without which the reader would misjudge the claim stays with it, in half a clause. An experiment agrees with a guarantee; it does not prove one |
| Names | The core design, its modules, the compared variants and the main quantities, in the title, text, headings, captions, legends and tables; symbols and abbreviations | One object has one name. A second name is replaced, or explained where it first appears |
| Repetition | Whatever is told in more than one part | Each occurrence does its own work. The Introduction explains the problem and the limits of earlier work; each part of the Method opens with the difficulty of its own step, in one to three sentences, without the literature. Results are reported in the Experiments, whose summary answers the questions the section set out; the Conclusion keeps the one or two that carry the claim. A limitation is explained where it arises, and the Conclusion takes those that matter to a user of the method and lets the future work grow from them; a paper without such a limitation ends with its evidence |

**3. Correct toward the source.** The equation, the theorem and the table decide,
and the text follows them in all its positions at once. An equation keeps its
content; a symbol that stands for two things is renamed everywhere. When the
source itself looks doubtful, or evidence is missing, the author is asked
outside the manuscript.

**4. Read again from the beginning, as a reader who has not seen the lists.**
A section takes up what the previous one established or left open: P18 names the
conservatism of its vertical-thrust test and builds the next section on it. The
order of proof, simulation and robot experiment is free as long as each says what
it establishes; P09 places the simulation before the proof. The pass ends when
the five lists hold and this reading raises nothing new. The paper is then about
as long as before, since what is added to be exact is paid for by what was
repeated.

Report the changes grouped by list, with position, original and revision.

## Introduction and Related Work

- The Introduction is written by [introduction.md](introduction.md); what it says
  about finding the difference from the closest work also holds for an
  independent Related Work section.
- In Related Work, choose a comparison axis that matters to the present decision:
  measured signal, controlled object, interaction partner, contact or terrain
  condition, guarantee, or generalization regime. A group of paragraphs with
  one comparison task establishes prior capability, its conditions and what
  remains open for this study; each paragraph supplies its own part.
- P11 pp.2–3 §I.A–C treats human–robot and robot–environment control in
  separate paragraph groups, then shows why their goals conflict when both
  interactions occur. P12 pp.1–3 §I distinguishes time-driven N-ADS from
  state-driven ADS, then compares stability and flexibility conditions. P18
  pp.1–4 §I.A–B groups models and criteria by assumptions before explaining
  why a leg-and-thruster robot needs a different test. P01 pp.1–2 §I moves
  from motion-only teaching to stiffness transfer and then generalization.
- Related Work closes by connecting the open condition to the design and
  evaluation that address it, as a paragraph or a list by the paper and venue.
  A separate Related Work section is optional: P19 §II uses one, whereas P11
  places two literature lines inside §I.

## Paragraphs and consecutive sentences

- Give a paragraph one recognizable governing question or technical object.
  It may need purpose, input, operation, result, comparison, and qualification
  to answer that question. Its opening may be a condition, definition, problem,
  or claim. Split only when the governing question changes or a claim loses
  its nearby support. In P01 p.2 §II.A, one method passage moves from stiffness
  learning purpose to EMG input, estimated stiffness, and controller gains.
  P19 p.11 §VII.D keeps accuracy and execution-time evidence distinct and
  immediately qualifies the latter as not statistically significant.
- For adjacent sentences, identify what the first produces or leaves open and
  whether the next sentence uses, transforms, tests, or limits it. P01 p.2
  §II.A is a stiffness **information chain**, not one grammatical-subject chain:
  its successive subjects are the modality, endpoint stiffness, EMG signals,
  and estimated stiffness profile. P11 p.5 §IV moves from a repetitive-task
  condition to spatially periodic disturbance coefficients and then modifies
  the earlier controller. P19 p.5 §V moves from possible analytical estimation
  through hardware and human-arm dependencies to experimental estimation.
  A connective cannot stand in for the missing technical relation.

## Sentences and technical wording

- Choose a grammatical subject for the current claim: the authors for an
  attributable design decision, the measured or estimated quantity for its
  transformation, a comparator for a result, or the controlled system for a
  conditional guarantee. Active and passive voice both occur. P11 p.5 §IV
  uses “We modify here” for an author action; P01 p.2 §II.A uses a passive
  transfer sentence to track the estimated stiffness profile. Do not require
  adjacent sentences to repeat a grammatical subject or impose a voice ratio.
- Keep the operating domain, initial condition, controller, comparator, and
  scope close to the proposition they limit. P08 p.5 §III Theorem 1 states
  initial output constraints and the controller/adaptive-law condition with
  its fixed-time conclusion. P18 p.8 §IV gives separate consequences for
  vertical thrust that is too large and too small. Split overloaded prose by
  independently supportable propositions, while retaining explicit links from
  conditions to guarantees. Neither short definitions nor longer theorem
  statements fail merely by word count.
- Choose a verb by the operation and evidence, not by a general academic
  synonym list. P01 p.2 §II.A uses EMG to monitor activation, estimates
  endpoint stiffness, and transfers the estimated profile as controller gains:
  observing, inferring, and applying are different operations. P19 p.5 §V
  distinguishes a stability region that could be estimated analytically from
  one found experimentally. P08 p.8 §V.B distinguishes tracking performance
  from possible violation of output constraints. Preserve the metric,
  comparator, conditions, and type of support for “improve”, “outperform”,
  “significant”, and “guarantee”.
- Keep the qualifier next to the claim it bounds. P19 p.11 §VII.D says the
  execution-time trend is not statistically significant before offering a
  “probably because” explanation. P04 p.9 §IV marks a potential use “Though
  not demonstrated here”. Do not upgrade these to demonstrated benefits.
- Use one name for one technical object and different names for different
  assumptions or guarantees. P12 pp.1–2 §I separates N-ADS and ADS; P11
  pp.3–5 distinguishes nonrepetitive/adaptive and repetitive/iterative tasks;
  P18 pp.8–11 separates vertical from 6-D thrust. Finite-time (P02) and
  fixed-time (P08) are different guarantee names. Expand acronyms at first
  use and preserve established notation; grammatical inflection is allowed.
  Use “however”, “therefore”, or similar only when the propositions truly
  contrast or entail a consequence. P19 p.5 §V makes that relation explicit.

## Source anchors

The IDs cited above stand for these papers:

- P01: A DMPs-Based Framework for Robot Learning and Generalization of Humanlike
  Variable Impedance Skills
- P02: Adaptive Parameter Estimation and Control Design for Robot Manipulators
  With Finite-Time Convergence
- P04: Complementary Stability and Loop Shaping for Improved Human–Robot Interaction
- P05: Composite-Learning-Based Adaptive Neural Control for Dual-Arm Robots With
  Relative Motion
- P06: Diffusion-Based Impedance Learning for Contact-Rich Manipulation Tasks
- P08: Fixed-Time Neural Control of Robot Manipulator With Global Stability and
  Guaranteed Transient Performance
- P09: Human-Like Adaptation of Force and Impedance in Stable and Unstable Interactions
- P11: Impedance Learning for Human-Guided Robots in Contact With Unknown Environments
- P12: Learning a Flexible Neural Energy Function With a Unique Minimum for
  Globally Stable and Accurate Demonstration Learning
- P17: Robot Learning System Based on Adaptive Neural Control and Dynamic
  Movement Primitives
- P18: Stability Criterion and Stability Enhancement for a Thruster-Assisted
  Underwater Hexapod Robot
- P19: Variable Impedance Control of Redundant Manipulators for Intuitive
  Human–Robot Physical Interaction
- CL-VIC: Composite Learning Variable Impedance Robot Control With Stability and
  Passivity Guarantees
- AFTAC: Neural Learning-Based Adaptive Force Tracking Control for Robots With
  Finite-Time Prescribed Performance Under Varying Environments
