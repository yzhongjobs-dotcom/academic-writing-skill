# Experiments and simulations

Use [the examples](../examples/experiments.md) for the English of a passage serving the same purpose. The complete paragraphs in §9 show how a comparison develops. Decide first what the reader can conclude about the method and why the evidence warrants it.

## 1. What the study tests

Let each subsection answer a question raised by the method. Choose the task, condition and measure that make the promised behavior observable. A change in contact force, for example, may require both the force trace and the motion that produced it. Use the opening to set up the questions the section actually answers. Distinguish what was observed, what the design predicts and what remains a possible explanation.

## 2. Organizing the evidence

### 2.1 The sequence of tests

Introduce the platform or simulation, task, settings, comparators and measures where the reader first needs them. A sequence can move from a simulated interaction to a robot test, a simple task to a harder one, or a single change to a combined task. Say which settings carry over and what changes. If several conditions change together, explain what new question that test can answer.

Use a representative run to show how a response develops and repeated runs or participants to show how far it recurs. Often the reader needs to see the trajectory, force or error before the impedance, estimates or gains that explain it. Spend the space on the evidence that distinguishes the claims. Combine routine settings, refer back to unchanged conditions and let a table carry repeated values.

### 2.2 Reading the result

Build the paragraph around the comparison that answers its question. Give the reference condition and the performance measure, then compare the two responses in the same interval or task. Use the trace to locate the change and the table to give its size. A first response, a learned response and a summary over trials can answer different questions. Give each its own scope. If a ranking changes with the condition, show where it changes before drawing the conclusion. See E03 and E12, complete paragraphs in §9.

Explain the observation while the reader can still see it. Trace a change in the output to the relevant setting, equation or signal. Where an internal variable is available, show whether it changed in the direction and at the time the explanation requires. A design may explain why an action was possible without explaining the size of the gain. Distinguish such a prediction from a measured effect. When evidence leaves several explanations open, report what happened and which distinction the comparison leaves open. A plausible reason grounded in the study may be given as such (E02). Close on the answer these observations support.

### 2.3 Comparing implementations and isolating an effect

Describe how each variant was obtained and which inputs, parameters and operations it shares with its reference. A comparison with another controller establishes the performance of the two implementations under those conditions. To attribute a change to one operation, compare versions that differ in that operation alone (E02, E12, E15). When several choices vary together, describe their combined effect. If a separate test isolates one choice, bring it next to the result it can explain. Use a common table where the metric and conditions match.

Where both directions are tested, compare the gain on adding a component to the baseline with the loss on removing it from the full method. The author's rough check is agreement within a factor of 1.5. Investigate differences in settings and interactions before interpreting a larger discrepancy.

### 2.4 Conditions and tuning

Say what the controllers share and how each was initialized and tuned. Include differences in prior information, signals available online, training data and opportunities to update when these affect the comparison. Identify sensors used only for recording. Attribute published settings, report any separate tuning procedure and make clear when gains were carried across tasks. Fair tuning can yield different learning rates. Give the basis for the choice and report what happened at larger settings when tested.

### 2.5 Unfavorable results and limits

Give a local loss of performance the same precision as a gain. Locate it in the trajectory or task, give the supported reason and explain its consequence. E12 relates a larger tracking error during contact to lower stiffness and damping, then checks the accompanying contact torque. A peak at a corner can be marked on the trace. Where settings leave room for further tuning or differ from an original implementation, qualify the comparison accordingly. State the relevant operating limits here or in the Discussion.

### 2.6 Computation time

Give the control period and the time available for the operation being timed. Identify the work included in a measurement and its unit of repetition. Compare the measured times or rates with the available interval and explain the additional cost where the evidence permits (E04, E07, E13). If a test also measures how timing affects control, connect the two results under their respective execution conditions.

## 3. Expression

### 3.1 Sentence functions

- Let the physical quantity or result carry the sentence. Cite the relevant panel beside it, or group figures that make the same point.
- Name the metric, condition and comparator close to the value. Use *lower than*, *higher than* and *whereas* to compare like quantities, stating the reference for a ratio or percentage.
- Use *because*, *due to* or *is attributed to* for a supported mechanism. Mark a plausible explanation with *may* or *probably*. Use *although* or *however* where the next observation limits the preceding result.
- To specify matching, use *the same … as*. For a variant, name the change with *without*, *by setting* or *only … is adapted*. End with what the evidence establishes relative to the reference under the conditions tested.

### 3.2 Wording

Prefer ordinary verbs such as *show*, *indicate*, *result in* and *suggest*. Reserve *demonstrate*, *confirm* or *validate* for a claim that the test and the measured results support. Give a magnitude for an improvement. Use *approximately*, *about*, *nearly*, *slightly* or *less than* with the quantity they qualify. Match precision to the source, especially for values read from curves.

## 4. Figures and tables

Give each figure one question. Its panels can connect a task, an action and a response. Keep colors, line styles and the shading of successive iterations consistent, explaining the convention once. Use curves for trends and a compact table for the major comparisons. Retain a panel if it reveals a transition, condition, trade-off or mechanism that the other evidence leaves unclear.

For a full-width figure, arrange panels in complete rows, for example 1 × 3, 1 × 4, 2 × 3 or 2 × 4. A photograph or timing summary can occupy one column. Timing can also be the last panel of a comparison.

State what each panel shows and how the values were obtained. A filtered trace may suffice. Match the cited value to the displayed run, iteration, interval and filtering. Check captions, panel references, colors and legends together.

## 5. Final check

Can a reader recover the question, the comparison, the magnitude and the reason for each main conclusion? Check the numbers against the figures and tables, including which samples enter the measure. Check the shared conditions and tuning, the change in each variant and the two directions of an ablation where available. Make the scope of each inference, including exceptions and possible explanations, clear in the passage where it arises.
