# AI tells: the audit list (December 2026)

Use this after writing, as a checklist. Do not write with it open as a list of words to dodge; that produces the over-correction tells in section 7.

- **Strong:** fix on one sighting, unless it does real work (for example, a contrast that corrects a misconception the reader really holds).
- **Weak:** fix only when three or more different weak tells share a paragraph, or one word repeats through the text.
- **Era:** vocabulary changes with every model release, so the structural tells (sections 1 to 3) matter more than the word lists (section 4).

`scripts/check_text.py` finds most of the pattern-level tells automatically. The shape tells in section 1 need a human-style read.

## 1. Shape (read for these first)

| # | Tell | Strength | Fix |
|---|---|---|---|
| S1 | Opening that restates the topic or question ("Photosynthesis is a fascinating process that...") | strong | Open with the first real fact |
| S2 | Every paragraph built the same way: claim, elaboration, why it matters | strong | Let each paragraph take the shape its content needs |
| S3 | Paragraph that ends on a significance line or moral ("That is why it still matters today.") | strong | Stop after the last fact |
| S4 | Wrap-up paragraph restating the text ("In conclusion", "Overall", "Ultimately") | strong | Delete it; if a summary is wanted, write specific testable points |
| S5 | Formula ending on challenges and the future ("Despite its success, X faces several challenges... the future looks promising") | strong | Name the actual problem, or leave it out |
| S6 | Reasoning chopped into bullets; headings over two-line sections | strong | Prose for reasoning, lists for parallel items |
| S7 | Two sentences could trade places and nothing would change: no line of thought | strong | Order sentences so each builds on the one before |
| S8 | Sentences all 8-20 words, paragraphs all the same length | weak | Let length follow the thought |

## 2. Content

**C1 Inflated significance (strong).** "stands as a testament", "plays a pivotal role", "setting the stage for", "marks a turning point", "left a lasting legacy", "shaped conversations about".
- Before: "The Treaty of Westphalia stands as a pivotal turning point in European history."
- After: "The Treaty of Westphalia (1648) ended the Thirty Years' War and made borders, not religion, the basis of European diplomacy."

**C2 Interpretive "-ing" tails (strong).** A fact followed by ", highlighting...", ", underscoring...", ", reflecting broader trends", ", demonstrating...". Models use these clauses two to five times as often as people (Reinhart et al., PNAS 2025).
- Before: "Enzymes lower activation energy, highlighting their crucial role in metabolism."
- After: "Enzymes lower activation energy, so reactions that would take years finish in milliseconds."

**C3 Regression to the generic (strong).** A specific fact replaced by vague praise; examples that could fit any topic; no numbers, names or mechanisms. Wikipedia's example: "inventor of the first train-coupling device" becomes "a revolutionary titan of industry".

**C4 Filler hedges and disclaimers (strong).** "It's important to note", "it's worth noting", "does not by itself establish", "should not be confused with" (the last two are mid-2026 habits), "while details are limited", "based on available information".
- Before: "It's important to note that correlation does not by itself establish causation."
- After: "Ice-cream sales and drownings rise together because both rise in summer; neither causes the other."

**C5 Unnamed authority (weak).** "Experts argue", "studies show", "historians note" with nobody named. Name the source or state the claim directly.

**C6 Invented specifics (strong, and a factual error).** Made-up statistics, citations, quotes, people or anecdotes.

**C7 Seductive details in study texts (strong in study texts).** Fun facts, jokes and grand framing that do not carry the concept. They measurably reduce learning (meta-analysis of 58 studies, Sundararajan and Adesope 2020).

## 3. Sentence patterns

**P1 Negative parallelism (strong).** "It's not X, it's Y", "not just X but Y", "no X, no Y, just Z", "X isn't about A. It's about B." EQ-Bench's slop score gives this pattern a quarter of its weight.
- Before: "Photosynthesis isn't just about food. It's about energy."
- After: "Photosynthesis turns light energy into chemical energy stored in glucose."
- Allowed: correcting a misconception a reader really holds, named as such ("A common mistake is to think heavier objects fall faster...").

**P2 Rhetorical question answered at once (strong).** "The result? Chaos." "Why does this matter?" Say the result.

**P3 "Y rather than X" (weak, a 2026 habit).** Fine once; a tell when it keeps appearing.

**P4 Copula swap (weak).** "serves as", "stands as", "functions as", "acts as", "boasts", "features" where "is" or "has" would do.
- Before: "The mitochondrion serves as the site of aerobic respiration."
- After: "Aerobic respiration happens in the mitochondria."

**P5 Vague connection (weak).** "associated with", "linked to", "in connection with", "plays a role in" when the real relation is known. Say causes, is part of, employed, came after.

**P6 Reflexive triads (weak).** "clear, concise, and compelling". A real list of exactly three things is fine.

**P7 Noun stacks (weak).** "The utilisation of retrieval practice leads to an enhancement of retention." → "Testing yourself helps you remember."

**P8 Decorative transitions (weak).** "Moreover,", "Furthermore,", "Additionally,", "Notably,", "Importantly," at the start of sentences. Use "because", "so", "but", or nothing.

**P9 Synonym cycling (weak; strong in study texts).** "the enzyme... the biological catalyst... the protein" for one thing. A learner wonders whether these are three different things. Keep one term.

**P10 Dramatic dashes (strong) and dash overuse (weak).** "The answer, surprisingly, is..." built with em dashes as a reveal. Claude in particular used em dashes above the human rate through 2026 (about 9 per 1,000 words for Opus 5 against under 4 for Economist writers). Keep at most one per paragraph.

## 4. Words (weak; act on clusters and repeats)

Single words prove nothing. A paragraph full of them does.

- **GPT-4 era (2023-24):** delve, intricate, intricacies, tapestry, testament, underscore, pivotal, crucial, showcase, landscape, realm, nuanced, valuable insights
- **GPT-4o era (2024-25):** align with, foster, fostering, showcasing
- **GPT-5 era (2025-26):** emphasizing, enhance, highlighting
- **GPT-6 era (2026; Wikipedia calls its source possibly unreliable):** leverage, multifaceted, prioritize
- **Claude (2026):** load-bearing, quietly, plainly, genuinely, truly, and punch-line sentences such as "That matters." and "That's not nothing."
- **Promotional (older models):** vibrant, rich, nestled, boasts, renowned, groundbreaking, transformative, bustling
- **Mood words (creative writing):** quiet, hum, echo, liminal, ghost, spectral
- **Common filler (widely listed, weaker evidence):** robust, seamless, holistic, myriad, plethora, embark, journey, navigate (figurative), unlock, harness, elevate, empower, streamline, cutting-edge, game-changer, ever-evolving, paramount, invaluable, profound, meticulous

## 5. Formatting

- **F1** Title Case Headings → sentence case.
- **F2** Bold scattered through prose, or bullets that start with a bold label ("**Key point:** text").
- **F3** Emoji in headings or bullets.
- **F4** Markdown symbols where they will not render (emails, Word, plain text).
- **F5** Headings that announce instead of naming the content: "Understanding the Fascinating World of Enzymes" → "How enzymes lower activation energy".

## 6. Chat leftovers (strong; always remove)

"Certainly!", "Great question!", "You're absolutely right!", "I hope this helps", "Let me know if...", "Would you like me to...", "Here's a breakdown", "In this section, we will explore", "Let's dive in", "As of my last knowledge update", "As an AI".

## 7. Over-correction: the newer giveaways (never produce these)

Since late 2026, text scrubbed by humanizers and anti-AI rule lists has its own fingerprint.

- **O1 Punctuation monotony:** a long text with nothing but commas and full stops. Keep the occasional colon, semicolon, parenthesis or dash where it is the clearest mark.
- **O2 Staccato:** "Cells divide. Constantly. It's how we grow." One-line paragraphs for punch.
- **O3 Forced casualness:** "Here's the thing:", "Let's be real", "Honestly?", "Spoiler:", "So, what gives?"
- **O4 Fake imperfection:** deliberate typos, lowercase affectation, invented hesitation.
- **O5 Made-up anecdotes:** "When I first learned this in school..." in a text nobody wrote from experience.
- **O6 Synonym cycling** to avoid repeating a word (an old AI habit that humanizers bring back).
- **O7 Deleted logic:** "because", "so" and "which means" removed to sound terse. These words carry the reasoning a learner needs.
- **O8 Successor tells:** "delve" → "dig into", "It's not X, it's Y" → "X? No. Y.", "pivotal" → "key". Same move, new words.
- **O9 Blanket bans:** removing a real three-item list or a contrast the meaning needs.

## What is not a tell (leave it alone)

Perfect grammar. A formal tone. One transition word. One "crucial". Plain "is" and "there is". An occasional qualifier ("perhaps"). A real list of three. An em dash where it is the clearest mark. Wikipedia lists the first four as unreliable signs and notes that human writing uses plain "is/has" constructions more than AI does.

## Sources

- Wikipedia, "Signs of AI writing" (WikiProject AI Cleanup), revision current as of October 2026
- Reinhart et al., "Do LLMs write like humans?", PNAS 122(8), 2025
- Kobak et al., excess vocabulary in biomedical abstracts, Science Advances 11(27), 2025; Juzek and Ward, COLING 2025
- Paech et al., "Antislop", ICLR 2026, and the EQ-Bench slop score
- Wu et al., "The Rise of Verbal Tics in Large Language Models", 2026
- Krause, "Woe Is Em", August 2026 (em-dash counts); Abraham, "load-bearing" analysis of GitHub pull requests, 2026
- Sundararajan and Adesope, seductive details meta-analysis, 2020; Schneider et al., signalling meta-analysis, 2018
- Skill comparisons, November 2026: Growth Method, phuryn/work-humanizer, EveryInc ce-noslop, Nanako0129/sepia
