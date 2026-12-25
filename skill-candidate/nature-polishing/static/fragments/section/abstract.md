# Section: Abstract

Many readers see only the abstract. The proposed method, or the main finding, is
its subject: the reader learns what is proposed, why it is needed, which idea
makes it work, what it therefore achieves, and what shows this. Follow the journal where it requires
a strict format (see the loaded `journal/*.md` fragment).

## Polishing priorities

Read the draft once as such a reader and state the core claim in one sentence.
Then judge the draft against that claim, content first:

- **The novelty.** The difficulty, the key idea that answers it and the main
  advantage are on the page, stated concretely, and all three concern the core
  design.
- **The depth.** An established tool is told by its role, a design by the
  property it brings, the core design also by its key idea. Computation steps,
  proof detail and parallel results go back to the later sections.
- **The chain.** Each design answers a need already on the page. Supply a missing
  link in the sentence where it belongs, and bring the method forward when the
  background delays it.
- **The amount of content.** About seven sentences, which gives 150–180 words, with
  200 or the journal's limit as the upper bound. A longer draft carries content
  that the core claim does not depend on; return that content to the later
  sections, and keep the sentences that remain at natural length.

Preserve an argument that is already sound, and repair the affected sentence
group with the actual consecutive sentences, mature syntax and wording of a
matching reference, with author facts replacing its scientific content. The
draft's own order, method-first or problem-first, is kept when it works.

For robotics-centred abstracts, the logic is LS02 in the shared
`robotics-logic-skeletons.md`, and the English comes through
`robotics-writing-examples.md`: A09 gives actual sentences by function, and A06
is the default anchor for the language of the whole paragraph, with
A07/A02/A04/A05 as further main references. A
method contribution opens with the reference's actual form, `This paper proposes
…` (A06) or `This article presents …` (A07); correct an independently chosen
`We …` opening under this author style. For a discovery-centred argument, a
suitable order is
`precise problem/gap -> answer-enabling design -> main discovery -> decisive support/boundary -> implication`.

If the user asks to discuss the abstract first, give a short Chinese main line
with the intended emphasis and major inclusions and omissions. For a direct
drafting or polishing request, make the same decisions internally and proceed
without a confirmation stage.

## Evidence and guarantees

Both are told as conclusions. The evidence sentence names the platform or task
and the one finding that confirms the main advantage; findings that support the
same claim become one statement, and a second finding is given when the core claim
has a second part that needs it. A number is given when it is itself the main
claim or the reader cannot judge the finding without it.

`Numerical simulation results demonstrate …` (A07) is the default realization
for supported numerical findings, and `Experimental studies are also carried out
to …` (A04) for the purpose of an actual experimental study; a study purpose is
not a demonstrated result. Another approved main-reference realization may fit
the evidence and established style better.

A theoretical guarantee is given by the name of the property and the object that
has it. Choose the name and the finding so that they are true as they stand:
boundedness is called boundedness, the convergence of an estimator is stated of
the estimator, and a comparison names what was compared. Assumptions, gain
conditions, numbers of subjects and trial settings then stay in the sections that
report them; a condition enters the abstract when relaxing it is the advance.

## Delivery check

Load `../../../../nature-shared/core/abstract-delivery.md` and execute its
source-to-prose check before delivering the abstract: reopen the original
scientific material after reading the draft and revise from that comparison. A
fluent draft or a correct author note does not establish that the abstract
itself passes.
