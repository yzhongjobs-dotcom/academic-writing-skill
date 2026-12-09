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
- Avoid dangling modifiers: the subject of an introductory "By …" phrase must
  be the subject of the sentence.
- Plain words over fancy ones: "successive" rather than "adjacent"; avoid
  jargon such as "anchor" or "retrieve" when a plain verb exists.
- Write full method-class names rather than abbreviations in topic sentences
  when the abbreviation would read as informal.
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

## 5. Rejected wordings and why

| Rejected wording | Reason |
|---|---|
| "the previous-iteration impedance at the same time instant" | glaring; a stack of qualifiers instead of a concept |
| "the ILC updates the impedance at each time instant from its value in the previous iteration" | glaring; narrates the recursion |
| "which predicts … from the previous iteration at the same time instant while sharing it among adjacent time instants" | not high-level; narration |
| "to learn the impedance along iterations and share it along time" | not high-level |
| "which preserves the iterative learning of the ILC" | weak, vague |
| "which inherits the impedance from the previous iteration instead of the preceding time instant" | shows shallow understanding; contrast clause |
| "(15) extends ILC with a forgetting factor by replacing the previous-iteration value with a weighted average over the … block" | accurate but low-level |
| "the update in (15) starts from a locally informed impedance prediction rather than from a single previous-iteration value" | "not … but" structure, not Method style |
| "using recency-weighted recent data together with a phase-consistent local sample block" | wordy stack of modifiers |
| "The resulting learning law includes the classical ILC update as a limiting case" (in a contribution) | property statement, unprofessional in a contribution |
| "replaces the fixed learning rate of ILC" | filler |
| "the maximum size of the block is fixed and independent of the accumulated observations" | filler in the Method |
| "at the cost of a possible smoothing bias" | volunteers a weakness |
| "Here, …" / "the term in parentheses" / "Equation (15)" | informal |
| "Inspired by [6], …" when the design was not inspired by [6] | false attribution |
| "over-update" for a prior method's problem | criticizes too strongly |
| "adjacent time instants" | not plain; "successive" was accepted |
