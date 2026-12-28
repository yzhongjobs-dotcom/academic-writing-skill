# Abstract

Many readers see only the abstract, and it is written for every reader of the
field, not only for specialists of the method. The proposed method is its
subject: the reader learns what is proposed, why it is needed, which idea makes it work, what
it therefore achieves, and what shows this. A good abstract lets an expert say
"it achieves this by that" after one reading, and makes the expert want to see
how.

This guide comes from a sentence-by-sentence reading of 60 abstracts: 37
co-authored by Yiming Jiang, Chenguang Yang or Yanan Li, and 23 by others. The
record and the counts are in `../../../优化交接_20261210/范文精读/摘要/`. The
English for each sentence comes from `../examples/abstract.md`.

## Parts, in order

| Part | What it says | How much |
|---|---|---|
| Opening | The method, for which object and task, under which difficulty; or first the problem that calls for it | 27 open with the method; 33 open with the problem, and 30 of these reach the method after one to three sentences |
| Difference | The difference that the core design makes: what in the existing way of working causes the difficulty, and what this method does instead | Always present. After a method opening it is a sentence of its own in 6 of 27; in the other 21 the opening already names the difficulty that the core design answers |
| Method | The core design with its key idea and what it brings; each other design the claim depends on, with the need it answers | One sentence for each design the claim depends on; 44 of the 60 need at most three |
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
- The core design, usually one, also gives its **key idea** and **what it
  brings**: which information it uses, or what it changes in the structure of
  the problem, and therefore which limitation is removed or which property is
  gained (P05, "an integration of the historic data of NN regression such that
  information of the estimate error can be utilized to improve the
  convergence"). Of the 25 abstracts that state a key idea, 21 also state an
  advantage; of the 11 that stop at roles, 5 do. A sentence that says only how
  the core design is formulated reads as a description; the reader accepts the
  novelty when the sentence also says what the formulation makes possible.
- Each part is told in the words of the reader of the abstract: the physical
  quantity, the information or the structure it acts on (P05, "information of
  the estimate error"; P09, "adapting the impedance and force"), not the names
  of the formulation (a regressor matrix, the constraint of an optimization
  program, an index on the system structure), which the Method introduces. One concept, once
  named, is carried through the abstract under the same name.
- The **guarantee** and the **evidence** are told as conclusions: the property
  by its name ("semiglobally uniformly ultimately bounded", "practical fixed-time
  convergence"), the experiments by what they establish about the core claim.

Why a design is needed belongs to the abstract; how it is built belongs to the
later sections: equations, update steps, the inputs of an update law, solvers,
derivations, parameters, the assumptions of a theorem and the details of the
trials. A condition enters when relaxing it is itself the advance (G01, "under
interval excitation that is much weaker than persistent excitation").
Comparisons with particular papers stay in the contribution list, where
Fuzzy2023 gives the relaxed assumption on its weight estimates.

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

The method reads as an argument when a reader who has only the sentences so far
could say why the next design is this one. The English itself supplies three
things:

- **The need**, which comes from the task, from a property of the problem, or
  from what the previous design leaves open. Half a sentence in front of the
  design usually carries it: "To ensure the stability, a minimal complementary
  input is designed" (G10); "Considering the uncertain dynamics of the robot, an
  adaptive control algorithm integrating neural networks is employed" (Spatial
  iterative control). For a need the field knows well, the purpose may
  follow the design instead ("to compensate for the unknown dynamics", AUV
  neural control).
- **The ground of the need**, when the field would not supply it: which quantity
  depends on which, or why the usual way fails here. It comes before the design.
  G02 first says that the predefined trajectory generates an interaction force,
  so a law that updates the trajectory to reach a desired force is expected; K16
  first says that the standard analysis is not valid for impedance parameters
  that vary over time, so a new stability constraint is expected.
- **An answer to that need.** The design acts on the quantity in which the need
  was stated, and every difficulty the abstract names is taken up by one of the
  designs. ESO2017 names unmeasured velocities, unknown disturbances and
  uncertain hydrodynamics; its observer estimates the first two, and its adaptive
  gain estimates the bound of the uncertainties.

The core design comes as early as it can be understood (P05, P09), and the other
designs follow the order in which each uses the result of the one before (P17,
G10). Repeating the name of the object handed over links two sentences more
clearly than a connective.

## The outline decides the content

The amount of content is decided here, before any English. Write it in Chinese.

1. State the core claim in one sentence: the difficulty, what is proposed, its
   key idea and its main advantage. Difficulty and key idea fit each other as
   question and answer.
2. Mark each part of the method as borrowed, own or core, which sets its depth.
3. Lay out the sentences: the opening; the reason, as a sentence of its own
   unless the opening already states the cause that the core design answers
   (naming the difficulty alone does not give the cause); the core design in one
   or two; each other design the claim depends on in one; the guarantee; the
   evidence. Write each design as a chain, "need (with its ground) -> design ->
   what it brings", and read the chains in order: each need follows from what
   stands before it, and each design answers its need. A sentence that gives the
   ground of the next design is part of the argument; without it the designs read
   as a list. A borrowed tool has no chain of its own: it is a clause of the
   design it serves, or it is left out.
4. Each sentence carries one design or one step of the argument. When the
   material asks for more than about 200 words, keep the chain from the difficulty
   through each design, and the decisive evidence: the result that shows the key
   idea at work, with the condition that tests it. Remove the rest in this order:
   the names and internals of borrowed tools (an optimizer, a solver, a filter),
   how a design is formulated or solved, phrases that only announce a method of
   proof or a structure ("Through Lyapunov's theory", "In the outer loop" when
   the order already shows it), then secondary findings. Do not merge sentences
   to save words: two plain sentences read faster than one dense one.
5. For each sentence, give its function, its content, the evidence behind it, and
   the A09 sentence with the same function that it will follow. The need and its
   ground are content, in the words the English will say, not a note beside it.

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
2. **Against the core claim.** Read the English alone, without the outline.
   Confirm that the difficulty, the core design with its key idea and what it
   brings, and the decisive evidence are all on the page and linked. At each
   design, stop before it and point to the words from which a reader would expect
   it; when the words are missing, or lead to a different design, repair the
   sentence that should have prepared it. Ask of each remaining sentence what the
   reader would lose without it; content whose loss changes nothing returns to
   the later sections.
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
