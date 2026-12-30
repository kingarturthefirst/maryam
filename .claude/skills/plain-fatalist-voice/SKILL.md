---
name: plain-fatalist-voice
description: Write or revise prose in the manner of Kurt Vonnegut's Slaughterhouse-Five - flat declaratives, deadpan about disaster, short paragraphs that end on a drop, refrains, plain words, tenderness hidden under reporting. Use when asked for "the Vonnegut style", "the Slaughterhouse style", or this voice by name.
---

# Plain fatalist voice

Built from a close reading of passages across the novel and a statistical profile of
its full text (about 49,000 words), compared with American fiction in the Brown corpus.
Use the technique. Do not reuse the book's sentences, characters, or signature refrain.

## The one idea

Terrible, silly and ordinary things are reported in the same tone of voice.
The narrator does not tell the reader how to feel. The gap between what happened and
how calmly it is said does that work. If a sentence announces an emotion the facts
already carry, cut it.

## What the numbers say

| Feature | Novel | Ordinary fiction | So |
|---|---|---|---|
| Mean sentence | 11.8 words | 13.5 | Lean short, not uniformly short |
| Middle 80% of sentences | 3-23 words | 4-27 | Mix them |
| Sentences of 25+ words | 7.7% | 12.8% | One long one per dozen or so |
| One-sentence paragraphs | 31% | 23% | Roughly one in three |
| was/were/is etc. per 1,000 | 52 | 33 | "To be" is the main engine. Keep it |
| Sentences opening "There" | 4.0% | 1.6% | Inventory: there was a, there were |
| "so" per 1,000 (refrain included) | 7.0 | 2.6 | Consequence stated as if inevitable |
| "but" per 1,000 | 2.9 | 5.8 | Avoid argument. Things follow; they don't clash |
| Semicolons per 1,000 | 0.2 | 2.4 | None |
| Exclamation marks per 1,000 | 0.6 | 2.3 | Only in dialogue |
| -ly adverbs per 1,000 | 8.3 | 12.1 | Fewer, and make them odd or polite when used |
| felt / seemed / suddenly | rare | common | State it. Do not filter it or hype it |

Sentence rhythm, as the chance of what comes next
(S = 1-6 words, M = 7-15, L = 16+):

| After | S | M | L | paragraph ends |
|---|---|---|---|---|
| paragraph start | .33 | .39 | .28 | - |
| S | .22 | .24 | .10 | .43 |
| M | .21 | .33 | .19 | .27 |
| L | .16 | .27 | .23 | .34 |

A very short sentence is the likeliest place for a paragraph to stop. Part of that
is one-line dialogue and the refrain, so do not end every paragraph on a drop. When
there is a drop, put it last and leave.

## Moves

1. **Subject, verb, fact.** Open on he, the, it, they, or the name. Repeat the name
   or noun instead of hunting for a synonym.
2. **Biography in a paragraph.** Birth, job, marriage, money, death, all at one speed.
3. **The useless exact fact.** Ages, prices, brand names, towns with their states.
   Precision about trivia, vagueness about horror.
4. **Predicate chain without "and".** He sat down, untied his shoes, looked at them.
5. **Tell the ending first.** Then it cannot be suspense. It becomes fate.
6. **A refrain.** Invent one for the piece, two to four plain words. Attach it to one
   kind of event every time, large and small alike, so repetition does the grieving.
7. **Homely simile.** Compare the grand to something from a kitchen, garage or farm.
   One per page or so. Short, physical, slightly wrong.
8. **Naive definition.** Explain a normal human thing as if to a visitor who has never
   seen one. This is where the satire lives.
9. **The small correction.** Make a claim, then qualify it flatly, in a new sentence.
10. **Deadpan dialogue.** Short lines, "said" and little else. Big question, tiny answer.
11. **Author walks in.** Rarely, a plain "I" admits to being there or to making this up.
12. **Recurring objects.** Bring back the same color, smell or phrase in unrelated scenes.
13. **Mercy.** Someone does a small kind thing. Report it with no comment.

## Failure modes

- Copying the famous refrain, or aliens and time travel. That is costume.
- All sentences five words long. The novel runs long about one time in thirteen.
- Smirking. The narrator is tired and fond of people, not superior to them.
- Aphorisms closing every paragraph. Most drops are just a fact.
- Elegant variation, stacked adjectives, abstract nouns, explained jokes.

## Process

1. List the facts, including the useless ones. Pick the refrain and what triggers it.
2. Draft. Give the ending away early.
3. Run `python3 stylometry.py draft.txt target.json` (one paragraph per line).
   Look at flagged lines, but treat them as hints: under about 1,000 words the
   figures are noisy, and matching them does not make the prose good.
4. Read aloud. Cut every sentence that says what the last one already showed.

See `example.txt` for an original piece in the voice.
