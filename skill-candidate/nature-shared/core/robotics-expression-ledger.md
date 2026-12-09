# Robotics paper: expression rules from author feedback

Use with [robotics-paper-workflow.md](robotics-paper-workflow.md) for drafting
and self-checking English sentences in a robotics or control paper. The rules
come from an author's repeated corrections during a journal revision; each
rejected example below was rejected by the author for the stated reason. Treat
them as patterns to avoid, not as a complete list.

## 1. Three core requirements

1. **Expression.** Plain and concise. Simple sentence patterns, professional
   and consistent wording, the usual way of writing for each section. The text
   must not read like a reply to reviewers.
2. **Logic.** Coherent and natural; each sentence follows from the previous
   one; no abrupt sentence and no missing step.
3. **Content.** Accurate and professional, with nothing a reviewer can catch as
   wrong or loose, yet not defensive: concise and accurate at once.

When rigor and readability conflict, find a wording that is both accurate and
short; do not add qualifiers for formal completeness.

## 2. "High-level" wording

The author rejects drafts that are accurate but read as low-level. A sentence
reads as high-level when:

- the subject is the method, the mechanism or a named concept, and the verb
  states what it does (develop, design, embed, augment, exploit, allow);
- it states the essence in one concept instead of narrating the operation step
  by step;
- it is understandable to an expert reader at first reading.

It reads as low-level when it narrates an operation ("replaces the value in
(12) with …", "the update starts from …"), stacks prepositional phrases about
iterations and time instants, or restates the equation in words.

## 3. Sentence-level rules

- One idea per sentence. Do not append "and thus …", "so …" or a "which …"
  clause to finish a thought; write the next sentence instead.
- No patches: do not hang a clause on an existing sentence to insert a term or
  a missing reason, and do not write "(see …)".
- No semicolons.
- Few "such", "this", "thus", "here"; name the object directly.
- No "not … but …" or "rather than" contrasts used defensively.
- Refer to equations as "(15)" or "the update in (15)", never "Equation (15)"
  or "the term in parentheses".
- Write key quantities as name plus symbol.
- A new method as subject takes "is developed/designed/proposed to …", not a
  bare present tense such as "X predicts".
- Every modifier must hold for its own head noun; do not move a property of a
  module (such as "sparse") onto one of its components.
- Avoid dangling modifiers: the subject of an introductory "By …" phrase must
  be the subject of the sentence.
- Plain words over fancy ones: "successive" rather than "adjacent"; avoid
  jargon such as "anchor" or "retrieve" when a plain verb exists.
- In the first sentence of a section or subsection, and whenever a method
  class is the subject, spell the class out in full. An abbreviation inside a
  compound modifier ("X-based", "X-enhanced") counts as an abbreviation.
- Make a modification look natural: keep the original sentence patterns when
  they are good, and change only what is wrong.

## 4. Content rules that shape wording

- Do not criticize prior work in the manuscript, and do not overstate its
  problem ("over-update" was rejected as criticizing too strongly). Describe
  its principle and the mechanism of the problem.
- Do not claim a source of inspiration that is not real.
- Do not write weaknesses that invite further questions; a limitation is a
  property of the method itself.
- Delete claims the experiments do not test, and check that every comparison
  class matches the experiments actually run.
- Facts about other works (what they use, which reference number) must be
  checked against the original paper before they are written.
- State each motivation once in the whole paper.

## 5. Rejected patterns and examples

Check every sentence against the patterns, not only against the example
words: a rejected structure rewritten with new words is still rejected.

| Pattern | Rejected examples | Reason |
|---|---|---|
| P1. Locating data or values by stacked time and iteration qualifiers | "the previous-iteration impedance at the same time instant"; "the samples recorded during the previous iteration from time instant t onward" | glaring; qualifiers instead of a concept |
| P2. Narrating a recursion or operation step by step | "the ILC updates the impedance at each time instant from its value in the previous iteration"; "(15) extends ILC with a forgetting factor by replacing the previous-iteration value with a weighted average over the block"; "replaces the value in (12) with" | accurate but low-level |
| P3. Describing a design as what it does along each direction or dimension | "to learn the impedance along iterations and share it along time"; "built on the iteration-domain learning, it shares the impedance in the time domain"; "the learning results propagate along both iterations and time" | not high-level; the essence is missing |
| P4. A trailing clause that adds a contrast or a vague effect | "which inherits the impedance from the previous iteration instead of the preceding time instant"; "which preserves the iterative learning of the ILC" | shallow, patch-like |
| P5. "Not … but" or "rather than" contrasts in the Method | "starts from a locally informed impedance prediction rather than from a single previous-iteration value" | not Method style |
| P6. A cause written as what the prior method lacks | "due to ignoring the correspondence between time instants and iterations"; "does not account for …"; "depends only on state similarity" | abstract; does not show how the problem arises |
| P7. Stacked modifiers | "using recency-weighted recent data together with a phase-consistent local sample block" | wordy |
| P8. Property statements or filler where a design or effect belongs | "The resulting learning law includes the classical ILC update as a limiting case" (in a contribution); "replaces the fixed learning rate of ILC"; "the maximum size of the block is fixed and independent of the accumulated observations" | unprofessional, filler |
| P9. Volunteered weakness | "at the cost of a possible smoothing bias" | invites further questions |
| P10. Informal reference | "Here, …"; "the term in parentheses"; "Equation (15)" | informal |
| P11. Wrong attribution or overstated criticism | "Inspired by [6], …" when not inspired; "over-update" for a prior method's problem | false or too strong |
| P12. Words that are not plain | "adjacent" ("successive" accepted); "anchor"; "retrieve" | not plain |
| P13. A such that or so that clause carrying the main claim | "X is designed for impedance learning such that the impedance information propagated by the ILC recursion can be preserved"; "is based on a memory such that the impedance can be shared" | long, unprofessional; state the claim in the main clause |
| P14. A "Since + general property of the borrowed tool" preamble followed by "X is constructed as / realized through Y" | "Since the fast-AGP prediction is a posterior mean conditioned on the stored samples, the ILC recursion is embedded through the construction of the conditioning set." | reads as a derivation; not high-level; state the idea directly |
| P15. Listing a construct's parts one sentence each, or assigning them roles or dimensions with "respectively" | "The window and the block form the time and iteration dimensions, respectively";  "Because …, a sample block … is introduced as the iteration dimension. The sliding window … retains … as the time dimension …" | narration; the essence is buried |
| P16. Abbreviated method class as the subject of an opening sentence | "A GP shares the impedance learned …"; "GP-based impedance learning methods [5], [6] improve …" | informal; spell the class out |
| P17. A relation the reader cannot interpret without the Method | "a memory that is phase-consistent with the ILC recursion" (the recursion has no phase) | invented relation |
