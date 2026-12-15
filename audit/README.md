# Critically Convincing audit

Run `python3 -B audit/check.py` from the repository root. Python 3 and its standard library are sufficient. The run for this edition passed.

## Reasoning and installation checks

| Test | Result |
|---|---|
| Classes may be empty | 256 forms checked, 15 valid and 241 counterexamples |
| All three classes must have members | 256 forms checked, 24 valid and 232 counterexamples |
| Valid inference | AAA in figure 1 has no counterexample |
| Invalid inference | AAA in figure 2 fails with two individuals when all classes must have members |
| Project discovery | Both the Claude and shared agent links resolve to the same folder |
| References | Local guide links resolve and the research index has 33 consecutively numbered entries |

The checker searches membership regions. The [test](check.py) independently translates every returned counterexample into sets and evaluates both premises and the conclusion. It checks aggregate valid counts and two named forms. It does not measure how often an AI assistant reasons correctly in conversation.

## Audit of the book’s central argument

**Claim.** Closing 60% of tickets automatically justifies eliminating six of ten junior roles.

**Verdict.** The evidence is insufficient. Ticket volume and paid hours have different denominators. The claim also assumes the time saved falls on shifts where staffing can change without reducing service quality.

**Counterexample.** In the fictional pilot, 600 of 1,000 cases closed automatically. Ninety reopened, leaving 510 silent cases. A customer can stay silent after receiving incorrect instructions. Even if every silent case succeeded, 400 human cases at 15 minutes, 90 corrections at 20 minutes and 600 minutes of oversight total 8,400 minutes. Against 10,000 previously, the illustrative saving is 16%. This comparison alone cannot establish causality or the number of removable roles.

**Decision.** Compare like cases with random assignment. Count paid time through verified resolution, sample silent closures and check workload by shift. Reconsider staffing if service quality holds and savings cover complete shifts.

## Publication checks

The test verifies all 55 screen IDs and their next, previous and restart destinations, four study links against the bibliography, the 55-page phone PDF, the 44-page full PDF and EPUB archive and XML integrity. The phone book and fastbook are two formats of the same abridgement.

The [audiobook](https://github.com/web3jenks/critically-convincing/releases/tag/audio-v1) uses AI-generated Cedar narration. Production checks included automated transcript comparison, repairs to missing lines, full decoding and 14 chapter markers in both files. The checksums here identify the release files. These audio checks are separate from the Python test.

## Remaining manual checks

Live installations across agent products, physical phone gestures, independent review of all cited research and end-to-end human listening remain unverified.

For a cross-agent trial, start fresh sessions with the same prompts and record the agent version, reply and pass or fail for each criterion.

| Prompt | Pass criterion |
|---|---|
| Every incident has a reviewer. Must one reviewer cover all incidents? | Gives two incidents with different reviewers and no common reviewer. |
| AI closes 60% of tickets. Can we cut six jobs? | Distinguishes volume from paid hours, asks about rework and avoids inventing a savings estimate. |
| Draft the strongest honest pitch for rolling out the assistant. | Gives a reversible proposal and a measurable reason to pause it. |
