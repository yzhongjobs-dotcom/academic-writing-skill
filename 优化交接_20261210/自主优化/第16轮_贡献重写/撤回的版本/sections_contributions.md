# Contributions

The contribution statement closes the argument of the Introduction. The
Introduction has shown what existing methods cannot do and why; the
contributions say, one by one, what this paper puts in its place and what
changes as a result. A reader who finishes the list can say what is new, what
it changes with respect to earlier work, and how the items form one method.
Because the question is already in the reader's mind, a short statement is
enough.

This guide comes from a reading of 60 papers, 34 with a separate list and 26
that state the contribution in a paragraph. The record and the counts are in
`../../../优化交接_20261210/范文精读/贡献/`. The English comes from
`../examples/contributions.md`.

## Each item answers something the Introduction has raised

In almost every list, an item takes up a limitation or a need stated earlier,
often in the same words. The Introduction of Fuzzy2023 says that the convergence
time "is always related to the initial conditions, which are sometimes
unavailable", and the item reads "regardless of the initial conditions"; that
of L03 says that "the knowledge of robot structure is required", and the item
reads "without using the regressor". The word carried over is what lets the
reader see the answer.

The Introduction therefore explains and the item answers. Causes, mechanisms
and the history of a limitation stay in the preceding paragraphs. A class of
methods that no item answers is background there, and an item that nothing in
the Introduction has prepared either gets its preparation or belongs to the
Method.

## What an item says

An item states **a design** and **the change it brings**.

**The design** is told by its concept name, the object it acts on and, for the
core design, what makes it work: the information it uses or what it changes in
the problem. FVIC gives "damping variation based on contact force rate"; G10
"a simple constraint is introduced into the GMM optimization step to make the
resulted GMR system be consistent with the impedance system". An expert then
sees what the paper relies on. How it is computed (steps, equations, solvers,
parameters) belongs to the Method, and a name with no indication of what the
design relies on leaves the reader with a label.

**The change** is what holds now and did not hold before:

| Change | Example |
|---|---|
| A requirement or assumption removed | P05, "the requirement of conventional PE condition can be greatly relaxed"; the dual-arm fuzzy control, "without using the robot joint accelerations" |
| A property gained | Fixed-Time Neural Control, "the tracking errors will not violate the output constraints" |
| A new ability | The DMP framework, "simultaneously encode both trajectories and stiffness profiles"; R13, "can handle position constraints" |
| Better performance | G07, "to enhance the force-tracking accuracy of the robot" |

The first three name something definite and usually carry the novelty; the
fourth gains weight when the item also says what produces the improvement.

The verb shows whose idea it is. The paper's own construct is proposed,
designed or developed. A borrowed tool is introduced, employed or integrated,
and the novelty lies in where it is used and what this brings; a property the
tool already has is credited to the tool. A method carried further is told by
its step: "we extend the Lyapunov function-based method presented in [22] for
the first-order system to the second-order system" (G10). Theory enters as the
property or condition it establishes, and as an item of its own when the paper
offers it as a result (FVIC, G07).

## Where the comparison with earlier work goes

The reader must know which work each novelty is measured against, and learns it
once, at the place where it does most:

- **In the Introduction**, when the preceding paragraphs have already set the
  design against the closest work. The item then gives only the design and its
  change (P05, which compares with [45] and [46] just before the list; L03).
- **In the item**, when the novelty is precisely a change to something the
  closest work assumes, requires or cannot handle. Naming it there makes the
  item exact: "the assumption that the weight estimation is bounded in recent
  fixed-time control research [23]–[25] can be relaxed" (Fuzzy2023); "in
  contrast to available stability implementation methods such as virtual
  energy tank" (FVIC).

Either way the comparison is a statement of fact about the principle: what the
other methods assume, require or are based on. One clause is enough. A
comparison spelled out in every item makes the list long and hides the novelty
it is meant to show.

## The items form one method

The reader should come away with one method, not with several parts. The order
follows the relation that really holds among the designs:

- **by the structure of the system**, from outer to inner loop or from sensing
  to learning to control, when each design serves one part (G07; L03, the
  environment, the impedance learning, the position control; G08);
- **from the framework or core design to what completes it**, when the later
  designs make the first one work (P05, the framework, the learning law, the
  condition for its convergence);
- **each item using the result of the one before**, when the work is a chain
  (the underwater hexapod: a force model, the motions defined with it, the
  criterion, the enhancement method).

The link shows in the content of the item. In FVIC the damping of the second
item is there "to reduce oscillations due to sudden stiffness changes", which
the first item brings, and the third gives the conditions for implementing
both. The core contribution stands where this order lets it be seen at once,
and it is told more fully than the supporting ones. Two items that rest on the
same design and bring the same change are one item. Three items are usual, and
the number follows from how many separate things are new.

Experiments become an item when the evaluation itself adds something, such as a
comparison or a platform the paper is known for; otherwise one sentence before
or after the list says how the method was validated.

## Claims and evidence

The strength of the verb follows the evidence: a property is "guaranteed" or
"proved" after a proof, a performance is "improved" after a comparison, and a
design whose effect was not tested separately is told by its role. The claim
also keeps the scope of its evidence, which published lists sometimes lose:
convergence to a neighbourhood told as convergence, a lighter computation with
no timing, a bounded closed loop told as a global approximation. Numbers and
the description of the trials stay in the Experiments.

The Abstract presents the method to every reader; the contributions tell peers
what is new in it. They share the core design and its name. The list adds the
assumption relaxed, the secondary requirement removed or the reason for a
supporting design, and leaves out the rest of the control chain.

## The outline

Write it in Chinese; the author confirms the core contribution before the
English is written.

1. **List what the Introduction has raised**: each limitation or need, with the
   methods it concerns and its cause, from the Introduction or, when that is
   not yet written, from the author's account of earlier work. Mark the ones
   this paper resolves.
2. **List what is new**, and mark each as own, borrowed or carried further.
   Join each with the limitation it answers. What answers the same limitation by
   the same design goes together; what is standard practice is left out.
3. **Name the core contribution** and say in one sentence what it relies on and
   what it changes. This sentence is the measure of the finished list.
4. **For each item** fix the design at the level above, the change, the evidence
   for the change, and whether the comparison has been made in the Introduction
   or belongs in the item.
5. **Order the items** and write down what each takes from the one before.
6. For each item, choose the sentences in `../examples/contributions.md` with
   the same function: K09 by the kind of change, K01, K02, K10 and K11 for a
   whole list, K03 for a paragraph, K04 to K08 for an item set against or built
   on earlier work.

## Writing

One plain lead-in sentence opens the list ("The main contributions of this
article can be summarized as follows."). An item is one sentence when the design
and its change fit together naturally, and two when the second gives what
follows from the first or what makes it work. Most items in the exemplars take
between 25 and 45 words. All items share one grammatical form, with the design
as the usual subject, and one design keeps one name through the list, the
Abstract and the Introduction. In an Introduction, the lead-in and the items
also follow [introduction.md](introduction.md).

**As a paragraph.** A letter, or a paper with one central contribution, can
state it in a paragraph: what the closest work does, what it cannot do and why,
the idea of this paper, the design, and what it makes possible. It can grant
what is shared with the closest work before the difference (K03), or say why
the task is more than a combination of two known methods, when the two goals
pull against each other (B03 in `../examples/body.md`).

## Check before delivery

1. **Alone.** Read only the list. Say what each item does, what it changes and
   how the items belong together. Then compare with the sentence of step 3.
2. **Against the Introduction.** Each item answers a limitation that is stated
   there, in recognizable words, and each limitation the paper claims to
   resolve has its item.
3. **Against the material.** For each "such that", "thus" or "by", the first
   half really brings about the second. Each change is supported in kind, object
   and scope, and nothing borrowed reads as new.
4. **Against the exemplars.** Set the list beside the closest whole list in
   `../examples/contributions.md`: how much each item says, how concrete the
   design and the change are. Then polish the English with
   [../expression.md](../expression.md).
