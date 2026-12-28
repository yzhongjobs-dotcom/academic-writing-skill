# Contributions

The contribution statement, as a numbered list at the end of the Introduction
or as a paragraph, tells peers what is new in the paper. A reader who finishes
an item can say three things: what this paper does that the closest work does
not, why the design achieves it, and what is gained. A reader who finishes the
list can also say how the items form one method. The statement does its work
when a peer both understands the novelty and accepts it.

This guide comes from a reading of 60 papers (34 lists, 26 paragraphs; the
record is in `../../../优化交接_20261210/范文精读/贡献/`). The English comes from
`../examples/contributions.md`.

## What an item tells the reader

**1. What is new, against the closest work.** Novelty is a difference, so the
reader needs both sides: what the closest methods assume, require, use or
cannot handle, and what this design does in that place. Both are stated as
facts about the principle. C01 sets "redistribution of kinetic energy along the
desired direction of motion" against "selective dissipation of energy in
directions that are irrelevant to the task"; Fuzzy2023 names the assumption
made in "recent fixed-time control research [23]–[25]" and relaxes it. The
closest work is the one that shares the most with the design, since the
difference from it is the real contribution; when the difference is from a
whole class, the class is named by its principle (FVIC, "available stability
implementation methods such as virtual energy tank").

The item itself carries this comparison. The exemplars that leave it out have
just made it, design by design, in the paragraph above the list: P05 compares
with [45] and [46] there, and its items can then state only the design and its
effect. When the Introduction has reported what earlier methods do but has not
set this design against them, the reader has not yet met the difference, and
the item is where it appears.

**2. Why the design achieves it.** The design is named by its concept and told
by what makes it work: the information it uses, what it changes in the problem,
or the property of its structure. FVIC gives "damping variation based on
contact force rate"; G10, "a simple constraint is introduced into the GMM
optimization step to make the resulted GMR system be consistent with the
impedance system"; NAAC says that the unknown effects of human intention "are
formulated as a coupled uncertainty and compensated for online within the
admittance framework", which is why no intention model is needed. With this
step the gain follows from the design; without it the item is a list of
components or a claim to be taken on trust. The equations, solvers, network
sizes and steps of the computation belong to the Method.

**3. What is gained.** The gain is what holds now and did not hold before:

| Gain | Example |
|---|---|
| A requirement or assumption removed | P05, "the requirement of conventional PE condition can be greatly relaxed" |
| A property obtained | Fixed-Time Neural Control, "the tracking errors will not violate the output constraints" |
| A new ability | R13, "the learned ADS can handle position constraints" |
| Better performance | G07, "to enhance the force-tracking accuracy of the robot" |

The first three are definite in themselves. Better performance convinces when
the item says what it is better than and what produces the improvement. A gain
shown by the experiments is part of the contribution and is stated in words, with
what it was compared to; the numbers and the description of the trials stay in
the Experiments.

An item is as long as these three things need. Each may take a sentence, a
clause or a single modifier. What can go is what serves none of them:
construction details, praise, a second statement of the same gain.

## An item built on existing tools

Most designs use something known. The tool is named as known ("is introduced",
"based on", "inspired by"), a property it already has is credited to it, and
the item is about what this paper does with it: where it now acts, what had to
be changed for it to work there, and what this makes possible. P05 introduces a
known excitation condition "for the adaptation of NN weights such that the
requirement of conventional PE condition can be greatly relaxed"; G10 extends a
method "for the first-order system to the second-order system"; Wij takes its
framework from legged locomotion "but employ a different way for decomposing
the original problem given the soft manipulation task". If the only thing to
report is that a known tool was applied, with the advantage it always has, the
item has not found its novelty: look for the difficulty the tool met in this
problem, join it with the design it serves, or leave it to the Method.

## The items form one method

The items answer the needs the Introduction has raised, in recognizable words,
and each need the paper claims to resolve has its answer. A class of methods
that no item answers is background in the Introduction.

Their order follows the relation that really holds among the designs: from the
framework or core design to what completes it (P05); by the structure of the
system, from outer to inner loop or from sensing to learning to control (L03,
G07); or each item using or repairing the result of the one before (FVIC,
whose second item is there "to reduce oscillations due to sudden stiffness
changes" that the first item brings). The link shows in the content: a later
item says what it takes from the earlier one or why the earlier one needs it.
A lead-in sentence that states the objective or the idea of the whole method
gives the reader the frame before the items.

The core contribution stands where this order lets it be seen at once and is
told most fully. One controller, or one idea, told in two items loses weight
in both; keep its parts together with the result they jointly give. Theory
enters as the property or condition it establishes, and as an item of its own
when the paper offers it as a result; the item then says what the condition
means for the user of the method.

## Claims and evidence

The strength of a claim follows its evidence. "Guarantee", "ensure" and
"prove" have a theorem; "improve", "faster" and "more accurate" have a
comparison with the class named in the item; a computational advantage has
timing. A design whose effect was not tested separately is told by its role.
The claim keeps the scope of its evidence: convergence to a neighbourhood, to a
defined cost ("in the sense that a defined cost function is minimized", L03),
under the condition on which the proof rests. A difference from cited work is
stated only when the material supports what that work does; when it does not,
compare with the class the material describes and mark the point for the
author.

The Abstract tells every reader what the method is and does; the contributions
tell peers against whom it is new and by what principle. They share the core
design and its name, and neither repeats the other's sentences.

## Writing the statement

1. **Read the Introduction before the list**, or the author's account of
   earlier work when it is not yet written. List each limitation or need, the
   methods it concerns and its cause, and mark the ones this paper resolves.
2. **Settle in Chinese, for each item:** the closest work and its principle;
   the design and what makes it work; the gain; the evidence. Mark what is own
   and what is borrowed. Say in one sentence what the core contribution is and
   how the other items serve it. The author confirms this before the English
   is written.
3. **Order the items** and note what each takes from the one before.
4. **Choose the card** of `../examples/contributions.md` that matches each
   item's type of advance and imitate its logic, level of detail and wording
   together, with the author's design, comparison and evidence in place of its
   content. K04 is the main model for an item set against earlier work, K12 for
   an item that also explains how a requirement is avoided; K01, K02, K10 and
   K11 show whole lists; K09 gives sentences by the kind of gain. In an
   Introduction, the lead-in and the items also follow
   [introduction.md](introduction.md) and E25 and E26 in
   `../examples/introduction-expression.md`.
5. **Write each item as a short argument**: the difference, the design with its
   reason, then the gain, in the order that reads most naturally. A sentence
   carries one step; a gain that follows from the whole item can take its own
   short sentence ("This allows X to …"). The items share one grammatical form
   and one design keeps one name. The comparison is worded afresh in each item,
   since what is compared differs.

**As a paragraph.** A letter, or a paper with one central contribution, can
state it in a paragraph: what the closest work does and what is shared with it,
the difference in principle, the design, and what it makes possible (K03), or
why the task is more than a combination of two known methods (B03 in
`../examples/body.md`).

## Check before delivery

1. **As a peer.** Read the Introduction, then the list. For each item answer
   from the page alone: what does it do that the closest work does not, why
   does the design achieve it, what is gained? An answer that has to be
   supplied from the material is written into the item.
2. **As a whole.** Say in one sentence what the paper contributes and how the
   items serve it, and compare with step 2.
3. **Against the material.** Every comparison, "such that" and "thus" holds;
   every gain is supported in kind, object and scope; nothing borrowed reads as
   new.
4. **Against the exemplars.** Set each item beside its card at the same level
   of detail, then polish the English with [../expression.md](../expression.md).
