# Robotics paper: packaging, contributions, abstract and conclusion

Use with [robotics-paper-workflow.md](robotics-paper-workflow.md) when writing
or revising contribution statements, the Abstract, the method paragraph that
closes an Introduction, or the Conclusion of a robotics or control paper. For a
new Introduction, the robotics-introduction files govern the section; this
file adds how a contribution is packaged.

## 1. Packaging a contribution

Packaging means stating an accurate contribution at the right conceptual
level. Accuracy comes first; packaging never adds a claim the evidence does
not support.

- **Name the essence with one concept.** Give the core construct a concept name
  that states what it is, and use a modifier to separate it from the closest
  work that shares the general idea. The name absorbs the mechanism, so the
  mechanism is not restated after it.
- **Choose a better framing, not a patched one.** When a statement feels
  low-level, look for a different conceptual view of the same design (for
  example, the dimensions along which it organizes information), rather than
  adding words to the current phrase.
- **Five packaging patterns from the exemplars** (verified quotes):
  - Reframe the problem. T01: "This paper addresses this gap by formulating
    impedance adaptation as an equilibrium reconstruction problem rather than a
    trajectory learning problem."
  - Contrast principle with principle. C01: "In contrast to [12] and [13] which
    are based on redistribution of kinetic energy along the desired direction
    of motion, we propose a control structure which is based on selective
    dissipation of energy in directions that are irrelevant to the task. As we
    shall see, this allows to easily tune the mechanical impedance while
    ensuring passivity."
  - Acknowledge the source, then state the upgrade. T03: "IMA can be seen as an
    elaborated version of DR, leveraging instance-aware distributions instead
    of being parameter-blind, while also retaining the advantage of DR in not
    relying heavily on good-quality system identification." L04: "ADP for
    systems with unknown dynamics is modified such that trajectory tracking is
    achievable and the desired impedance model can be obtained."
  - State the capability with its guarantee. Dyck: "In contrast to [7]–[10],
    [13]–[16], we present a novel method for interaction with arbitrary
    surfaces, relying solely on classical impedance control augmented by
    special task coordinates, inherently guaranteeing stability and passivity."
- **Verbs.** Use propose, design or develop for a new design; modify, extend or
  augment for an improvement of an existing method; introduce, employ or
  leverage for a borrowed tool. Use "inspired by" only for a real source.
- **Connectives.** such that, rather than, instead of, while retaining, while
  ensuring, in contrast to [x] which.

## 2. Contribution statements

- **Audience and job.** Contributions address peers: what is new relative to
  which work, and on what evidence.
- **Form.** One or two sentences, about 25–50 words, at the same level of
  detail as the other items. The first sentence gives three things: the
  principle-level contrast, the design, and its function. The function is the
  output the construct delivers to the base method (what quantity it
  produces, predicts or provides, with the base method cited), written as a
  verb plus that quantity. "Maintains", "uses" or "is based on" plus an
  internal structure is mechanism, not function. Check: with the second
  sentence deleted, a peer must be able to infer the effect from the first
  sentence; otherwise the function is missing. The second sentence gives the
  effect. Do not mix the two levels in one sentence.
- **Closest work.** Name the closest work as the object of the change, and
  describe it by its principle (as C01 does with "which are based on
  redistribution of kinetic energy"), never by its weakness. Keep citations a reviewer has asked
  for.
- **Distinctiveness test.** The principle attributed to the closest work must
  not also hold for the paper's method. Choose the aspect in which the two
  truly differ (for example, how data are kept or organized), and set the
  paper's concept against it. Describe the other work's principle by the
  criterion or space its own paper uses, not by an invented shorthand.
- **Effect.** Write one enabling result supported by the proofs or
  experiments, with the benefiting system or base method as subject and a verb
  such as allows, guarantees, relaxes, improves. Leave metric names,
  thresholds and named comparisons to the experiments section. Match the verb
  to the evidence: with only experimental comparisons, write what was measured
  (for example, fewer iterations to reach the desired performance); use
  "converge" or "guarantee" only with a proof. No property statements
  (such as limiting cases), no mechanism lists, no "effectively".
- **Lead-in.** The sentence that introduces the list also follows an exemplar,
  in both logic and wording.
- **Rewriting.** When a contribution is rewritten, rebuild it after one or two
  exemplar contributions chosen for a similar type of advance, imitating their
  whole logic, sentence count and wording. Do not combine the first sentence
  of one exemplar with the second of another.

## 3. Abstract

- **Audience and job.** The Abstract addresses all readers and tells a
  self-contained story: what the method is, how it works, and what it
  achieves.
- **Components.** Write each component in about two sentences. The first
  gives its function and the broad class it belongs to (for example, a
  data-driven model or a controller) and what it does for the system. The
  second gives its essence as the concept with distinguishing modifiers, as
  properties, without narrating the mechanism. The essence sentence covers
  every part or dimension of the concept as defined in the Method, and, if
  the component is updated during operation, how it is updated. The
  properties together must distinguish it from the closest method; one
  property may be shared if the combination is not, but a sentence made only
  of shared properties fails. The subject is the component itself, not its
  output, and method-internal terms of a borrowed tool (posterior, conditioned
  on, kernel, inducing points) stay out of the Abstract. In the Abstract, express the essence by
  modifiers that describe the concept's properties, not by the concept name
  used in the contributions (see Section 4). A component without its
  function breaks the logic.
- **No comparisons with named works and no citations.** Do not state a prior
  method's problem or what the new method avoids, since that implies a
  comparison. Use "existing" for the comparison class; the final sentence states the overall advantage and must
  match the experiments actually run.
- **Order and terms.** Components appear in the same order as the
  contributions. Define abbreviations at first use, and use the same full names
  as in the Introduction.
- **Claims.** Delete any claim the experiments do not test, and add no claim
  that the author did not ask for and the contributions do not contain.

## 4. Same concept, different positions

- Use one concept name for the core construct throughout the paper.
- Express it at a different level in each position, so that the reader does not
  meet the same phrase repeatedly:
  - Abstract: properties and function (for example, the modifiers that describe
    the memory);
  - contributions: the concept name and its difference from the closest work;
  - Introduction: the name with a one-sentence meaning, mostly in the original
    wording;
  - Method: the precise definition with its equation;
  - Conclusion: the capability.
- When a revision renames a term in the Method, revise every Abstract or
  contribution phrase built on the old term in the same report.
- The Method must define every concept named elsewhere; a term that appears in
  the Abstract or contributions but not in the Method is left hanging.

## 5. Conclusion and limitations

- The Conclusion states capabilities, not mechanisms or comparisons with a
  named method.
- A limitation is a property of the method itself, stated accurately and
  briefly, and leads into future work. Do not write a limitation as a
  comparison with another method.
