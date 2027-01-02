# Experiments

The Experiments make a peer believe what the Method claims. A reader who
finishes them can say which claims were tested, under which conditions and
against what, how large the effect is, why it occurs, and how far the conclusion
reaches. Simulation, robot experiments and the discussion of their results are
written by the same principles.

This guide comes from a close reading of the experiments of about 30 published
papers. E01–E18 are listed in [../examples/experiments.md](../examples/experiments.md),
which gives sentences by function and two complete passages; they are read while
writing. Points marked *(author)* are settled requirements of the author.

## What the section tests

Each subsection answers one question that the Method raised: whether the tracking
error converges, whether the learned skill generalizes, what a module adds,
whether the contact stays safe. List the claims of the contributions and the
theorems first, and give each the experiment that tests it and the metric in
which the effect would show. E11 states its questions and answers them one by
one; E17 goes from convergence to generalization to robustness; E13 assigns each
module to a subsection.

The common order is platform and task, compared methods and parameters, results by
question, and a closing statement. Among the results, a later subsection is
understood from the earlier ones: simulation before robot, an undisturbed case
before a disturbed one, a spring before a person (E17, E15, E14). Each opens with
what it examines beyond the one before, and states only what changes: "the same
cases and parameters as those in Section IV-B, except that …" (E17). When
simulation gives way to the robot, say what the new experiment is for and how its
metric differs, for instance because no nominal motion is available for comparison.

## What is shown at length, and what in a sentence

Space follows the questions. For each subsection choose the one or two figures or
tables that answer its question, and give this comparison everything a reader needs
to be convinced, in one paragraph or several: the condition, the main difference,
the few values that show its size, the cause, and the judgment that follows. In
published papers the longest paragraphs (about 190 to 430 words) belong to this
core comparison; an ordinary result paragraph has 100 to 180.

The other figures support it. A control input, a weight, a bounded signal or a
second axis takes one to three sentences that say what it confirms. A figure for
which no such sentence can be written is left out. When several cases behave alike,
one is drawn and called representative, and the rest go to a table, a statistical
plot, a note or a video; E03 shows one subject in detail and then all subjects.

Outward behaviour (trajectory, error, force) usually comes first, and the inner
quantities (stiffness, weights, estimates, gains) then explain it (E06, E08,
E09). The opposite order serves when the inner quantity is what was designed and
its effect is the question (E12).

## A result paragraph

It leads the eye from a figure to a judgment: what the figure shows, the difference
that matters, its cause, what it means for the claim.

- **The figure** can be the subject of the sentence or stand at its end. What is
  seen in it follows at once: "Figs. 11–15 show that …" (E08).
- **Values** are chosen for the conclusion. The size of every "better" can be seen
  in the figure or table that the sentence points to; the text repeats the values on
  which the judgment rests, next to the comparator and the condition: "… only 19.19%
  higher than that of LQR, whereas the other two methods show increases of 72.44%
  and 51.70%" (E15). A paragraph that reads out every curve hides the one that
  matters.
- **The cause** follows the phenomenon it explains and is a mechanism of the method
  or something the comparator lacks, if possible by reference to its equation (E10,
  E14). Not every observation needs one: the differences that carry the claim do.
- **The comparison** keeps both methods in one sentence or in adjacent ones, with
  the same metric and condition (E14, E15).
- **The close** of a subsection states what its evidence supports, and no more:
  "In summary, compared to …" (E17).

**The data decide what is concluded.** First write what the data show, and limit the
conclusion to where it holds. Then give a cause that agrees with all of the data.
One that an equation, another curve or an ablation supports is stated directly; one
that was not tested is marked by *may*, *likely* or *probably* ("probably due to",
E02). Without a suitable cause, the phenomenon stands alone. An unexpected result is
reported as a finding: E07 calls it "an interesting point" that one demonstration
gives a more accurate reproduction than all of them, explains it, and shows on
another trajectory what all demonstrations are good for. When an explanation or a
percentage in the author's material disagrees with the table, the table is
followed in the text, and the disagreement is listed for the author outside the
manuscript.

**An unfavourable result** is stated, then explained, then bounded. E12 reports a
larger tracking error during contact, traces it to the low stiffness and damping,
and shows the smaller contact torque obtained in exchange. In E17 the impedance of
the proposed method changes more abruptly; the cause is given and its small effect
on force and position shown. Silence about a visible peak costs more trust than the
peak.

## Comparisons and parameters

- The reader must be able to see that the comparison is fair: the same
  environment, trajectory and initial values, and how each baseline was tuned (by its
  original settings, E07; by the same procedure as the proposed method, E14). Each
  method is tuned fairly for itself; equal learning rates are not required, and the
  basis of the tuning and the results under larger parameters are disclosed
  *(author)*.
- Parameters shared by the whole section stand in the setup; those of one task open
  its subsection. The same parameters kept across tasks are themselves evidence
  that no retuning is needed (E16).
- A sensor that only records and does not enter the controller is named as such (E14,
  E16).
- **Ablation.** One module is removed or replaced and the rest kept, and the text says
  how the variant was obtained (E12 fixes the weights, which gives constant
  impedance). Its loss is attributed to the missing module. If two things changed,
  the effect belongs to both. The same module added to the baseline and removed
  from the proposed method should change the result by similar amounts, within a
  factor of about 1.5; otherwise another difference has entered and is found before
  writing *(author)*.
- **A parameter study** says why the parameter is varied, then the trend with its
  turning point or saturation, then what this means for choosing it.
- **Computation time**, when real-time use is claimed, is set against the control
  period, with the source of the extra cost (E07, E13).
- **Experiments with people** give the number of participants and the relevant facts
  about them, consent or ethics approval, practice, repetitions and the order of
  conditions; the statistics name the test and its p-value, and a representative
  subject is kept apart from the group result.

## Discussion

A discussion, as a section or as closing paragraphs, is written when something
remains to be said that no single result says: how the mechanism differs from
existing methods, under which conditions the method is useful, how far it may
carry, why simulation and experiment differ. It interprets and does not report
the numbers again. The premises and the limits that matter to a user get a
paragraph here when they need explaining (E16 p.10, E01 p.9). A paper without such
content goes directly to the conclusion.

## Figures and tables

- A figure answers one question. Panels that form a chain (scene → control action →
  result) belong together (E15, E16); one metric per figure also serves when each
  metric is a question of its own.
- Colors, line styles and method names are the same throughout; legends or captions
  explain them. Captions say what each panel shows and from which run or average it
  comes, and panel numbers in the text agree with them.
- Curves give the trend, a table gives the quantitative summary; an important
  comparison has a summary table (E12 Table I, E15 Table IV).
- Filtered signals may be drawn alone; a value in the text agrees with the figure in
  its run, iteration and filtering *(author)*.
- A full-width figure fills its row (1×3, 1×4, 2×3, 2×4). Timing takes a small
  table, a single-column figure or the last panel of a comparison; photographs of
  the setup stand alone or as panel (a).

## Language

Plain sentences with the quantity, the direction and the comparator: "nearly 70%
lower than the case of the NNLC controller" (E08). Causes are joined by *because*,
*due to*, *attributed to* and a mechanism. An unfavourable result often begins with
*Although* or *However*. Words such as *very well*, *excellent* or *superior*
carry no information beside a figure; the difference itself does.

## Writing

1. In Chinese, list the claims to be tested; for each the experiment, the metric, the
   figure or table that answers it, and the supporting figures. Recompute every
   percentage and check every explanation against the raw data before using it.
2. Outline the subsections: the question, what is new against the one before, the
   core comparison and its cause, what each supporting figure confirms, what is left
   out and where it goes.
3. Write from the exemplar passage of the same function ([../SKILL.md](../SKILL.md),
   step 3).

## Check before delivery

1. Each main claim has its experiment, and a reader can point to the sentence that
   gives its condition, its comparator and its result.
2. The core comparison has the most space; no supporting figure has a paragraph of
   the same weight.
3. Every value can be found in a figure or table, obtained in the same way
   *(author)*; every cause agrees with all of the data, and untested ones are
   marked.
4. Unfavourable results have their cause and extent. Tuning and matched conditions
   are stated. An ablation changes one thing.
5. Names of methods, panels and conditions agree between text, captions and tables.
   Then polish with [../expression.md](../expression.md).
