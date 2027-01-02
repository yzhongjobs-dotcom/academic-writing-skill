---
name: robotics-paper-planning
description: Decide what a robotics or control paper says before any prose is written. From the author's finished work (state of the art, problem, method, theory, results), settle the core idea, the real advance over the closest work, the method name, the line of argument and the section outline. Use for 提炼核心思想、凝练创新点、方法命名、确定论文主线、各章提纲. Not for writing or polishing prose (use robotics-paper-writing) and not for judging or redesigning unfinished research.
---

# Deciding the content and logic of a robotics or control paper

**Goal.** Turn finished research into one plan, from which a top-journal paper
can be written: what the paper's one idea is, what it adds to the closest
work, and what each section must make the reader accept. The plan contains
content and reasons. Sentences, paragraph order, length and wording belong to
`robotics-paper-writing`, which starts from this plan.

**Principle.** A strong paper is built around the insight that makes its result
possible. The problem is described so that this insight is needed, the design
carries it out, and the evidence tests it. Presenting the work well means
finding that insight and saying, with full force, what it makes possible. A
claim raised above the evidence reads as exaggeration, a list of everything
that was done hides the idea, and a mechanism stated without its consequence
leaves the reader to guess why the work matters.

Work in Chinese unless the author asks otherwise, with technical terms in
English. Read [examples/plans.md](examples/plans.md) before step 3: it shows
the chain of three published papers of different kinds.

## Step 1. Lay out what the work holds

Read all the material before judging any of it. Then make two tables.

**Results.** One row for each thing the work establishes: what it is; the
equation, theorem, figure or table that shows it; under which conditions; and
whether the part that produces it is the author's own, adapted, or borrowed and
from whom. Read what a design does from its equations and its tests. The name
the author gave it and the intention behind it are not evidence.

**Closest work.** These are the works of which a reviewer would say "this has
been done". They come from several sides, so go through the whole literature
material once for each: the same task; the same quantity learned, estimated or
controlled; the same structure of design; and, for every part that is adapted
or borrowed, the work its idea came from. The author's own earlier paper counts.
One row for each work:

| Field | Content |
|---|---|
| Achieves | what it can do, as its own authors would say it |
| Stops at | the condition, property or range beyond which this work goes on |
| Basis | *stated* in the material, *derived* from an equation there, or *unknown* |
| Parts at | which part of this work it touches, and the first point of difference |

Only a stated or derived stop may be used as a shortcoming, and it keeps its
strength: "rarely studied" stays rarely. Where the stop is unknown, write what
this work does and leave the other work's limit open; when the newness of the
core depends on it, it is a question for the author.

A statement about a group is true of every member. Check it member by member,
name the exceptions, and then deal with them by themselves: "except for [38]
and [40], these energy functions may have several minima", followed by what
still limits those two. The exceptions are usually the closest works, and the
argument is won there.

## Step 2. Find what made the problem hard

State what the task requires, in terms that do not mention the new method.
Then say how far the closest works go toward it, ending with the one that comes
nearest, and why that one stops where it does. The cause is a mechanism, something the author's design can act on. "Unknown",
"complex" and "rarely studied" are not causes.

Difficulties differ in kind, and the kind decides how the paper argues:

| Kind | The cause to state | Example |
|---|---|---|
| Two requirements conflict | what couples them, so that gaining one costs the other | guiding a robot easily and resisting disturbance from the surface |
| A premise does not hold here | the premise, and the fact of this task that breaks it | learning that repeats in time, with a person who never repeats the speed |
| An ability is missing | what information or relation earlier designs lack for it | stiffness that is copied from a demonstration but cannot be generalized |
| The parts of a system each fall short | what one part needs from the other | motion generation and the tracking that must carry it out |

Use the kind the material shows. A conflict is claimed only when the material
shows that one side really costs the other.

## Step 3. Identify the core

**The insight** is one sentence about the problem, which would remain true if
the method had another name: a relation, a condition or a change of view that
earlier work did not state or did not use. It has the form "because …, it is
enough to …" or "what matters is …, not …".

**The core design** is the one part of the work that carries the insight out.
List the candidates, usually the author's own or adapted parts, and test each:

1. Replace it by the ordinary alternative. Does the main result disappear?
2. Does it explain why the other parts are needed, or why they have this form?
3. Does it differ from the closest work at the point found in step 1?

The core passes all three. When two parts pass only together, the core is the
relation between them. A borrowed tool is not the core, although the way it is
used or what had to be changed for it may be. When no part passes, say so and
give the author the best candidate with what is missing. Do not create unity
by choosing a broader word.

**The chain.** Write five sentences, each needing the one before:
requirement → difficulty and its cause → insight → core design → what is gained.
The gain is stated at its full weight, as step 4 explains. Read the chain
backwards as well: if the design could be swapped for another without touching the first
three sentences, the cause or the insight is still too general.

## Step 4. State the advance at its full weight

The insight explains why the work is possible. Its importance lies in what it
opens, and that has to be looked for as deliberately as the insight. Go through
the results table again and write down:

- **the change for the field**: what could not be had before, or only under a
  requirement that is now gone. Write it as a step from the old state to the
  new one: semiglobal stability becomes global; a controller that adapts force
  and impedance now adapts its trajectory as well; generative models move from
  planning trajectories to physical interaction.
- **the hardest condition under which it was shown**: the real task, the
  disturbance, the case that was never trained, the user, the surface on which
  the usual method failed.
- **the contrast that matters to a user of the method**: against what is
  ordinarily used for this task, and then against the nearest variant, which
  shows where the improvement comes from.

Then make each candidate exact, because a strong sentence is the one a reviewer
will test:

- *Something is no longer needed.* Look for it in every stage of the work:
  training, reward, initialization, tuning for each condition, success
  criterion. Say at which stage it is no longer needed, and what is still
  given. A controller for tooling can need no model of the surface and still
  need the cutting speed; saying both makes the first believable.
- *Something is better.* List everything that differs between the two things
  compared. The gain belongs to all of it together, unless only one part
  differs.
- *Something holds.* Read the whole result: every subject, the beginning and
  the end of the curve, the quantity that the task is about. When a part of it
  would change what the reader concludes, the sentence says so as its scope:
  "in the first ten trials", "in two of the three subjects", "while contact
  lasts".

The strongest candidate that is still strong after this is the value of the
paper. It stands next to the insight in the one-sentence summary and in the
gain of the chain, and the advances below lead up to it.

For the core, and for each further part that is new in its own right, settle:

- **against whom**: every row of the closest-work table that touches this part,
  by reference, with what it already does at this point, including the source
  of a borrowed idea;
- **what changes**, as a principle and not as an added module;
- **what this makes possible**: a requirement removed, a property, an ability,
  or better performance, with the one result that shows it best;
- **where it applies**, as a positive scope: the class of tasks, systems or
  conditions for which it was built and shown;
- **how it serves the core**: it makes the core work, follows from it, or
  extends it.

Write the entry so that its "what changes" and "what this makes possible" could
stand in an Introduction: name the method and the object, then the change, then
its consequence with its scope. A sentence made exact in this way needs no
reservation beside it. What remains, such as a comparison that was not made, a
cost or an open doubt, is stated once in parts 7 and 9 and in the section of
the outline that discusses it.

Two to four entries are usual. Parts that are not new alone are joined to the
one they serve. The strength follows the evidence: a guarantee has a theorem
with its conditions; an improvement has a comparison; the effect of one part
has a test in which only that part changes, and otherwise belongs to the parts
together. "First" needs its exact scope and the author's confirmation.

A small change is stated as what it is, followed by what it makes possible.
When earlier work already holds the idea, say so, and place the advance in
what was needed to make it work here. When two known methods are combined,
state what stands in the way of simply joining them; if nothing does, the
combination is not the advance.

## Step 5. Name the method

The name is a familiar class of method with a modifier that states the
difference: a property (an energy function with a *unique minimum*), a
mechanism (*spatial* iterative learning), or an ability (a *reactive* policy).
Someone who knows the field should guess the insight from it.

Write three candidates, each with what it makes the reader expect. Drop those
that fit the closest work equally well, that list tools, or that promise more
than the evidence. Recommend one. An abbreviation is worth having when the
method is compared by name in figures and tables; otherwise the descriptive
phrase serves. If the author already has a name, keep it and report any
mismatch.

## Step 6. Plan the sections

**The line of argument** is the list of things the reader must accept, in the
order in which each depends on the last, from the requirement to the final
claim. It is the chain of step 3 with its supports added.

**The outline** gives each section and subsection a job on this line:

| Field | Content |
|---|---|
| Job | the one thing the reader accepts after it, as a full statement |
| Takes up | the earlier result or open question it starts from |
| Content | the items of step 1 it uses, by their place in the material |
| Weight | main, supporting, or brief |

- The core design has its own subsection, and it comes as soon as the reader
  has what it needs. Modeling before it contains only what it uses.
- Each advance of step 4 can be followed from the Introduction to one place in
  the Method and one in the theory or the experiments.
- Each experiment answers a question raised by a claim. The first question is
  whether the core does what the insight predicts, compared with the closest
  work or with the same method without the core.
- A result that no job needs goes to the appendix or is left out. List these
  with the reason.

## Step 7. Check the plan

Set the draft aside and take the place of a reviewer who knows the closest
work.

1. Read the one-sentence summary as an engineer from a neighbouring field, who
   sees it once and without the rest. They can say which task and which kind of
   method it is, what idea makes it work, and what can now be done. Then read
   it as the reviewer who has the results table: nothing in the table
   contradicts what the sentence leads them to conclude, and no stronger
   supported result has been left unsaid.
2. For every claim, point to its row in the results table. What has no row is
   weakened, removed, or put to the author. Conditions are still attached.
3. Raise the strongest objection ("this is [n] with a new module", "a simpler
   method would do"), once for each row of the closest-work table. The plan
   answers it with a fact, or records it openly. Every sentence about earlier
   work agrees with that table.
4. Follow the line of argument and ask at each step why the next one is needed.
   Then go through the sections: each has a different job, and no step is
   without a section.
5. Compare with the closest plan in the examples: is the cause as concrete, and
   is the insight as definite?

Repair what fails at the step it came from, then check again. In an environment
with separate agents, let one that has only the material and the plan do this.

## The plan

Deliver one file, `论文内容与逻辑.md`, in this order. Parts 1 to 6 normally fit
on two pages.

1. **一句话概括**: the task, the kind of method, the insight, and what it makes
   possible, in one or two plain sentences without symbols
2. **论证链**: requirement, difficulty and cause, insight, core design, gain;
   below it **研究现状**, the closest-work table of step 1
3. **实质进展**: first the value of the paper in one sentence, then one entry for
   each advance, with the five points of step 4
4. **方法名称**: the recommended name with its reason, and the other candidates
5. **全文主线**: the numbered statements the reader must accept
6. **章节提纲**: the table of step 6
7. **主张与证据**: claim, evidence, conditions, strength allowed, and the limits
   with the section that states them
8. **不进正文主线的内容**, with reasons
9. **需要作者确认的问题**: only those that would change parts 1 to 6

The author confirms parts 1 to 6. When the author is not available, mark the
choices made and go on.

**Handing over.** `robotics-paper-writing` takes the plan as settled. Its step 1
(the core point of a part) and step 2 (the outline of a part) start from parts
2, 3 and 6 and decide paragraphs, sentences and length. Part 7 bounds every
claim, and the name is used as given. When writing shows that a claim does not
hold or a step is missing, the plan is corrected here first, and then every
part that used it.
