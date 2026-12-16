# Writing the French all-skills workshops

The Lithuanian and Spanish courses have 30 workshops each (five per level, A1 to C2). French gets the same 30, to the same standard (owner's rule: every language is written to the same standard).

Each workshop is one file, `tools/french/workshops/<id>.json`. Its model is the Spanish one, `tools/french/workshops/template/<id>.json`: same pieces, same names, same number of questions and options. Write the French file; never change the template.

## What to write
- French of France, natural and current, set in France: euros, French towns, French names, French institutions. It is not a translation. Keep each workshop's theme, purpose and difficulty, and write the French text a good French teacher would write. Where Mexico matters to the story, use something true in France.
- The level decides the grammar and words. For A1 use only present, futur proche, simple requests. Look at `tools/french/a1-units.txt` to `c2-units.txt` for what learners have met at each level.
- All English (questions, notes, meanings, tasks, explanations) must fit the French text, not the Spanish one. Language notes explain FRENCH grammar: articles, partitives, agreement, de/à with places, pronouns, subjunctive, register. Never leave an explanation about Spanish.
- English: plain British English, curly apostrophes (’), no em dashes. French: straight apostrophes ('), « » for quotes with a space inside, a space before ? ! : ; (plain spaces; the builder makes them narrow).
- No real private people, phone numbers or brands. Facts about France must be true. Politically disputed subjects: both sides fairly. No unsafe advice.

## The pieces must agree with each other
- `vocabulary`: each word appears in the workshop's reading or listening text, in that exact form.
- `support`: the words a learner may not know, each with a sentence copied exactly from the workshop's texts (reading, listening, phrases, partner turns, strategies). Cover every word that isn't in `vocabulary` or obvious. `meaning` explains the form as used there.
- Questions: answerable only from the text, one clearly right answer; keep the right answer's position varied. The listening text differs from the reading text in a detail, and the questions test that detail.
- `transfer` (read) and `listening` (hear): new short texts made of the workshop's own language. `answers` lists everything a fair teacher accepts, in English and in French, with and without the article or preposition, and digits for numbers and times.
- `interaction`: the learner asks a short question to check something, the partner answers; `replies` keys stay the same.
- `preparation`: `model` is exactly its lines joined with spaces, and its word count is inside `range`.
- `pattern`: explain the pattern in the phrases numbered in `phraseNumbers`.
- A value starting with `=` stays as it is. `id`, `band`, `key`, `range`, `kind` and `phraseNumbers` stay as they are. `answer` is the position of the right option and may change.
- Capstones are put together by the app from two other workshops; don't write them (their one joining sentence is in tools/french/joins.json).
- `document` is worked out by the app from `form`; fill it in so the checker passes, with the same labels and values as `form`.
- From B1 up, `preparation` lines may reuse whole sentences of the workshop's own reading and phrases, as the template does.
- The finished A1 files (`A1.json`, `A1-shopping.json`, `A1-home.json`, `A1-travel.json`) show the tone and the standard.

Check: `python tools/french/check_workshop.py tools/french/workshops/<id>.json` must print "no problems". Then reread all the French once as a French copy editor, and all the English once against the French.
