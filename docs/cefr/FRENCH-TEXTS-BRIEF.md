# Writing the French reading and listening library

For whoever writes a batch of texts for tools/french/<level>-texts.txt. Read a2-texts.txt and a2-tasks.txt first: they set the tone.

## What makes a good one
- French as spoken and written in France today. Natural, warm, a little funny, never a textbook. Each text has one small human story, surprise or useful fact, and an ending worth reaching.
- Original writing. No real private people, no real phone numbers (use 06 39 98 xx xx), no real email addresses (use .example), no brands unless unavoidable. Facts about France must be true; leave out what you aren't sure of.
- Vary the kind: story, email, article, notice, review, interview, forum post, recipe, portrait, instructions, letter, opinion; for listening: phone call, radio, voicemail, announcement, argument, guided visit, interview, podcast, shop, work meeting.
- Vary people, regions of France, ages, jobs. Women and men equally. Nobody is there to be laughed at for who they are.
- Grammar and words of the level, and a little above it, explained in the `g` line.
- English lines: natural British English with the same meaning, curly apostrophes (’) and quotes (“ ”). French lines: straight apostrophes ('), « » for quotes with a space inside, a space before ? ! : ; — plain spaces, the builder makes them narrow. Use … not three dots. No em dashes in the English.

## Format (exact)
```
= fr-b1-r01 | read | English title
French sentence or two. | English of the same.
g mot = meaning ; autre mot = meaning
? Question in English? | option | *right option | option
```
- Listening: `= fr-b1-l01 | listen | English title | one-line scene in English | Name:Voice, Other:Voice` and every line starts with `Name: `. Voices, women: Kore, Aoede, Leda; men: Charon, Puck, Fenrir. A different voice for each person in a text.
- Writing: `= fr-b1-w01 | write | title`, `t ` the task in English, `n ` minimum words, `u ` at least 5 useful phrases (`French = English ; …`), then a model answer as ordinary lines, `g `, and 5 `c ` self-check points ("I …").
- Speaking: the same with `speak`, no `n `.
- ` | ` separates fields and never appears inside one. ` = ` and ` ; ` never appear inside a word meaning.
- Every `g` entry must appear in the text exactly as written there (same form, same capital doesn't matter). 8 to 12 entries.
- Exactly 3 questions, 3 options each. Answerable only from the text, one clearly right answer, the wrong ones plausible. Spread the right answer evenly over first, second and third place across the batch.
- One line per paragraph or turn, 1 to 3 sentences each.

Check a batch: `python tools/french/build_texts.py --try FILE` must print no problems.
