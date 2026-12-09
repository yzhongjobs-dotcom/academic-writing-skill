# Robotics paper: part-by-part writing and revision workflow

Use this file when an author writes or revises a robotics or control paper
part by part: Method, Appendix, contributions, Abstract, or revisions of an
existing Introduction. A new Introduction written from scratch still follows
the robotics-introduction files.

## 1. Steps for each part

1. **Locate.** Establish where this part sits in its section and what it
   does: what it takes over from the preceding part and what it hands to the
   next one.
2. **Read what is already settled.** Read the logic chains, requirements and
   revisions the author has confirmed. For key sentences such as motivation and
   novelty sentences, the author's Chinese wording governs. Do not rebuild
   them from a conversation summary or from memory. Changes already decided
   for other parts in the same batch (renamed terms, rejected sentences) are
   settled content too.
3. **Find exemplars.** In the exemplar library, find original text at the same
   position and with the same function. Read in the order section, paragraph,
   consecutive sentences. Quote complete sentences, without ellipses. Choose one
   or two well-written papers as the main models. The library includes:
   - the P01–P19 analyses and PDFs of this skill;
   - the 29 paper profiles of the top-researcher skill;
   - the exemplar notes in the project.
4. **Write the logic skeleton in Chinese.** One idea per sentence, and state how
   each sentence follows from the previous one. Wait for the author's
   confirmation before continuing.
5. **Write the English.** Take the sentence patterns, structures and wording of
   the exemplars and replace the content with this paper's.
   - For local revisions, use the original text as the base and change as
     little as possible.
   - For parts rewritten as a whole, such as contributions, rebuild them after
     the exemplars.
6. **Self-check.** Go through the checklist in Section 3 sentence by sentence.
   For each item, quote the sentence and the rule it is checked against; a
   bare "no semicolons" is not a check. Any failed item is fixed before the
   report; do not hand a known defect, such as excess length, to the author as
   an option. The self-check record goes to the independent review, not into
   the author's report; the report says at most that the self-check passed.
7. **Independent review.** A subagent reviews the draft against the checklist
   in Section 3, the pattern column of the expression rules, the length limits,
   the exemplars and the settled content. Any failed item sends the draft back.
   Iterate until it passes.
8. **Report.** Report in the format of Section 2 and wait for the author's
   decision on each item.
9. **Write in.** After confirmation, write the change into the manuscript, mark
   it in blue, compile and check the page count, then commit.

## 2. Report format

- Start with one or two sentences on where this part sits in its section and
  what is done this time.
- Give the exemplar text (same position, complete sentences) and one sentence
  on its logic.
- Give the original with a Chinese translation, and the revision with a Chinese
  translation. Bold the changes; do not bold a paragraph that is entirely new.
- Give one sentence on the reason: which exemplar was followed, how it is
  written, and therefore how this part is written.
- List the other places that must change with this revision.
- Form:
  - render formulas; do not put them in code blocks;
  - no ellipses;
  - when the author asks a yes-or-no question, answer yes or no first;
  - discuss one part at a time, and keep the reply short: only the items above,
    no process notes.

## 3. Checklist

- **Logic**: each sentence follows from the previous one, with no abrupt
  jumps, and carries one idea; consistent with the surrounding text and the
  settled logic chain. Across paragraphs of a section, a later description of
  a part must not reuse the words of the problem mechanism stated earlier
  without saying how the whole removes the problem.
- **Content**: accurate, within what the proofs and experiments support; no
  excessive criticism of prior work; no response to reviewers inside the
  manuscript; each motivation stated once.
- **Expression**: plain, professional and high-level, with no patch-like
  additions. See the expression rules file for details.
- **Consistency**: terms, symbols and equation numbers agree with the whole
  paper; the algorithm box and the appendix are updated together; terms kept or
  dropped here agree with the other parts revised in the same batch.
- **Coverage**: every step of the confirmed logic chain appears in the draft.
  Avoid a rejected pattern by rephrasing, never by deleting a confirmed step or
  its reason.
- **Equations**: any change to an existing equation, including notation, is
  listed as a separate item for the author's decision, not placed silently in
  the revision.
- **Length**: within the target for the position (for example, 50–80 words for
  a subsection opening, about 25–50 words for a contribution, two sentences
  per Abstract component). Exceeding it is a failure. Compress by removing
  repeated information and effect sentences that restate the opening.
- **Patterns**: no sentence falls into a rejected pattern of the expression
  rules, even with different words.
- **Novelty visible**: an expert reading only the first sentence of the core
  paragraph can tell what is new.

## 4. Common failures

- Skipping steps 2 and 3 and writing from impression or a conversation
  summary.
- Reading one paragraph of an exemplar, or assembling sentences by keyword,
  without reading how the whole section is organized.
- Imitating the logic of an exemplar but not its expression.
- Writing English before the logic is confirmed.
- After a rejection, changing a few words locally instead of returning to the
  exemplars and the settled logic.
