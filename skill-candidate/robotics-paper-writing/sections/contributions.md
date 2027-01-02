# Contributions

The contribution statement, as a numbered list at the end of the Introduction or
as a paragraph, tells peers what is new in the paper. A reader who has read the
Introduction and then an item can say what this paper does that the closest work
does not, why the design achieves it, and what is gained. A reader who finishes
the list can also say how the items form one method. The statement does its work
when a peer both understands the novelty and accepts it.

This guide comes from a reading of 60 papers (34 lists, 26 paragraphs). The
English comes from `../examples/contributions.md`.

## What an item tells the reader

An item is a claim of novelty that a peer reads in a few seconds. The
Introduction before it has explained the limitations and the approach, and the
Method after it will explain the construction. Most items in published papers
are therefore one sentence of about 20 to 40 words: **the design, the fact about it
that makes it work, and its effect.** P05: "A novel composite learning algorithm
is designed for NN weights adaptation such that information of the estimate
errors could be appropriately integrated into the adaptation law to improve the
estimation performance." The core design may take two sentences. Each of the three
things below is told by the one fact that settles it.

**1. What is new.** Novelty is a difference, and the reader has met it in the
Introduction: an item recalls it by naming the design and its effect in the words
in which the need was told. One or two items of a list, and always the item of the
main novelty when the Introduction has not set this design against the closest
work, state the difference openly: a clause holds what the closest methods assume,
require or are based on, and the design follows. This is the form of C01 and of the
realization the author approved (K04): "In contrast to [12] and [13] which are
based on redistribution of kinetic energy along the desired direction of motion,
we propose …". It is also the form when the novelty is precisely that a known
requirement disappears: "the assumption that the weight estimation is bounded in
recent fixed-time control research [23]–[25] can be relaxed" (Fuzzy2023). The
comparison recalls the limitation in the Introduction's words and does not explain
it again. The work compared with is the one whose limitation this item resolves;
when several share it, they are named together or as a class by their principle
(FVIC, "available stability implementation methods such as virtual energy tank").
In the other items a comparison would repeat the Introduction and lengthen the list
without telling the reader anything new.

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
How the method was tested is told at most once.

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

The reader arrives with the needs the Introduction has raised, the main one
first, and judges the list by whether each is met. Every need the paper claims
to resolve is met in recognizable words, and the main one is met first and
openly, as the subject of an item. What the lead-in promises (a sensing
modality, a condition, a guarantee) is delivered in an item. A class of methods
that no item answers is background in the Introduction.

What comes first depends on what the main need is about, and on what the reader
must know before the other items make sense:

- **The need concerns the whole task or system.** No existing method does the
  task under these conditions. The design of the whole answers it, so it comes
  first, and the key designs that make it work follow: P05 opens with the
  "control framework … to perform asymmetric bimanual tasks with no prior
  knowledge of the dynamics", then gives its learning law and the relaxed
  condition; a work on robot polishing opens with the "skill learning framework
  … before the actual polishing process", then its force tracking method. Such
  an item is told by what the arrangement of the parts does for the need. That
  layered or two-loop schemes exist elsewhere does not matter when this
  arrangement is what meets it; a framework that only joins the parts below it
  is said in the lead-in.
- **The need concerns one mechanism.** The core design that changes it comes
  first, then what this design brings about or requires. FVIC varies the
  stiffness with force, then the damping "to reduce oscillations due to sudden
  stiffness changes", then gives the conditions for implementing both.
- **The needs belong to different parts of the system.** The items follow the
  system, from outer to inner loop or from sensing to learning to control (L03,
  G07).
- **The needs are separate.** The items stand side by side, each with its own
  need, the most important first. A link that does not exist is not
  written in.

In each case an item uses only what the reader already has: what is learned or
controlled is known before the item that says how it is updated. Where the
designs do depend on each other, the later item says what it takes from the
earlier one or why the earlier one needs it.

An item holds one contribution. Two parts of one controller, or a formulation
and the law that solves it, make one item when neither is new alone; two main
needs make two items, even when one design serves both, because each is judged
separately. Theory enters as the property or condition it establishes, and as
an item of its own when the paper offers it as a result; the item then says what the
condition or guarantee gives the user of the method, and names the condition in
words when it is the result. Validation on a robot can close the list as an item of
its own when it is a substantial part of the work.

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
design and its name.

## Writing the statement

1. **Read the Introduction before the list**, or the author's account of
   earlier work when it is not yet written, and list the needs it leaves with
   the reader: each limitation, the methods it concerns and its cause. Mark the
   ones this paper resolves, with the evidence, and the main one among them.
2. **Settle in Chinese, starting from this list.** Decide what the main need is
   about, the whole system, one mechanism or a part of the system, and so what
   the first item is. Assign the other marked needs to the designs that resolve
   them. Then fix for each item: the need it meets and the methods this
   need concerns; whether the item states the comparison or the Introduction has
   already made it; the design and its key fact; the gain, which is the need met;
   the evidence; what is own and what is borrowed. A need the material does not
   show to be resolved is put to the author. Say in one sentence what the core
   contribution is and how the other items serve it. The author confirms this
   before the English is written.
3. **Order the items** from what the reader must know first, and note the
   relation that holds between them, or that they are parallel.
4. **Choose the card** of `../examples/contributions.md` that matches each
   item's type of advance and imitate its logic, level of detail and wording
   together, with the author's design, comparison and evidence in place of its
   content. K01 and K11 are the models for the one-sentence item; K04, with its
   approved realization, is the model for an item that carries a comparison; K12
   shows the clause that says how a requirement is avoided; K01, K02, K10 and
   K11 show whole lists; K09 gives sentences by the kind of gain. In an
   Introduction, the lead-in and the items also follow
   [introduction.md](introduction.md), and N09 and N11 of
   `../examples/introduction.md` show them in place.
5. **Write each item** as one sentence of design, key fact and effect, after the
   items of K01 and K11. The core design may take a second sentence for its gain
   ("This allows X to …"). Decide which one or two items carry an open comparison,
   and write these in the form of K04. Then read each item without each clause in
   turn: one whose loss leaves the need answered, with its reason, goes to the
   Introduction, the Method or the Experiments. The items share one grammatical form
   and one design keeps one name.

**As a paragraph.** A letter, or a paper with one central contribution, can
state it in a paragraph: what the closest work does and what is shared with it,
the difference in principle, the design, and what it makes possible (K03), or
why the task is more than a combination of two known methods (B03 in
`../examples/body.md`).

## Check before delivery

1. **As a peer.** Read the Introduction, then the list. For each item answer
   from these pages: what does it do that the closest work does not, why does the
   design achieve it, what is gained? An answer that has to be supplied from the
   material is written where it belongs, a limitation in the Introduction, the key
   fact or the gain in the item.
2. **Against the Introduction.** Take the needs marked in step 1 one by one and
   point to the words of the list that meet each; then take the lead-in and do
   the same for what it promises. Say in one sentence what the paper
   contributes and how the items serve it, and compare with step 2.
3. **Against the material.** Every comparison, "such that" and "thus" holds;
   every gain is supported in kind, object and scope; nothing borrowed reads as
   new.
4. **Against the exemplars.** Set the whole list beside a complete list (K01,
   K02, K10, K11) and each item beside its card. Published lists of three or four
   items mostly have 65 to 170 words. A longer one is carrying the Introduction or the
   Method; return to the reading of step 5. Then polish the English with
   [../expression.md](../expression.md).
