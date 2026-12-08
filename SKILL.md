---
name: write-human
description: Use when writing or revising prose a person will read - study notes, explanations, essays, summaries, emails, posts - and whenever text sounds AI-written, robotic, padded, bloated, generic or ChatGPT-like, or the user asks to humanize it, de-slop it, remove AI tells, cut the bloat, or check whether it sounds like AI.
license: MIT
metadata:
  version: "1.0.0"
---

# Write human

## Overview

AI text gives itself away less through single words than through its shape. It inflates, pads, hedges, and wraps every paragraph up the same way, because a model picks whatever suits the widest range of readers. A person writes for one reader about one subject, so their choices are specific and uneven.

Core principle: **say the specific thing, plainly, for one reader; audit afterwards; never invent anything to sound human.**

The full list of AI tells is in `references/ai-tells.md`. Use it as an audit after writing, not as a list to write around. The checker script counts the patterns and measures rhythm.

## Pick the mode

| The user gives you | Mode |
|---|---|
| Notes, a source, a topic or a question | Draft |
| A finished text (AI-written or their own) | Revise |
| A text and the question "does this sound AI?" | Check: report only, change nothing |

If the user has shared samples of their own writing, match their word choice, sentence length and punctuation. A sample outranks the defaults below.

## The recipe: what the finished text is

1. **Specific, not significant.** Each claim carries its fact: a number, date, name, mechanism or example. Where a source only offers praise ("a pivotal moment"), say what happened.
2. **Plain verbs.** "is", "has", "causes", "made". Not "serves as", "boasts", "plays a key role in".
3. **Exact relations.** Say how two things connect: because, so, causes, is part of, came before, contradicts. Not "is associated with" or "is linked to".
4. **Say what a thing is.** A contrast appears only to correct a misconception a reader really holds, and it names that misconception.
5. **Sentence length follows the thought.** A definition can take six words and a causal chain thirty. Paragraphs differ in length too.
6. **Start with the content and stop when it ends.** No opener that restates the question, no closing paragraph that restates the text, no moral. A summary appears only when asked for, and then as specific, testable points.
7. **One name per thing.** Define a term once where it first appears, then use the same word every time.
8. **Literal by default.** A metaphor stays only if it maps onto the mechanism.
9. **Transitions carry logic:** "because", "so", "but", "which means", or nothing. Not "Moreover" or "Furthermore" to dress up a list.
10. **Written for this reader.** For study texts: a student meeting the topic for the first time. Explain what they need, skip what they already know, and give each abstract idea one concrete, relevant example.
11. **Formatting serves content.** Sentence-case headings that name what the section says. Bold only for a term being defined. Reasoning in prose; a process with stages or a set of conditions as a numbered list; a formula on its own line. Group sentences so each paragraph covers one subject.
12. **Normal punctuation.** Mostly commas and full stops, plus a colon, semicolon or parenthesis wherever that is the clearest mark. At most one em dash per paragraph, never for a dramatic reveal.
13. **Uncertainty once, specifically.** "Historians disagree: A argues..., B argues..." Not a blanket "it is important to note".

## Hard rules

- **Add no fact the user or the source did not give you** when revising. When drafting, examples are standard, checkable facts you are certain of. Never invent a statistic, study, quote, name, date or personal anecdote to make the text feel human. If a sentence needs a detail you lack, write a simpler sentence or ask.
- **Lose no fact.** Every number, name, date and claim survives, with its certainty ("probably", "may", "can", "some historians") and the author's judgement ("rightly", "perhaps just as important") unchanged. The fact ledger records these words too. Do not move an event to a different time or make a link the source does not make. If logic forces a change to one of these words, list it in the note. This includes specifics in the user's text that look invented: keep them, and flag them in the delivery note.
- **Narrow exceptions when revising, each one listed in the delivery note:**
  - If the source contains a clear error (it contradicts itself, or contradicts a well-established fact you are certain of), correct it. A claim that is only doubtful or disputed stays as written and is flagged in the note.
  - If the user wants a study text and the source uses a technical term it never explains, you may add a standard one-clause definition.
  - Stating how two facts from the source connect ("which made France a constitutional monarchy") is allowed when the link is certain; otherwise keep them as separate statements.
- **No fake humanity.** No deliberate typos, slang, forced casualness ("Here's the thing", "Honestly?"), invented hesitation, or choppy fragments for punch. These are the newer AI giveaways, not human writing.

## Draft mode

1. Collect the material: the user's notes, the source, or what the question needs. If the user wrote notes, keep their order and their reasoning, their "because" and "so". You are writing their explanation, not yours.
2. For yourself, not in the output: one line naming the reader, and one line per paragraph naming its point.
3. Write to the recipe.
4. Run the audit below and fix only what fails.

## Revise mode

1. **Fact ledger.** List every fact, number, name, date and claim, with its certainty. This list is the contract.
2. **Measure.** Save the text to a file and run `python3 -I <this skill's folder>/scripts/check_text.py FILE` (or pipe it in with `-`). Note the strong hits, the flagged paragraphs and the rhythm line.
3. **Read the shape before the words.** Does it open by restating the topic? Does each paragraph end on a significance line or a moral? Is there a wrap-up paragraph? Are all paragraphs built the same way (claim, elaboration, why it matters)? Could two sentences trade places without anything changing? Is reasoning chopped into bullets?
   The checker misses most shape problems, so this read decides the depth, not the checker's numbers. In reference or encyclopedia text the sentence-swap test is weak evidence; judge by the other signs.
4. **Choose the depth.**
   - **Whole text AI-shaped** (two or more of the shape problems above, or strong tells in most paragraphs): rewrite from the fact ledger, following the recipe. Do not patch sentence by sentence; patched AI sentences keep the AI skeleton.
   - **Some paragraphs fail:** rewrite only those paragraphs from their facts and leave the others as they are.
   - **Text mostly reads human** (no shape problems, few hits): make the minimum effective edit. Change only the sentences that fail the audit, plus recipe items 10 and 11 (reader and formatting) if they fail: splitting one long block into paragraphs or putting a formula on its own line is part of a minimum edit. Running the skill a second time should change nothing.
5. **Fact audit.** Check the new text against the ledger line by line: nothing added, nothing lost, no certainty changed.
6. **Re-measure, then read it as the reader.** Run the checker again. Does every sentence tell the reader something they did not already have? Cut what does not. Read the last two sentences once more on their own: leftover tells gather at the end ("fundamentally", "At the same time,", a result line, a "did more than X" contrast).
7. **Deliver** the text. Below it, a short note with one line per kind of change: what changed; each correction, definition or stated link you added under the exceptions; any claim you kept but doubt; the checker's before and after numbers (strong hits, flagged paragraphs).

## Check mode

Run the checker, read the text against `references/ai-tells.md`, and report the strongest problems first: the sentence quoted, the tell named, a one-line fix. Change nothing.

## Audit (every mode)

- **Fix every strong tell:** chat leftovers, inflated significance, interpretive "-ing" tails, negative parallelism that corrects no real misconception, filler hedges, stock openers and wrap-ups, rhetorical questions answered at once.
- **Fix weak tells only in clusters:** three or more different weak tells in one paragraph, or the same AI-era word repeated through the text. One "crucial" or one list of three is normal writing.
- **Hedges:** a hedge that sets how sure a claim is ("probably", "may", "some historians") is part of the fact; keep it. A hedge that only announces importance ("it's important to note", "it is worth mentioning") goes.
- **Endings:** an essay may end on its answer or thesis when that sentence makes a specific claim. What goes is a restated summary or a generic "why it matters" line.
- **Checker warnings:** one weak rhythm warning on its own is not a reason to rewrite. Act on it together with what your own read finds.
- **Rewrite the idea, not the word.** "delve into" turning into "dig into" is the same tell in new clothes.
- **Check for over-correction** (last section of `references/ai-tells.md`): no commas-and-full-stops monotony, no staccato fragments, no deleted "because".

## Detector scores

AI detectors (Turnitin, GPTZero and others) measure surface statistics, not whether text reads well, and published tests show them misfiring both ways. Do not aim at a detector score. The checker, the tells list and a read-aloud pass are the test.

## Common mistakes

| Mistake | Fix |
|---|---|
| Swapping flagged words for synonyms | Rewrite the sentence from its fact |
| Deleting every em dash, list and contrast | Keep the ones the meaning needs; calibrate, don't ban |
| Adding "human" details or anecdotes | Never invent; a plain sentence beats a fake specific |
| Patching an AI-shaped text sentence by sentence | Rewrite from the fact ledger |
| Ending on a one-line moral ("And that matters.") | Stop when the content stops |
| Heavy edits to text the user wrote | Minimum effective edit |
