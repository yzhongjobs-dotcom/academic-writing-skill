# Abstract

Many readers see only the abstract, and it is written for every reader of the
field, not only for specialists of the method. The proposed method is its
subject: the reader learns what is proposed, why it is needed, which idea makes it work, what
it therefore achieves, and what shows this. A good abstract lets an expert say
"it achieves this by that" after one reading, and makes the expert want to see
how.

This guide comes from a sentence-by-sentence reading of 60 abstracts: 37
co-authored by Yiming Jiang, Chenguang Yang or Yanan Li, and 23 by others. The
English for each sentence comes from `../examples/abstract.md`.

## Parts, in order

| Part | What it says | How much |
|---|---|---|
| Opening | The method, for which object and task, under which difficulty; or first the problem that calls for it | 27 open with the method; 33 open with the problem, and 30 of these reach the method after one to three sentences |
| Difference | The difference that the core design makes: what in the existing way of working causes the difficulty, and what this method does instead | Always present. After a method opening it is a sentence of its own in 6 of 27; in the other 21 the opening already names the difficulty that the core design answers |
| Method | The core design: what it does, why that works and what it brings; each other design the claim depends on, with the need it answers | Follow the scientific argument across designs; 44 of the 60 use at most three method sentences |
| Guarantee | The name of the property that is proved | One sentence (16 papers), a clause of a design sentence, or nothing when the theory is not a contribution |
| Evidence | Platform or task, and the one conclusion that supports the core claim | One sentence in 44 papers, two in 10; the closing evidence sentence of the 37 has a median of 19 words |

Open with the method when the task and its difficulty are familiar to the field
(uncertain robot dynamics, unknown environments: P05, P09, P17, Fuzzy2023, G02,
G08). Open with the problem when the problem itself is what the reader does not
yet see, as when two goals conflict or a standard analysis fails (R13, G01, K16).
After a method opening, the second sentence is already a design or the
difference (22 of 27).

## Why this method

The difficulty on the page is the one that the key idea of the core design
answers, and it leads to this design rather than to its general class. It takes
one sentence or less, in one of three places: the difficulty named in the
opening; the difference, which gives the cause in the existing way of working
and what the new method does about it (G08, "Compared with the trajectory
iteration algorithm based on time domain, which requires maintaining a fixed
motion speed for each iteration, the proposed method can remove this
limitation"); or, after a problem opening, the problem itself (R13, where the
accuracy lost to the stability guarantee is what the learned certificate
recovers). When a paper differs from existing work in several ways, the abstract
uses the difference its core design makes.

The reason is complete when a reader who knows the other routes sees why they
do not serve. It covers each choice that an expert would question at first
reading: why this class of method, and why this design within the class. Every weakness named on the page is answered on the page: a
weakness that the method does not address, or that the evidence does not test,
is left to the Introduction. When the design follows from a property of the
problem (G08, a motion speed that cannot be kept fixed in each iteration), the
sentence that introduces the design says that property, so that the design
reads as its consequence.

## How deep each part goes

Depth follows importance:
- A borrowed tool is told by its **role**, in a clause of the design that uses
  it: what it is used for (P17, the RBFNN "to compensate for the effect caused by
  the dynamic environments").
- A design of the paper is told down to the **property** it brings, one that the
  theory or the experiments can confirm (Fuzzy2023, "such that the tracking
  errors will not violate the prescribed output constraints").
- The core design, usually one, is told as a short argument: **what it does**
  (the information it uses, or what it changes in the structure of the problem),
  **why that works**, and **what it therefore brings** (the limitation removed or
  the property gained). Why it works is a relation in the problem itself, in
  physical quantities, that an expert accepts as soon as it is read. It usually
  takes half a sentence: a unique minimum "is essential for" the energy function
  "to be a cogent stability certificate" (R13); the force is projected "into the
  redundant space of the visual task rather than the surface's normal space", so
  the geometry of the surface is not required (hybrid vision-force control); the
  historic data are integrated "such that information of the estimate error can
  be utilized to improve the convergence" (P05). Of the 25 abstracts that state a
  key idea, 21 state what it brings and 16 why it works. Without the reason, the
  reader has a design and a claim, and takes the step between them on trust.
- Each part is told in the words of the reader of the abstract: the physical
  quantity, the information or the structure it acts on (P05, "information of
  the estimate error"; P09, "adapting the impedance and force"), not the names
  of the formulation (a regressor matrix, the constraint of an optimization
  program, an index on the system structure), which the Method introduces. One concept, once
  named, is carried through the abstract under the same name.
- The **guarantee** and the **evidence** are told as conclusions: the property
  by its name ("semiglobally uniformly ultimately bounded", "practical fixed-time
  convergence"), the experiments by what they establish about the core claim.

Why a design works belongs to the abstract; how it is derived and computed
belongs to the later sections: equations, update steps, the inputs of an update
law, solvers, parameters, the assumptions of a theorem and the details of the
trials. A condition enters when relaxing it is itself the advance (G01, "under
interval excitation that is much weaker than persistent excitation"). Detailed
comparisons with particular papers and secondary technical benefits stay in the
contribution list, where Fuzzy2023 gives the relaxed assumption on its weight
estimates.

## The advantage

It is concrete, and it belongs to the design that produces it:

| Kind | Example | Place |
|---|---|---|
| A limitation or requirement removed | G02, "does not require repeating the interaction with the environment in time" | With the design |
| A stronger property | Semiglobal stability "extended to global stability" (Fixed-Time Neural Control) | With the design |
| A new ability | P09, "can deal with unstable situations that are typical of tool use" | With the design |
| Better performance | G03, "outperform conventional controllers in contact tooling" | In the evidence sentence |

One main advantage carries the abstract: the one that the key idea of the core
design produces. It is stated with that design, the opening may announce it, and
the evidence confirms it. A supporting design is told by its role or property;
its own advantages go to the contribution list. The comparison is with a class
of methods ("conventional", "existing"), never with a cited paper, and when one
sentence covers several classes the stated difference holds for each.

## What links the sentences

Find the relation that makes the designs work together. If one design supplies
what another needs, say what becomes available and what it allows the next
design to do. In P17 the motion model generates trajectories, and it is these
trajectories that the controller tracks. If two designs serve distinct needs
in the same task, make their roles clear against that task. In G03 changing
the reference regulates the interaction force, while adapting force and
impedance compensates for the interaction. In P05 the controller addresses
tracking and force control, and the neural network addresses the uncertainty
that remains.

Read from the task to the advantage. At the point where the reader could
ask why these designs belong together, give the property of the problem or
the information that connects them. Often it fits in the sentence that gives
the design its role. A shared scientific object can carry the argument across
several sentences. The details of how it passes between algorithms belong in
the Method.

## The outline decides the content

The amount of content is decided here, before any English. Write it in Chinese.

1. State the core claim in one sentence: the difficulty, what the core design
   does, why that works, and its main advantage. Difficulty and design fit each
   other as question and answer.
2. Mark each part of the method as borrowed, own or core, which sets its depth.
3. Lay out the argument from the opening to the evidence. Give the cause of
   the difficulty if the opening has only named it. Write the core design as
   soon as its purpose is clear. Where several designs are essential, state
   how they jointly deliver the advantage, choosing the relation above that
   fits the science. Give a supporting design its own sentence when the reader
   needs a separate reason or consequence to follow the argument. Otherwise
   give its role where it matters. Close with the guarantee when relevant
   and the evidence.
4. Each sentence carries one design or one step of the argument. At any length
   the abstract keeps the difficulty with its cause, the core design with why it
   works, and the evidence for the main advantage under the condition that the
   method was designed for. When the material asks for more than about 200 words,
   the rest gives way, in this order: the names and internals of borrowed tools
   (an optimizer, a solver, a filter), how a design is formulated or solved,
   phrases that only announce a method of proof or a structure ("Through
   Lyapunov's theory", "In the outer loop" when the order already shows it),
   secondary findings, then designs and theoretical results on which the core
   claim does not depend. Do not merge sentences to save words: two plain
   sentences read faster than one dense one.
5. For each sentence, give its function, the need or object it takes up, for a
   design why it meets that need, the evidence behind it, and the A09 sentence
   with the same function that it will follow. The need and the why are written
   as the English will say them.

Most of the 60 abstracts have 135–174 words (median 154); 200 words, or the
journal's limit, is the upper bound. The length follows from what the outline
keeps; a draft over the bound is cut in the order of step 4.

**Variant.** A paper whose contribution is a condition or an analysis spends
most of the abstract on the problem chain and gives the method in one sentence
with its distinguishing property (K16: five problem sentences, one
"state-independent stability constraint", p.1). A discovery-centred paper
follows `precise problem or gap -> answer-enabling design -> main discovery ->
decisive support or boundary -> implication`.

## Writing the sentences

Write each sentence from an actual sentence with the same function in A09 of
`../examples/abstract.md`, with all scientific content replaced by the author's.
A06 is the default anchor for the language of the whole paragraph, with A07,
A02, A04 and A05 as further main references.

A method contribution opens with the reference's actual form, `This paper
proposes …` (A06) or `This article presents …` (A07), adapted to the author's
method, object, task and conditions. Name each later scientific object directly.

The evidence sentence names the platform or task and the one finding that
confirms the main advantage; findings that support the same claim become one
statement, and a second finding is given when the core claim has a second part
that needs it. A number is given when it is itself the main claim or the reader
cannot judge the finding without it. Choose the realization from the evidence
sentences of A09 that fits the evidence: simulation results, experiments, or
both, and a comparison when one was made. A study purpose (`Experimental studies
are also carried out to …`, A04) is not a demonstrated result.

A theoretical guarantee is given by the name of the property and the object that
has it, chosen so that it is true as it stands: boundedness is called
boundedness, the convergence of an estimator is stated of the estimator, and a
comparison names what was compared. A necessary condition is stated only as
strongly as the theory proves it.

## Check before delivery

Read the draft as a new reader, then check it against the source, the
exemplars and the language. When the environment allows, run this check in a
fresh context that receives only the draft, the author material and this file.

1. **Against the author material.** Reopen the material. For each assertion,
   find its support and compare the category, action, object, scope and
   strength; narrow an overstated one by choosing the exact name or the narrower
   verb.
2. **Against the core claim.** Read the English alone. Confirm that the
   difficulty, the core design and the decisive evidence are on the page and
   linked, and complete from its words "this design brings its advantage because
   …"; missing words are written into the core design, with the room taken from
   a supporting sentence. Ask of each remaining sentence what the reader would
   lose without it; content whose loss changes nothing returns to the later
   sections.
3. **Against the exemplars.** Compare the draft with the one or two complete
   abstracts in `../examples/abstract.md` closest in type: the number of method
   sentences, how deep each design goes, and whether the novelty and the
   advantage are as concrete. A draft that goes one level finer than the
   exemplars is merged back to their level.
4. **The language**, as a separate polishing pass after the three checks
   above: reread the draft beside A06 and A07 sentence by sentence and run the
   check of `../expression.md`. For the abstract in particular: every term can
   be understood by a reader who has not seen the Method; one sentence holds
   one design or one step; the comparison is between like objects (a method
   with a class of methods, not with a device); the evidence sentence carries
   the one finding that confirms the main advantage and is not the longest
   sentence of the paragraph.

Repair what the checks find with the consecutive sentences of a matching
reference. Report outside the abstract only a scientific question the material
cannot settle.

If the user asks to discuss the abstract first, give a short Chinese main line
with the intended emphasis and the major inclusions and omissions. For a direct
drafting or polishing request, make the same decisions internally and proceed.
When polishing an existing abstract, keep an argument that is already sound and
its own order, and repair only the affected sentences.
