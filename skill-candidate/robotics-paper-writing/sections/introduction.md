# Introduction

The Introduction makes a peer want this paper's design before it appears. A
reader who finishes it can say why the problem matters, how far the closest
work goes and what this problem still needs from it, and why the design of this
paper is what supplies it. The contribution list then reads as the answer to
needs the reader already has.

This guide comes from a close reading of about 25 published introductions.
P17 is the main model for organization and expression; P05, Fuzzy2023 and
ESO2017 supplement it. Their complete paragraphs are in
`../examples/introduction.md` (cards N01–N18) and are read while writing.

## The line of argument

Every need the paper answers is told by four facts that fit each other:

1. **What the problem requires.** A property of the task, stated concretely.
2. **How far the closest work goes** toward it: its method and what this
   achieves.
3. **What is still missing**: the condition, the information or the result on
   which the closest work and the requirement part.
4. **What the design does in that place**, and the fact that lets it work.

P05 shows the line over a whole Introduction. Surface operations need the arms
to slide along the object; earlier coordination methods regulate force and
position "under the assumption that the object is firmly held", so relative
motion becomes the subject. The methods that treat relative motion assume that
the dynamics "are fully available", so approximation becomes the subject. The
adaptation of the approximators makes the tracking errors converge but not the
weights, which would need strong excitation, so the composite law and its relaxed
condition arrive as the answer. Each paragraph starts from what the one before
left missing.

One need is the main one: the need that the core design answers. It gets the
most space and the clearest statement. The reader should be able to point to
the sentence that says what the closest work lacks for it, before the first
sentence that says "we develop".

## Finding what the closest work leaves open

**Which work is closest.** It is the one of which a reviewer would say "this has
been done": it shares with the design the task and the quantity that is learned,
estimated or controlled, or its structure. It may be the author's own earlier
paper. It gets the fullest description, and the need is stated against it by
name; the contribution that meets this need compares with it again. If it
appears only in passing, the reader meets a problem called open just after a
work that seems to solve it.

**What to look at.** Describe each of the closest works by what the material
says of it, and set it beside what the problem requires. The first fact on which
the two part is the difference:

| Fact about the earlier work | How exemplars state it |
|---|---|
| What it assumes about the task or object | "were developed under the assumption that the object is firmly held by the robotic arms" (P05); "derived for the first-order system and can not be directly used for some second-order systems" (G10) |
| What it must know, measure or collect | "the assumption that the robot dynamics are fully available" (P05); "required considerable demonstration data for training" (P17) |
| What it learns, adjusts or gives out | "have only utilized the DMPs model to encode movement trajectories" (P01) |
| Which part of the situation it covers | "do not consider a human operator" (P11) |
| What it establishes | "only uniformly ultimate boundedness of the tracking errors was proved and the convergence of the estimated weights was not guaranteed" (P02) |
| How it is run | "generate impedance trajectories in an offline manner, which is suitable for structured tasks" (G10); "study trajectory learning based on a time period" (G02) |
| What it costs to compute, or what its structure can express | "limited practical applicability because of its computational complexity" (sensitivity-aware MPC, T-RO 2025) |

**State the limit with the fact that causes it.** Say first what the work
achieves. Then give the fact about it that matters here (what it assumes, needs,
computes, can express or establishes), and write directly what follows from this
fact in the present problem: "only uniformly ultimate boundedness of the tracking
errors was proved and the convergence of the estimated weights was not
guaranteed [...] This may lead to slow convergence speed and longer weights
training process" (P02); "These models apply only to ground robots with
point-contact legs" (P18). The reader sees at once what is lacking and why, and
the authors of the cited work would accept the account.

The limit can also come from the task. G02 turns to a robot and a person who
carry an object together: the person cannot repeat the motion at the same speed,
but the path stays the same. After this scene the remark that earlier works learn
"based on a time period" needs no further comment. This is the natural way when
the requirement is less familiar to the reader than the methods are.

What keeps the account true is the link between fact and consequence:

- The fact is in the material, and the consequence follows from it by a reason a
  peer can check. Consequences for the author's own task may be derived in this
  way and need no further source. A consequence with no such fact behind it is
  not written; if the comparison with the closest work turns on it, the author
  is asked.
- The strength fits the derivation: what an assumption excludes "cannot be used"
  there; what it only makes harder "may" degrade.
- A judgment such as "complicated" or "conservative" is replaced by the fact
  behind it: what has to be computed, tuned, known or repeated.

**When the closest work already does what is required**, or the material shows no
fact on which it falls short, it is a foundation, and saying so makes the paper
more credible. Say what is taken from it and give the paper's own principle with
what this makes possible: "Different from the above works of reinforcement
learning, the environment dynamics are described explicitly in this paper so
that it is possible to obtain the gradient of the defined cost function" (L03).
For the author's own earlier method, say how far it goes and what stopped it
(G03: "can adapt to various environments", but an obstacle "can lead the force to
increase").

**When each of several works holds one piece of the answer**, say what each
provides, then why this problem needs them together and what stands in the way of
simply joining them. P11 names the obstacle, a conflict between the two aims
("contact stability is guaranteed at the expense of the maneuverability, or
vice versa"); P17 names the match, stable motion representation on one side and
features of several demonstrations on the other. A work that has already joined
them is the closest work and is treated as such.

A sentence about a group is true of every work it cites, in its praise as in its
limit. A reference whose subject does not support the statement is left out and
reported to the author.

## What the parts do

**Opening.** From the value of the field to the specific problem in one or two
paragraphs. Each step narrows by a reason: P17 goes from manufacturing to
products that change quickly, to robots that must adapt, to learning from
demonstration, to motion modeling. The object the paper really studies, with the
condition that makes it hard, is in view by the second paragraph.

**Earlier work.** Each paragraph treats one class of methods, one difficulty or
one requirement, named in its first sentence. When there are several classes,
one sentence lists them before they are taken up in turn. A concept on which the
argument rests is defined in a sentence where it first matters, as P11 does with
maneuverability. The works in a paragraph are chosen because together they show
one thing: an ability the design will use, or a limit it will remove. The ones
closest to the design get their mechanism; the others share a sentence or a
citation bracket. A paragraph need not end in a gap: P17 N04 ends with the
abilities of two classes of methods, and the design that combines them follows.

**The order of the needs** follows the problem. When one need arises from the
answer to another, they form a chain (P05). When a complete answer needs two
abilities, each has its own paragraph and they meet in the objective
(Fuzzy2023). When the second part of a system works on the output of the first,
the passage between them says so ("The imitation performance of robots also
depends on the accuracy of the trajectory tracking controller", P17).

**A single design** of the paper that is brought in among the earlier work, when
its reason is complete, takes one to three sentences: what it does, on which
object, and the fact that makes it work. P17: "the nonlinear function of DMP is
modeled with GMM and its estimate is retrieved through GMR", which "enables the
robot to extract more features of the motions from multiple demonstrations".
Algorithm steps, control laws, network details and parameters stay in the
Method.

- *A single coupled design*, whose parts cannot be motivated one by one, needs
  its difficulty explained before its solution: what depends on what, and which
  available quantity breaks the dependence. The tools then enter by the role
  they have in that solution.
- *A system of many modules* is not told module by module. Group the modules by
  the need they answer; two or three needs carry the Introduction. A module
  with no need of its own is mentioned with the design it serves or left to the
  Method.
- Survey, limit, formulation and solver in one paragraph hide each other. Give
  the limit and the design separate paragraphs when each needs more than a few
  sentences.

**The approach of the paper.** When all needs have been told, a paragraph says how
the paper meets them as a whole, before any contribution is listed: the objective,
the core idea, why this idea supplies exactly what was missing, and how the parts
work together. P11: "Our idea is to maintain the robot's maneuverability by
inferring the human intent while only introducing additional impedance to deal
with the environmental disturbance". A paper with one core design gives it about
four to eight sentences, since this is where the reader is won for it; when the
designs have already entered one by one, two or three sentences that join them are
enough (N07 and N08). Steps, equations and parameters stay in the Method.

**Closing.** The contributions follow, as numbered items `1)`, `2)` … after a
lead-in or as a paragraph, written by [contributions.md](contributions.md). The
paragraphs before the list explain each limit and its cause; the item states the
design and its effect, and recalls a limit only where the novelty needs the
comparison. Many papers state the contributions without a list, in a paragraph
that continues the approach.

**This study's experiments stay out**: tasks, benchmarks, comparisons,
observations and results, also as motivation (a requirement of the author). What
earlier work achieved is reported with its conditions. A benefit whose only
support is an experiment is told by what the design does.

## How much

The length follows the number of classes of methods that have to be compared.
With the related work inside the Introduction, most journal papers take 800 to
1300 words before the list, in five to eight paragraphs; long T-RO papers that
compare several classes of methods or criteria take 1400 to 2100, often under
subheadings. With a separate Related Work section the Introduction has about 500
to 600 words in three paragraphs and keeps only the routes and their main limit.
The space goes where persuasion is needed. In P17 the opening has about 90
words, motion representation and learning from several demonstrations about 410,
the first design 130, the control need 190, its controller and the link between
the two parts 115, the framework 100. What earlier work can do and under which
condition is told fully; the role of a design is told once.

## Writing

1. **Settle the facts, in Chinese.** Write what the problem requires and why.
   Name the closest work for each main design. For each of the closest works
   write its setting, inputs, what it adjusts or gives out, what it establishes
   and how it is run, with the place in the material; leave a blank where the
   material is silent. Mark where each parts from the requirement. Write the
   core design and the fact that makes it work.
2. **Fix the line.** State the main need by the four facts above, then each
   other need. Check that the missing fact and the design meet at the same
   point. If they do not, the comparison is the wrong one or the design
   answers another need. A need the material does not support goes to the author.
3. **Outline the paragraphs**: for each, its one subject, what it takes from
   the one before, what the reader knows after it, and the exemplar card of the
   same function. The author confirms the outline; when the author is not
   available, go on and list the choices made.
4. **Write paragraph by paragraph** from the English of the chosen card,
   keeping its constructions and replacing all of its science
   ([../SKILL.md](../SKILL.md), step 3).

## Check before delivery

1. **As a peer who has only the page.** Say what the paper solves, what the
   closest work lacks for it and why the design is needed. Point to the sentence
   for each. For every one of the closest works, find where the text answers
   "why is it not enough here, or what does this paper take from it?", and see
   that the contributions agree.
2. **Reading only the first and last sentence of each paragraph**, the line of
   argument is still there, and each paragraph takes up something the earlier
   ones left. Every limit that is stressed is met by a design.
3. **Against the material.** Take the statements about earlier work one by one,
   with the general statements that follow them, and point to the words of the
   material that hold each fact, for every work cited, and check that each
   consequence follows from the fact beside it. What fails is corrected or
   removed. Each ability claimed for the design has its evidence.
4. **Against the exemplars.** Set the draft beside P17 (N01–N08): how long it
   stays with each need, how concretely limits are named, how briefly designs
   are told. Then polish the English with [../expression.md](../expression.md).
