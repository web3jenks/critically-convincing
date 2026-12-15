# Critically Convincing

A portable [Agent Skill](https://agentskills.io/specification) for turning a claim into a decision you can defend. Adapted from *Critically Convencing*, a short book on logic, metacognition and persuasion in the age of AI.

## Read, listen or audit

- [Swipe through the phone book](https://web3jenks.github.io/critically-convincing/) or [open the fastbook PDF](books/fastbook.pdf). Both contain the same 55 short pages.
- Read the complete first edition in [PDF](books/full-book.pdf) or [EPUB](books/full-book.epub). The cover retains the original spelling *Critically Convencing*.
- [Download the audiobook in MP3 or M4B](https://github.com/web3jenks/critically-convincing/releases/tag/audio-v1). AI-generated narration, 14 chapters, 1 h 10 min 44 s.
- [Read the audit](audit/README.md), [inspect the tests](audit/check.py) or [check the audio hashes](audit/audio.sha256).
- [Install the skill](#install) or [browse the 33 annotated sources](skills/critically-convincing/references/research.md).

> **Try it**  
> Our assistant automatically closes 60% of support tickets. Finance wants to cut six of ten roles. What would have to be true for that to work? Give me a 30-second reply for the meeting.

A good reply asks where the time went. If escalations take 6,000 minutes, reopened cases 1,800 and supervision 600, the new total is 8,400 minutes. Against 10,000 previously, that saves 16%. Those illustrative numbers show how the headline can be true while the staffing decision still needs evidence.

## Install

The portable folder is [skills/critically-convincing](skills/critically-convincing). Its Markdown works without an API key or a package manager. Python 3 is optional for computing counterexamples. Use one installation method per agent.

### Gemini CLI

```sh
gemini skills install https://github.com/web3jenks/critically-convincing.git --path skills/critically-convincing
gemini skills list
```

Start a new session or run `/skills reload`. Ask Gemini to use Critically Convincing to review a claim.

### Claude Code and Codex CLI

Clone once. Run the line for each agent you use. These commands assume macOS or Linux and a fresh destination. If the destination exists, inspect your existing installation first.

```sh
git clone https://github.com/web3jenks/critically-convincing.git
cd critically-convincing
```

**Claude Code**

```sh
mkdir -p "$HOME/.claude/skills"
ln -s "$PWD/skills/critically-convincing" "$HOME/.claude/skills/critically-convincing"
```

Invoke `/critically-convincing` followed by a claim.

**Codex CLI**

```sh
mkdir -p "$HOME/.agents/skills"
ln -s "$PWD/skills/critically-convincing" "$HOME/.agents/skills/critically-convincing"
```

Invoke `$critically-convincing` followed by your question. Gemini CLI also discovers this shared directory. Keep the clone in place for linked installs. Run `git pull --ff-only` inside the clone to update them.

For a project-only trial, open the clone itself. Its hidden skill directories link to the same source folder. For other compatible agents, copy the whole skill folder to their skill directory. For an upload interface, zip only that folder with SKILL.md directly inside it.

## More ways to use it

| Goal | Prompt |
| --- | --- |
| Audit a deduction | Every incident has a reviewer. Does that guarantee one person reviewed all incidents? Give the smallest counterexample. |
| Challenge an AI claim | Compare the evidence for faster writing and lower graduate hiring. Which studies could establish each claim? |
| Prepare a pitch | Our pilot saved time but errors are uncertain. Give me a pitch for finance and a pitch for support with the same facts. |
| Practise judgement | Quiz me one case at a time on the prosecutor’s fallacy. Ask for confidence, then give me a transfer problem. |

## What the skill uses

The [workflow](skills/critically-convincing/SKILL.md) links to field guides, practice cases and a [selected bibliography of 33 sources](skills/critically-convincing/references/research.md). The bibliography records what each study measured and where the result may stop applying.

The optional [categorical checker](skills/critically-convincing/references/categorical.md) examines all 255 nonempty patterns of membership in three classes. It covers all 256 standard forms. For example, run:

```sh
python3 skills/critically-convincing/scripts/syllogism.py AAA 2 --exists S M P
```

The two people in the counterexample share a middle class while belonging to different outer classes. This checker handles class inclusion and exclusion. Use the evidence guide for causal questions.
