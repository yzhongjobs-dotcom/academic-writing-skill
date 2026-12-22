# Section: Abstract (writing)

Many readers see only the abstract. It gives them what they need to accept the
work: which problem it solves, why the core design or finding solves it, and
what shows that it does. Everything else belongs to the later sections. A
working abstract may be drafted early from supported author content; align the
final abstract with the actual results, guarantees and boundaries.

## Deciding the content

Write one sentence, for yourself, that states the core claim. Then choose what
the reader needs in order to understand and accept it: the difficulty that makes
the design necessary, the design with the information or action that makes it
effective, and the strongest evidence. Distinguish the proposed design from the
established tools it uses. A supporting part is named by its role; a detail that
is accurate but does not change whether the reader accepts the claim stays in
the Method or the results.

Read the chosen content as a chain: each sentence takes up the object or the
question left by the one before it, so that the design arrives as the answer to
the difficulty. When a link is missing, state it in the sentence where it
belongs.

Aim for 150–200 words unless the journal sets a limit. Length comes from the
choice of content, so a draft that runs over is shortened by taking out the
content its claim does not need.

If the user asks to discuss the abstract first, give a short Chinese main line
with the intended emphasis and major inclusions and omissions. For a direct
drafting or polishing request, make the same decisions internally and proceed
without a confirmation stage.

## Robotics-centred abstracts

Settle the logic with LS02 in the shared `robotics-logic-skeletons.md`, then
write with the actual English selected through `robotics-writing-examples.md`:
A06 is the default language anchor, with matching main passages from
A07/A02/A04/A05 and local supplements as needed. Choose the main reference by
the scientific relationships, adapt its content choices and consecutive
sentence logic while composing, and use its mature syntax and wording directly
where they fit, with all scientific content replaced by the author's.

Method-first and problem-first openings are both available. For a method
contribution, open with the reference's actual form, `This paper proposes …`
(A06) or `This article presents …` (A07), adapted to the author's method,
object, task and conditions. Name each later scientific object directly.

## Discovery-centred and technical abstracts in other fields

For a discovery-centred argument, a suitable order is
`precise problem / gap -> answer-enabling design -> main discovery -> decisive support / boundary -> implication`.
For ML, CV, materials or method-heavy manuscripts, `references/abstract.md`
gives templates and examples for `challenge -> contribution`,
`challenge -> insight -> contribution` and `multiple contributions`. These are
options; the author's content decides.

## Evidence and guarantees

State the finding that supports the core claim, with the platform or task that
delimits it. Results that support the same claim are given as one conclusion;
a second finding is added when it supports a different part of the claim or
changes its boundary. A number is given when it is itself the main claim or the
reader cannot judge the finding without it.

`Numerical simulation results demonstrate …` (A07) is the default realization
for supported numerical findings, and `Experimental studies are also carried out
to …` (A04) for the purpose of an actual experimental study; a study purpose is
not a demonstrated result. Another approved main-reference realization may fit
the evidence and established style better.

Name a theoretical guarantee by its type and object, with the condition that
defines the contribution or without which the statement would mislead. Keep
theory, simulation and experiment distinct when combining their conclusions, and
keep an observed trend an observation.

## Delivery check

Load `../../../../nature-shared/core/abstract-delivery.md` for the source-grounded
delivery procedure. Preserve the working draft, then hand it and the original
author material to `../../../../nature-polishing/SKILL.md` and its declared
dependencies for a distinct Polishing pass. Do not label the working draft as
checked delivery or replace that pass with the drafter's assurance. If the
requested task is Drafting alone, return the working draft with that stage
identified; do not record a Polishing result that was not run.
