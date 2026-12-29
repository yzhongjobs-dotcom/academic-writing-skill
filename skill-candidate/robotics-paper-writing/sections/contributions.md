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

An item is a claim of novelty that a peer reads in a few seconds. Its natural
form is the one of C01 and of the realization the author approved (K04): one
sentence sets the design against the closest work, and a second gives what
follows. The Introduction before it has explained the limitations and the
Method after it will explain the construction, so each of the three things
below is told by the one fact that settles it.

**1. What is new, against the closest work.** Novelty is a difference, so the
reader needs both sides: what the closest methods assume, require or are based
on, and what this design does in that place. A clause holds the other side: "In
contrast to [12] and [13] which are based on redistribution of kinetic energy
along the desired direction of motion" (C01); "the assumption that the weight
estimation is bounded in recent fixed-time control research [23]–[25]"
(Fuzzy2023). It recalls the limitation in the Introduction's words and does not
explain it again. The work to compare with is the one whose limitation this
item resolves, as the Introduction has told it; when several share it, they are
named together or as a class by their principle (FVIC, "available stability
implementation methods such as virtual energy tank"). An item that resolves the
limitations of two works can let its gain name the second, as Fuzzy2023 does
with the assumption it relaxes.

The item itself carries this comparison. The exemplars that leave it out have
just made it, design by design, in the paragraph above the list: P05 compares
with [45] and [46] there, and its items then state only the design and its
effect. When the Introduction has reported what earlier methods do but has not
set this design against them, the item is where the difference appears.

**2. Why the design achieves it.** The key fact of the design is usually part of
how the design is named or described: the information it uses, what is learned
or estimated, or what it changes in the problem. FVIC gives "damping variation
based on contact force rate"; G10, "a simple constraint is introduced into the
GMM optimization step to make the resulted GMR system be consistent with the
impedance system"; the approved item, "to predict the impedance parameters for
the ILC in [18] from a time–iteration memory". A peer who has this fact can see
why the gain follows. To find it, ask which single fact, if removed, would
leave the gain unexplained. The other facts about the design (how it is
derived, parameterized, solved, filtered or tuned, and in what order it is
computed) are true and useful in the Method; in an item they stand between the
design and its gain and hide the novelty.

**3. What is gained.** The gain is what holds now and did not hold before:

| Gain | Example |
|---|---|
| A requirement or assumption removed | P05, "the requirement of conventional PE condition can be greatly relaxed" |
| A property obtained | Fixed-Time Neural Control, "the tracking errors will not violate the output constraints" |
| A new ability | R13, "the learned ADS can handle position constraints" |
| Better performance | G07, "to enhance the force-tracking accuracy of the robot" |

An item states the gain that best shows its novelty, once. The first three
kinds are definite in themselves; better performance is chosen when it is what
the design is for, and says in a few words what it is better than. A requirement
removed, the ability this gives and the improvement in the experiments are
often three views of one gain, and the strongest of them stands for the others.
How the method was tested is told once for the whole list, if at all.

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

Together the items answer the needs the Introduction has raised, in recognizable
words. The reader arrives with these needs in mind, the main one first, and
judges the list by whether each is met: the main need is met by the core
contribution, and what the lead-in promises (a sensing modality, a condition, a
guarantee) is delivered in an item. A class of methods that no item answers is
background in the Introduction.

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
   earlier work when it is not yet written, and list the needs it leaves with
   the reader: each limitation, the methods it concerns and its cause. Mark the
   ones this paper resolves, with the evidence, and the main one among them.
2. **Settle in Chinese, starting from this list.** Assign every marked need to
   the item that resolves it; needs resolved by the same design go to the same
   item, and the main need goes to the core contribution. Then fix for each
   item: the comparison, which is with the methods the need concerns; the
   design and its key fact; the gain, which is the need met; the evidence; what
   is own and what is borrowed. A need the material does not show to be
   resolved is put to the author. Say in one sentence what the core
   contribution is and how the other items serve it. The author confirms this
   before the English is written.
3. **Order the items** and note what each takes from the one before.
4. **Choose the card** of `../examples/contributions.md` that matches each
   item's type of advance and imitate its logic, level of detail and wording
   together, with the author's design, comparison and evidence in place of its
   content. K04, with its approved realization, is the main model for an item;
   K12 shows the clause that says how a requirement is avoided; K01, K02, K10
   and K11 show whole lists; K09 gives sentences by the kind of gain. In an
   Introduction, the lead-in and the items also follow
   [introduction.md](introduction.md) and E25 and E26 in
   `../examples/introduction-expression.md`.
5. **Write each item in the form of K04**: the design set against the closest
   work and told by its key fact, then the gain in a sentence of its own ("This
   allows X to …") or in the same one when it fits. A fact that the reader needs
   for the gain and that does not fit there may take one more sentence. Then
   read the item without each clause in turn: one whose loss leaves the
   need answered, with its reason, goes to the Introduction, the Method
   or the Experiments. The items share one grammatical form and one design keeps
   one name; the comparison is worded afresh in each item, since what is
   compared differs.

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
2. **Against the Introduction.** Take the needs marked in step 1 one by one and
   point to the words of the list that meet each; then take the lead-in and do
   the same for what it promises. Say in one sentence what the paper
   contributes and how the items serve it, and compare with step 2.
3. **Against the material.** Every comparison, "such that" and "thus" holds;
   every gain is supported in kind, object and scope; nothing borrowed reads as
   new.
4. **Against the exemplars.** Set the whole list beside a complete list (K01,
   K02, K10, K11) and each item beside its card. A list that takes noticeably
   longer to read than these is carrying the Introduction or the Method; return
   to the reading of step 5. Then polish the English with
   [../expression.md](../expression.md).
