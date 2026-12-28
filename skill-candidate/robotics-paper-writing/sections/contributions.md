# Contributions

The contribution statements, as a numbered list at the end of the Introduction
or as a contribution paragraph, tell peers what is new, relative to which work,
on what principle and with what evidence. This guide rests on the Abstract,
contributions and whole Method of 20 papers (sources listed at the end of
`method.md`); the complete skeletons are in `../../../优化交接_20261210/逻辑骨架/`.

## What a contribution carries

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

## Length and level

A contribution has the length of the exemplar contributions. The evidence shows
in the strength of the stated effect ("can be proved" after a proof, a measured
improvement after experiments); the item does not describe the experiments. The
core construct is named by its concept name, and what it shares with the closest
work is separated by a modifier.

## Writing the items

1. Settle in Chinese, for each item, the design, the closest work and the
   principle in which they differ, and the evidence for the effect. The author
   confirms the core contribution before English is written.
2. Choose the card of `../examples/contributions.md` that matches the type of
   advance: a new design, an improvement of an existing method, a borrowed tool
   used in a new way, a relaxed condition, a new formulation. K01 and K02 give
   the numbered list, K03 and B03 (in `../examples/body.md`) the contribution
   paragraph, K04 the item positioned against the closest work, K09 the verbs
   and connectives.
3. Imitate the logic, the number of sentences and the wording of that card, with
   the author's design, comparison and evidence replacing its content. In an
   Introduction, the lead and the items follow `introduction.md` and E25 and E26
   in `../examples/introduction-expression.md`.
