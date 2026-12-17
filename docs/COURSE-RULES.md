# Course rules

Approved by the owner on 17 December 2026, for Lithuanian, Spanish, French and every language added later. Nothing here changes without the owner's yes.

`tools/check_course_rules.py` walks the whole path of every language and enforces these rules in the release checks. The steps and their core words are in `tools/course_rules.json`. A new language fills in the same file first; it is not finished until the check passes.

## How the course is built

1. **Nothing is asked before it is taught.** This covers lessons, conversations, "Use it" activities, stories and workshops.
2. **Every unit has the same shape:** learn the words, practise from easy to hard, then use them.
3. **Every unit builds on the last** and brings earlier words back in new sentences. A phrase brings at most two new words, unless it is taught whole as a ready phrase.
4. **A workshop closes a group of units** and uses what they taught. At most 1 word in 10 may be new, after the words it teaches itself at the start.
5. **Everything stays locked until what it needs has been taught.** A missing microphone never blocks anyone.
6. **Every language follows the same rules and the same ten steps.**

## Which words come first

A word goes early when it passes these tests, in this order:

1. Would you need it in your first days there? ("help" and "toilet" before "purple")
2. Does it unlock many sentences? ("I want", "where is", "and", "because")
3. Is it very common?

Sets are split up and taught where they are used ("a red shirt" while shopping, not twelve colours at once). Numbers 1 to 10 and the days of the week stay whole. Useful phrases are taught whole first, and their grammar is explained later.

## The ten steps of the beginner course

Each step is a small group of units. A unit belongs to one step, and the steps come in this order.

| Step | What you learn |
|---|---|
| 1. Say hello and get unstuck | hello, goodbye, please, thank you, yes, no, sorry, I don't understand, help; the sounds; numbers 1 to 10 |
| 2. Say who you are | I am, my name is, I'm from, I live in, I speak, I work, not, and |
| 3. Get what you need | I want, I have, I can, I need; water, coffee, bread |
| 4. Ask and get around | what, where, who, how much, prices; station, bus, ticket, toilet, left, right; but, because |
| 5. Make a plan | today, tomorrow, the days, clock times, when, I'm going to |
| 6. Talk about your life | what you do every day, eat, go, know, like |
| 7. Your people and home | mother, father, friend, house; big, small |
| 8. Food and shopping | the bill, the menu, clothes, a few colours, cheap, expensive |
| 9. Yesterday and tomorrow | yesterday, was, went, did; then will and "used to" |
| 10. Trouble and weather | it hurts, doctor, ill, lost; cold, rain |

After step 10 come travel, hotels, opinions and the higher levels.

**Lithuanian endings** come in this order: from (*iš Lietuvos*), live in (*Vilniuje*), then to the shop and I have (*į parduotuvę*), then there is no and don't have, then with and by (*su pienu*, *autobusu*), and giving something to someone last.

**Mexican Spanish** teaches the simple past (*comí*) before the "used to" past (*comía*), and *ustedes*, not *vosotros*.

## Why this order

Forty real course plans were opened on 17 December 2026: schools, universities, official courses and courses for people moving abroad (`output/research/research_notes/School syllabus order/`). Steps 1 and 2 are what nearly all of them do. In the middle they differ, and this course puts getting around before family because its learners are mostly adults. Teaching "because" early is our own choice. No study shows that one exact order is best.

## Tools

- `tools/check_course_rules.py`: the rules, on the whole path of every language. `tools/course_rules_known.json` lists what was still wrong when the check was written; it may only get shorter.
- `tools/place_workshops.py <language>`: where each workshop can sit, and which words hold it back.
- `tools/check_course_move.py`: learners on an older order (`tools/course_orders/`) keep everything. Save the old order there before moving units.
- `tools/check_workshop_locks.py`: workshops never hold anyone up, with the microphone blocked.

## Moving lessons

- A lesson keeps its id when it moves, so its progress and its recordings stay valid. A finished lesson stays finished.
- The list of moves is shown to the owner before anything moves. New paid recordings need the owner's yes, with the price.
