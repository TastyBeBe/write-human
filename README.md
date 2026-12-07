# write-human

A Claude skill for writing and revising prose so it reads as if a careful person wrote it: specific, plain, and free of AI padding. It drafts new text from your notes or a source, revises text that already exists, and checks whether a text sounds AI-written.

It was built in December 2026 from current research on AI writing patterns (Wikipedia's "Signs of AI writing" as of October 2026, 2025-2026 studies of model writing habits, and published tests of other humanizer skills) and tested against a plain prompt and blader/humanizer v4 on five published AI-generated texts.

What it does differently from most humanizer skills:

- **Content first, word lists last.** It writes to a positive recipe (specific facts, plain verbs, exact relations, sentence length that follows the thought) and uses the list of AI tells only as an audit afterwards.
- **Shape before words.** It looks for the AI skeleton (restated openings, significance lines at the end of every paragraph, wrap-up paragraphs, identical paragraph builds) and rewrites from a fact list when the skeleton is there, instead of swapping words.
- **Never invents.** Every fact in the original survives, and nothing is added to sound human: no fake anecdotes, typos or forced casualness.
- **Calibrated, not absolute.** Weak tells are fixed only when they cluster, and it checks for the newer over-correction giveaways (punctuation stripped to commas and full stops, choppy fragments).
- **A checker script** (`scripts/check_text.py`, Python 3, no dependencies) counts the patterns and measures sentence rhythm and punctuation, so you get numbers before and after.

It does not try to beat AI detectors. Detector scores measure surface statistics and misfire in both directions; the skill aims at text a reader finds clear and natural.

## Install

**Claude Code (Mac, Linux, Windows):**

```bash
git clone https://github.com/TastyBeBe/write-human.git ~/.claude/skills/write-human
```

Restart Claude Code (or start a new session). Update later with `git -C ~/.claude/skills/write-human pull`.

**Claude desktop app or claude.ai (Pro, Max, Ultra, Team, Enterprise):**

1. Download `write-human.zip` from the latest release: https://github.com/TastyBeBe/write-human/releases/latest
2. Settings → Capabilities: turn on code execution ("Create and edit files").
3. Customize → Skills → "+" → Create skill → Upload a skill → choose the ZIP.

The ZIP contains the `write-human/` folder at its top level, which is the layout claude.ai expects.

## Use

Just ask in plain words:

- "Rewrite this so it sounds like a person wrote it, keep every fact: ..."
- "Write study notes on the causes of the French Revolution from these bullet points: ..."
- "Does this text sound AI-written? Don't change it, just tell me."

Run the checker yourself:

```bash
python3 ~/.claude/skills/write-human/scripts/check_text.py mytext.txt
```

## Files

- `SKILL.md`: the method (modes, the writing recipe, hard rules, the audit)
- `references/ai-tells.md`: the full audit list of AI tells with examples, the over-correction tells, and sources
- `scripts/check_text.py`: the pattern and rhythm checker

## Credits

The tells list draws on Wikipedia's "Signs of AI writing" (WikiProject AI Cleanup) and the studies cited at the end of `references/ai-tells.md`. Ideas from blader/humanizer, EveryInc's ce-noslop, phuryn/work-humanizer and Nanako0129/sepia shaped the method (fact ledgers, minimum effective edits, calibration over bans). No text was copied from them.

MIT licence.
