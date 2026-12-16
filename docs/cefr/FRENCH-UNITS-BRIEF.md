# Writing vocabulary units for the French course (B2 to C2)

Read tools/french/b1-units.txt (or b1-units.draft) first, at least ten units: that is the tone, the size and the format.

## Format (exact, one thing per line)
```
== u200 | French title | English title | unit tip
! speaking tip
-- u200a | lesson title | tip for cards 1-5 | tip for cards 6-10 | tip for cards 11-15
French | English | note | accepted alternative;another
```
- 15 cards per unit in one lesson (`a`), so exactly 3 lesson tips. Never 16 (that needs a fourth tip).
- note and alternatives are optional; with alternatives and no note write `French | English | | alternative`.
- Nouns with un/une/le/la/l'/les. Adjectives in the masculine, the feminine as an alternative. Verbs in the infinitive. At least 3 cards per unit are phrases or short sentences people really say.
- Straight apostrophes ('), a space before ? ! : ; — the builder makes it narrow. ` | ` only between fields, `;` only between alternatives.

## What makes a good unit
- French as used in France today, at the level asked for. Words an educated adult uses, with common collocations, not dictionary curiosities.
- The 15 cards belong together and are different from each other: no two cards with the same English, and no card that already exists anywhere in tools/french/*-units.txt or in the other drafts (check with grep).
- English: plain, natural, British, and precise enough that a learner can tell which French word is wanted ("to lay off, to dismiss"). Say (everyday), (formal) when the register matters.
- Tips teach one thing each: a trap, a difference between two words of the unit, a false friend, a pattern. Short, concrete, a little dry humour. Put French words being discussed in <b>…</b> and say what they mean in the same breath.
- Every claim must be true: grammar, pronunciation (which letters are silent), etymology, customs, law, dates, numbers. If you aren't sure, leave it out. No stereotypes at anyone's expense, nothing unsafe presented as advice, no party politics.
- The unit tip is about the theme or culture; the speaking tip is something to do with your voice for two or three of these cards.

## Check
`python tools/french/try_units.py FILE` (PYTHONIOENCODING=utf-8) must print "no problems".
