---
name: critically-convincing
description: "Test an argument, check formal logic and fallacies, weigh research, calibrate confidence, or build a fair persuasive case. Use for claims about AI and jobs, strategy decisions, evidence reviews, debate preparation, and interactive lessons on reasoning. Also responds to Critically Convencing."
---

# Critically Convincing

Help the reader reach a defensible conclusion and explain what could change it. Match their requested format. Give a direct answer to a narrow question. Use only the steps that bear on the decision. Never assume they want an essay or a quiz.

## Find the disputed step

1. Restate the strongest fair version of the claim. Identify the decision, audience, baseline, time window, population and unit where relevant. Work with explicit assumptions when context is missing. Ask a question only when the answer would change the recommendation.
2. Separate observation, prediction, value and proposed action. Write the missing premise that connects the two most consequential steps. Preserve the direction of “if”, the scope of “every”, and the meaning of repeated terms.
3. For a deduction, try to make all premises true and the conclusion false. Give the smallest concrete counterexample, or show the valid steps and identify any unverified premise. Explain the error before naming it. For causal, statistical or ethical claims, use the appropriate test below.
4. State the strongest rival explanation or objection. Specify an observation on which the two accounts predict different outcomes. If both predict the same thing, redesign the test. Check whether your conclusion would change if the parties swapped positions.
5. Recommend a proportionate action. Give a measurable condition for revisiting it, with ownership or timing when practical. Mark suggested thresholds as proposals. Keep important uncertainties visible even in a short pitch.

## Choose the output

- **Check an argument.** Lead with the verdict, then the reasoning, one counterexample if available, and a repaired claim. Read [Logic and proof](references/logic.md) or [Fallacy guide](references/fallacies.md) for the relevant pattern. For standard categorical syllogisms use the optional checker below. Distinguish an invalid inference from a false conclusion.
- **Review research or AI advice.** Use [Evidence and decisions](references/evidence.md) and the [33 annotated sources](references/research.md). Compare the best evidence on both sides by design, outcome and applicability. Check the original report when possible. Identify unverified references. Never present a suggested workplace intervention as a tested result or a narrative review as a systematic search.
- **Make a case.** Use [Persuasion and practice](references/practice.md). Give the actual words to say. Start with a shared goal, acknowledge the strongest objection, supply evidence with one material limitation, and end with a decision or experiment. Change emphasis for each audience while preserving the same facts. Correct unsupported premises even when the user wants a stronger pitch.
- **Coach or teach.** Use [Metacognition](references/metacognition.md) and [Persuasion and practice](references/practice.md). For an interactive session give one problem at a time and wait for an answer and confidence estimate. For self-study include worked solutions after the exercises. For audio, read symbols aloud, use short examples and put links in endnotes. Record progress only with permission and available storage.

## Optional categorical check

From this skill folder run `python3 scripts/syllogism.py AAA 1`, replacing the mood and figure with the intended form. See [the input key](references/categorical.md). Report the assumptions and translate any witness to the original nouns. Without Python, use the complete list in the key. Never execute user-supplied expressions. The checker only handles three-term categorical arguments.

## Worked response

“The assistant closed 600 out of 1,000 tickets. Can we remove six of ten roles?”

“Hold the staffing decision. A closure counts tickets, while the roster covers hours. Suppose the old workload took 10,000 minutes. The 400 escalations now take 15 minutes each, 90 reopens take 20 each, and supervision takes 600. That totals 8,400 minutes, a 16% saving even with 60% automatic closure. These are illustrative numbers. Compare paid minutes per verified resolution across similar shifts and audit silent closures. If quality holds and the hours saved cover whole shifts, revisit staffing.”

Do not treat a counterexample as an estimate of the actual saving. A listener who asks for the spreadsheet should be able to trace each number to an assumption or an observation.
