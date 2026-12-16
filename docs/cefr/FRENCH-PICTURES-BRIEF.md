# Pictures for the French conversations

Every reply the learner gives in a conversation is recalled from a small picture and a one-line caption (the instruction), as in Lithuanian and Spanish. Each of the 399 French replies needs one picture.

- `output/french-pictures/conversations.txt`: every conversation, with the partner's lines and YOUR lines (`id | YOU: French | English | caption`).
- `output/french-pictures/library.txt`: the drawings we have: `name | what it shows | which replies it is used for now`. Files: `pics/art-v2/lt-dialogue-<name>.webp`. Look at a file (Read shows it) whenever the words leave any doubt.

For each reply choose the drawing that shows what the reply MEANS here, so that caption + picture are enough to recall it. 
- The picture must never contradict the reply or the conversation: wrong number, time, day, amount, object, direction, weather, yes for no. No dollar signs, pesos, or Vilnius / Mexico landmarks: France uses €. A picture with no detail beats one with a wrong detail.
- It should add something: not the same drawing twice in one conversation, unless the two replies mean the same.
- Don't force a match. If nothing fits, ask for a new drawing: simple and flat, like the others: one or two objects or symbols on a plain card, no words except numbers, times, € amounts and ? or !, no named people, nobody's sex or age shown unless the reply needs it.

Output: one JSON file, an object with every reply id of your conversations as a key:
`"cv1:1": {"use": "es-b1-morning-v1"}` or `"cv1:3": {"new": "fr-short-name-v1", "alt": "One plain sentence saying what is drawn.", "draw": "What to draw, object by object."}`
The same new drawing may serve several replies: give the full entry once and `{"use": "fr-short-name-v1"}` after that.
Expect roughly two thirds reused; what matters is that each one is right.
