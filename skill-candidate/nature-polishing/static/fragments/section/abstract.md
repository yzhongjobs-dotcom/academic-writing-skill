# Section: Abstract

Many readers see only the abstract. It gives them what they need to accept the
work: what question was addressed, how it was answered, what was found and why
that matters. Follow the journal where it requires a strict format (see the
loaded `journal/*.md` fragment).

## Polishing priorities

Read the draft once as such a reader and state the core claim in one sentence.
Then judge the draft against that claim, content first:

- **The chain.** The difficulty makes the core design necessary, and the design's
  information or action explains its effect. Supply a missing link in the
  sentence where it belongs.
- **The selection.** Each sentence helps the reader accept the claim. The core
  design has the most space; supporting parts and established tools are told by
  their role. Steps of an algorithm, routine tools, proof detail and parallel
  results that the claim does not need go back to the later sections.
- **The length.** 150–200 words unless the journal sets a limit, reached through
  the selection above.

Preserve an argument that is already sound, and repair the affected sentence
group with the actual consecutive sentences, mature syntax and wording of a
matching reference, with author facts replacing its scientific content. The
draft's own order, method-first or problem-first, is kept when it works.

For robotics-centred abstracts, the logic is LS02 in the shared
`robotics-logic-skeletons.md`, and the English comes through
`robotics-writing-examples.md`: A06 is the default language anchor, with
matching main passages from A07/A02/A04/A05 and local supplements as needed. A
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

State the finding that supports the core claim, with the platform or task that
delimits it. Results that support the same claim are given as one conclusion;
a second finding stays when it supports a different part of the claim or
changes its boundary. A number stays when it is itself the main claim or the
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

Load `../../../../nature-shared/core/abstract-delivery.md` and execute its
source-to-prose check before delivering the abstract: reopen the original
scientific material after reading the draft and revise from that comparison. A
fluent draft or a correct author note does not establish that the abstract
itself passes.
