---
name: robotics-paper-writing
description: Draft, restructure, polish or check the parts of a robotics or control journal paper (abstract, contributions, introduction, method, experiments, conclusion, whole-paper logic) at the level of top journals such as T-RO, IJRR, TMECH, TCYB and TASE, from the author's idea, proofs and results, including Chinese-to-English. Use for 机器人或控制论文的摘要、贡献、引言、方法、实验、结论的写作、润色、修改与自查. Not for papers outside robotics and control, Nature-style discovery papers, cover letters, submission packages or layout.
---

# Writing robotics and control papers at top-journal level

**Goal.** From the author's idea, proofs and experiments, write each part of the
paper so that its logic and its expression match the best papers of the field,
and the author needs to change little.

## Governing principle

Writing succeeds when the reader quickly and correctly understands the core
point and accepts it. Being logically correct is the starting point, not the
goal. Every other instruction serves this one, and where two of them pull apart
this one decides, within what the evidence supports.

- **Every sentence does work.** It moves the reader toward the core point of its
  paragraph. A sentence whose removal costs the reader nothing is merged or
  removed.
- **Every sentence follows from the one before it.** The previous sentence left
  the question or produced the object that this one takes up.
- **The method grows out of the problem.** The mechanism of the problem is
  stated so precisely that the design reads as its natural answer, and a choice
  between tools is explained by how each one works. The text presents what the
  design is and why it has to be so; the history of how it was modified stays
  out.
- **Length follows importance.** The core construct gets the space; supporting
  parts get what the reader needs to follow it.
- **The wording is accurate, concise and professional**, at the level of the
  field's best papers.

## How to use

Read this file and the guide of the part being written, and nothing else in
advance. Examples are read while writing, for the sentence or paragraph at
hand.

| Part | Guide | Examples |
|---|---|---|
| Abstract | [sections/abstract.md](sections/abstract.md) | [examples/abstract.md](examples/abstract.md): A01–A08 complete, A09 by function |
| Contributions | [sections/contributions.md](sections/contributions.md) | [examples/contributions.md](examples/contributions.md) K01–K12; B03 in [examples/body.md](examples/body.md) |
| Introduction | [sections/introduction.md](sections/introduction.md) | [examples/introduction.md](examples/introduction.md) N01–N18: P17 and P05 complete, then single paragraphs by function |
| Method | [sections/method.md](sections/method.md) | [examples/method.md](examples/method.md) M01–M15; B04–B09 in [examples/body.md](examples/body.md) |
| Experiments | [sections/experiments.md](sections/experiments.md) | [examples/experiments.md](examples/experiments.md) |
| Conclusion | [sections/body.md](sections/body.md) | B15 and B11 in [examples/body.md](examples/body.md); the table of positions at the end of A07 in [examples/abstract.md](examples/abstract.md) |
| Whole manuscript, once its parts are written | "Whole manuscript" in [sections/body.md](sections/body.md), with the final checks of each part's guide | B01 and B13 in [examples/body.md](examples/body.md) |
| Related Work, other body paragraphs | [sections/body.md](sections/body.md) | [examples/body.md](examples/body.md) |

Every body part (Introduction, Method, Experiments, Related Work, conclusion)
also reads [sections/body.md](sections/body.md) once. Every part uses
[expression.md](expression.md) for the English. Read files as UTF-8.

## Four steps for every part

**1. The core point.** Write for yourself, in one sentence, what the reader must
accept after this part, and what the part does in the paper. The same concept
is told at a different level in each position: the Abstract gives its role and
a descriptive phrase, a contribution gives the concept name and a
principle-level contrast with the closest work, the Method gives the insight
and the construction, and the Conclusion gives the capability. The core
construct carries one concept name throughout, which states the essence of the
method; what it shares with the closest work is separated by a modifier.

For the Abstract, its guide supplies the outlining and drafting steps.

**2. The logic outline, in Chinese, before any English.** The outline states
content, not wording: for each sentence or step, what it says, what it takes
up from the one before, and how far down it goes. The guide of the part says
what the parts are and how much each gets; the amount of content is decided
here, not by trimming English afterwards. Every step carries two tags:
- **Evidence:** 代码 (file or function), 证明 (lemma, theorem or appendix step),
  实验 (figure, table or number) or 文献 (a cited source for a borrowed module).
  A step with no evidence is removed or raised with the author as an open
  question. A reason or consequence that follows from the material is derived
  and written into the outline.
- **Reference:** the exemplar and position it follows ("A09 key idea, P05").

Material the author provides that this part should not carry (parameter values,
code-level tricks, tuning history) is listed under "不写" with where it goes.
Then review the outline as a critical expert who sees it for the first time: at
each step, ask what this reader would ask next and whether the next step answers
it, and whether the design has become the natural answer by the time it appears.
Rework the steps until the argument persuades.

**3. Write from exemplar sentences.** Each sentence starts from an actual
exemplar sentence with the same function; keep its construction and replace all
of its science with the author's. A whole paragraph follows a complete exemplar
paragraph at the same position and with the same function, in logic and
expression. When no such paragraph exists, the logic is settled first and
written with the expression learned from the exemplars, not stitched from
sentences of several cards. Every step of the outline appears in the draft, in
its order, and the draft adds no claim the outline does not hold.

**4. Check before delivery**, in this order:
1. *Facts.* Reopen the author material; each assertion has its support, with the
   right category, object, scope and strength.
2. *Logic and content.* Every part the reader needs is there and linked to its
   neighbours; nothing is there whose loss changes nothing.
3. *Alignment with exemplars.* Compare with the one or two closest exemplars of
   the same part: how much is said, how deep each design goes, how concrete the
   novelty and the advantage are. Correct what goes finer or coarser than they
   do.
4. *Expression*, as a separate polishing pass once 1–3 pass: reread the draft
   beside the main exemplar of the part, sentence by sentence, as a reader who
   knows only what the draft has said so far, and repair it with
   [expression.md](expression.md). Drafting fixes what is said; this pass fixes
   how it reads, and it does not add content.

When the environment allows, run the check in a fresh context that receives the
draft, the author material and the guide, not the drafter's own assessment.

## Evidence and claims

- Do not invent results, mechanisms, references, novelty, sample sizes,
  statistics or limitations. Every claim rests on the implementation, a proof or
  an experiment; a claim the experiments do not test is removed.
- Accuracy comes first, and packaging works within it. Prior work is described by
  its principle and the mechanism of its problem, without overstating its
  failure. A borrowed tool is credited to its source; the novelty is placed on how
  it is used.
- Be concise without being defensive: as short as an expert reader allows, with
  nothing added only for formal rigor.
- An omitted test in the material does not show the study never performed it.
  Missing information is requested outside the prose, with a placeholder such as
  `[Evidence needed: …]` where the prose needs it.
- Descriptions of the material, drafting uncertainty and requests to the author
  stay outside the manuscript.

## Working with the author

- The author confirms the core contribution and the section outline; the levels
  below are self-reviewed. A direct request to draft or polish a stated part is
  carried out without a confirmation stage; a scientific question the material
  cannot settle is still raised.
- Text enters the manuscript only after the author confirms it. A difference
  found between the code and the text is reported, and enters the text only when
  the author authorizes it.
- When revising, good original text is kept with its sentence patterns and only
  the missing core sentence is added. Equations stay unchanged; removing a
  symbol definition needs a stated reason. The manuscript follows its own logic
  and does not answer reviewers in the text. Revise the Method and appendix before
  the Introduction and Abstract, and discuss one part at a time.
- Each reported change gives its position and role, the exemplar text with its
  logic, the original and the revision each with a complete Chinese translation
  (changes in bold), one sentence of reason, and the other places that must
  change with it. Formulas are rendered and no ellipses are used.
- For feedback, edit the requested part and only its necessary dependencies;
  repeat the check on what changed.

## Output

The prose first. For a whole section or when the author asks, the Chinese outline
as well. Then, only when they exist: missing inputs, unsupported claims, and
the places where the material leaves a scientific question open. For a Chinese
author, give a complete Chinese translation of new or changed prose.

## Where this guidance comes from

Each guide rests on a close reading of many papers at the same position; the
reading records, counts and verified quotations are kept in the project
repository (`优化交接_20261210/范文精读/`, `逻辑骨架/`) and are not read while
writing. How the guides are improved is set out in
`优化交接_20261210/自主优化闭环.md`.
