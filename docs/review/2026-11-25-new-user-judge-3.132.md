# Wordami / Gintaras 3.132: new-user judge report

Tested as a guest on a phone-sized screen (390x844), about two hours of active work, on the local copy at 127.0.0.1:47632.

## 1. Verdict

The first three lessons are the best part of the app: clear, kind, good at spelling and accent marks, and they teach before they ask. Right after lesson 3 the big yellow button on the home screen offers a conversation called "Pas gydytoją" (At the doctor's) and does nothing when tapped, and further on the app turns from a friendly lesson into a syllabus written in teacher jargon.

Scores out of 10:
- Does it work: 6
- Do I learn and remember: 7
- Ease of use: 6.5
- Looks and polish: 8
- Overall: 6.5

## 2. What I covered, and what I did not

Covered properly, as a person would (clicking and typing):
- Welcome, "Make it about you" (Sam, man, America), first lesson start.
- Lesson 1 "First words" card by card, then replayed it without accent marks.
- Lesson 2 "Hello and goodbye", both parts, with wrong answers, near misses, "I don't know", a wrong-order sentence, quit mid-lesson and resume.
- Lesson 3 "Yes, no and polite words", both parts.
- Every card type in those lessons: new word, choose, spell with letters, fill the missing letters, fill the gap, type, build, sentence builder, make a sentence, write what you hear, speaking choice (I tried "Yes, but no mic" and "Save it for later"), tips, end screens.
- Pronunciation guide (read in full), the unit Tip, the placement check (fresh profile), Settings (read in full), Practice, League and Profile tabs as a guest.
- Spanish: welcome and the first 15 or so cards of the first lesson.

Only partly covered (be aware):
- "Use it · Unit 1 · A first meeting": steps 1 to 4 of 6 (two reading, two listening). I did not reach its writing and speaking steps.
- Test out: it started the moment I tapped it (8 type-the-word questions). My session closed on question 1 and the app then said "One try a day for each unit", so I never saw its result screen.
- Conversation "Labas, Rūta!": the opening screen and first prompt only. I did not write replies.
- "Meeting up" (u244): the card list and first two cards. "Language and communication" (u240): the card list and first two cards.
- Skill unit "A1 · Meet and make a plan": the plan screen and the first vocabulary word. I did not go through phrases, grammar, read, listen, speak or write. Skill unit B1: its "look ahead" screen only.
- Desktop width (1280x800): lesson cards only. A lesson I had opened with a shortcut reopened over the page, so I have no clean view of desktop home, Practice or Profile.

Not reached at all:
- The first conversation "Labas vakaras!" (blocked, see section 3).
- Stories and recordings, the three games, Quick chat, the translator, an actual review round, "Say it later".
- Pick my face, changing About me answers, badges detail, the amber shop, Install, the offline download.
- Sound and microphone (as agreed).
- A Translate tab: on my phone screen there are four tabs (Learn, Practice, League, Profile). The translator shows as a card on Practice.

Things I reached with shortcuts rather than by earning them: units 1 and 2 were marked done to open "Use it", and later units were opened directly. Where that may have changed what I saw, I say so.

## 3. Where a real beginner gets stuck or gives up

**The moment: home screen, straight after lesson 3.**

The plan card says: "Conversation: Pas gydytoją. Chat with Mindaugas in Lithuanian. New words are underlined. Write it, like texting." with a yellow "Start conversation" button. Tapping it does nothing. No message, no error.

On the path below, the first conversation "Labas vakaras!" still says "Opens after the lesson above" with greyed-out Write and Say buttons, even though the lesson above has its green tick.

Why: two different conversations in the Lithuanian course file carry the same internal label (cv35). One is the beginner chat "Labas vakaras!" with Danutė, the other is a doctor's-visit chat with Mindaugas. The app picks up the doctor one, shows its title, then refuses to open it. The button stays dead until the learner works out for themselves that they can scroll down and tap lesson 4.

This is in the app's own course file as served here, so I expect it on the live site too, but I only tested the local copy.

Fix: give the doctor conversation its own label, and add a check that refuses to load a course with two items sharing a label. Also make the plan button never fail silently: if the thing it points at can't open, fall through to the next lesson.

**Second likely quitting point: the skill unit plan screen** ("A1 · Meet and make a plan"). After 60-odd friendly units the learner meets a long list reading "Begin production", "Begin interaction", "Begin mediation", "Required guided exchange", "Required practical table reading", "Review this unit's evidence". It reads like a course inspector's checklist.

## 4. What genuinely works well

- **Accent marks are handled better than anywhere I've seen.** Typing "aciu" gives "Nearly. Correct, but note the marks: Ačiū. č sounds like 'ch' as in church, so it is a different letter from plain c... Counted as right, but the word only moves up when you write it exactly." Fair, and it teaches.
- **Typing a letter twice for the accented one** (ss → š, uu → ū) plus the row of letter buttons. A phone user is never stuck for a letter.
- **Wrong answers explain themselves.** "You picked Prašau, which means 'Please'." "All the right words, but this phrase always goes this way round: Labas rytas." "A typo, so it counts. Check this letter."
- **"I don't know, show me"** is on every question and answers kindly: "No problem. Here it is... You will see it again in a moment." It did come back.
- **Quit and resume.** Closing mid-lesson gave "Carry on: Basics · Hello and goodbye. You stopped part way through. 18 cards to go, and your answers so far are kept." It resumed on the exact card.
- **The speaking choice.** "Can you speak out loud right now?" with mic / no mic / not now, and "Not now" quietly swaps in another card and parks the word in "Say it later". The listening card has the same escape: "Can't listen right now? Skip listening for an hour".
- **It uses my name.** "Mano vardas Samas", "Aš esu iš Amerikos", with the note that Sam becomes Samas. That is a real hook.
- **New word cards**: picture, sounds-like with the stressed part bold, a memory trick ("Sounds like a sneeze: AH-choo"), and "Built from" word-by-word breakdowns.
- **The sentence builder** explains grammar in plain words: "Diena is a 'her' word, so labas becomes laba."
- **Placement check** stops gently after two "I don't know": "You start at the beginning. No problem: the course starts from zero."
- **The look.** Warm colours, consistent cards, the parrot, big buttons. Nothing looked broken at phone size.

## 5. Complaints, by lens

### Does it work

1. **Dead "Start conversation" button after lesson 3**, and the first conversation never unlocks. See section 3. This is the one to fix first.
2. **Test out starts with no warning and burns your one daily try.** Tapping "Know this already? Test out" drops you straight into "1 of 8". When I came back it said "One try a day for each unit. Try again tomorrow". Fix: a one-line screen first ("8 questions, 6 right passes, one try a day. Start?"), and don't spend the try until a few questions are answered.
3. **Fill the gap marks the whole phrase wrong.** The card showed "_____ vakaras / Good evening". I typed "Labas vakaras" and got "Not quite. You added vakaras (evening). This one doesn't have it: Labas vakaras. You wrote: Labas vakaras vakaras". The learner knew the answer. Fix: if they type the full phrase, accept it.
4. **A double-letter typo is silently changed.** I typed "labass" and the app recorded "labaš", then told me "Here it is a plain s, not š". I never typed š. Fix: only convert a doubled letter when the result matches the answer, or show the conversion as it happens. Also worth checking any real Lithuanian word with a true double letter; I did not test one.
5. **Spanish letter tiles include a Lithuanian letter.** Spelling "tortilla" offered the tile "ą". Fix: draw decoy letters from the alphabet of the course being learned.
6. **Spanish "course didn't load" once.** A bare unstyled page: "The course didn't load. Check your connection and try again." It loaded on the next attempt. I was running two browsers at once, so this is probably my test setup, not the app.
7. **Google sign-in button is in Lithuanian** ("Tęsti naudojant „Google"") for an English-speaking beginner. May be the local setup, since Google sign-in can't work from this address. Worth a look on the live site.

### Do I learn and remember

8. **Too much retyping of the same handful of words.** Lesson 1 is 5 items and 24 questions; I typed Labas, Ačiū, Prašau and Gerai six times in a row at one point. Lesson 2 part 1 reached 29 questions for 4 phrases after a few mistakes. An impatient beginner feels drilled. Fix: cap a first lesson at about 15 questions and let tomorrow's review do the rest; never put more than two typing cards back to back.
9. **"Make your own sentences" asks for sentences nobody says.** "OK. Please.", "Good day! Hello!", "OK! Sorry!", "Thank you! Good night!". Fix: only use pairs that are a real exchange ("Thank you! / You're welcome." was a good one), or show them as a two-person mini dialogue.
10. **The first choice question has only two options**, one of which is the word just shown. It teaches nothing. Fix: hold the first question until three words are in.
11. **Tips mention words not in the lesson.** The lesson 3 tip talks about "nieko · tokio, iki · pasimatymo" and "sėkmės" before part 1 has taught any of them. Fix: split the tip per part.
12. **The same long "Before you start" tip is shown again in full** at the start of part 2 of lesson 2. Fix: show it once, then offer a "read again" link.
13. **Pronunciation guide has no speaker buttons.** It is a long page of text ("ih: a short, light i, as in bit. The verb ending -ti: zhin tih"). Fix: a play button on every example word, and put the ten most-needed lines first.
14. **Spanish lesson 1 quizzes words that are the same in English.** "What does this mean? chocolate" with the answer "chocolate"; "You picked tortilla, which means 'tortilla'"; "Spell it with the letters: tortilla" with the word printed above. Fix: in this sounds lesson, quiz the sound instead (which "sounds like" matches, which letter is silent).
15. **Late units ask you to type whole long sentences from memory.** u240 introduces "Kirčiavimas lietuvių kalboje kelia galvos skausmą net patiems lietuviams." as a "New word" and later has a "type" card for it. That tests memorising one sentence, not using the language. (I jumped here with a shortcut and only saw the card list and first cards.) Fix: at that level, type the key word or phrase inside the sentence, and build the rest from tiles.
16. **The skill unit's first vocabulary word is "Labas - hello"**, long after the learner has said it hundreds of times. Fix: skip words the learner already has as strong.

### Ease of use

17. **Skill unit wording.** "Begin production", "Begin interaction", "Begin mediation", "Required guided exchange", "Review this unit's evidence", "Back to stage". Fix: say what the learner does: "Say it your way", "Have a conversation", "Explain it to a friend", "Back to the unit".
18. **Skill unit plan is one long scroll of about 20 buttons, most greyed out.** Fix: show the next step big, the rest as a short ticked list.
19. **Speaking self-check buttons: "I got it / Close / Missed it".** "Close" reads as "close this card". Fix: "Nearly".
20. **Speaking card shows "(keys 1, 2, 3)" on a phone**, and a greyed-out bottom button repeating "How did it go?" that looks broken. Fix: hide the key hint on touch screens and drop the dead button.
21. **Lesson counts disagree.** After two sittings the plan said "2 of 3 lessons done today" while the path said "1 of 7 lessons done", because lesson 2 has two parts. Fix: call them "sessions" on the plan card, or show "part 1 of 2 done" on the path row (it does this later, in small print).
22. **End screen labels.** "5 IN THIS LESSON" (5 what?), "41% ACCURACY · 1 NEARLY (HALF EACH)". Fix: "5 new words", "1 nearly right".
23. **End screen explains too much at once**: amber, shop, rest days, crowns, badges, all in small paragraphs after lesson 1. Fix: one new idea per end screen.
24. **Use it listening step: wrong answer feedback is vague.** "Try again. Check the detail you need, or use a hint." Fix: show the transcript line on a miss, like the lessons do.

### Looks and polish

25. **Double full stop**: "Here it's Gerai. Prašau.." on the make-a-sentence feedback.
26. **Capital slip**: prompt "Yes, Please."
27. **Tiny picture jammed mid-sentence** in feedback: "Correct answer: [picture] Labas vakaras ·".
28. **Speaking reveal scrolls the picture half off the top** of the screen.
29. **Use it and skill unit windows look plainer than the lessons**: no pictures, no parrot, floating white card over a dimmed page. They feel like a different app. Fix: reuse the lesson card style.
30. **Build-the-sentence gives away the first word** by its capital letter ("Kaip" among lowercase tiles). Fix: lowercase all tiles.

## 6. Top 10 recommendations, ranked

1. **Fix the clashing conversation label** so "Labas vakaras!" opens after lesson 3 and the plan button works. Add a load-time check for duplicate labels, and make the plan button fall through to the next lesson if its target won't open.
2. **Shorten first-pass lessons.** About 15 questions, no more than two typing cards in a row, and let spaced review carry the repetition.
3. **Accept the full phrase on fill-the-gap cards**, and stop auto-converting doubled letters unless it produces the right answer.
4. **Replace nonsense "make a sentence" prompts** with real two-line exchanges using the same words.
5. **Rewrite the skill unit in plain words and show one next step at a time**, in the same card style as lessons.
6. **Put a confirm screen in front of Test out** and don't spend the daily try on an abandoned attempt.
7. **Add sound buttons to the Pronunciation guide** and trim it to the essentials first.
8. **Make tips match what the next few cards teach**, and don't repeat the unit tip in part 2.
9. **Fix the Spanish first lesson**: sound-based questions for same-as-English words, and no Lithuanian letters in the tiles.
10. **Tidy the small stuff in one pass**: "Close" → "Nearly", hide key hints on phones, "5 new words", the double full stop, "Yes, Please.", lowercase tiles.

## 7. Should a learner be able to look at other leagues, read-only?

Yes, with limits. I could not open any league as a guest, so this is a judgment on the idea.

Why yes: a league board is only motivating if you can see where it leads. Seeing the league above yours answers "what does someone a month ahead of me look like?" in minutes per week and words known. It also makes the guest League tab less empty; right now it is three numbers and one sentence.

How to design it:
- **Only the league directly above and directly below yours**, same language. Not a full browser of every league; that turns into people-watching.
- **Read-only, top 10 only**, showing nickname, face, and minutes this week. No profile taps, no challenge button, no messaging.
- **Show effort, not just XP.** "The top 10 here averaged 14 minutes a day" is something a learner can copy.
- **One line telling you what it takes to get there**: "Finish in the top 5 this week to move up."
- **Respect the privacy promise already on the Profile screen** ("Joining the league shows a nickname, your face, XP and streak to everyone"). Add "including people in neighbouring leagues", and offer a "hide me from other leagues" switch.
- **For guests**, show a sample board from a real league with names blurred, so the tab explains itself before sign-in.

Don't build it as a separate screen. A small "peek at the league above" link under your own board is enough.

## 8. Screenshots that show the main points

All in `C:\Users\bestb\AppData\Local\Temp\claude\f875b22c90f14e5f\05a5c0b9-f9b1-4004-89d2-138b2f66387c\scratchpad\shots\`

- `nu_11_conv_start.png`: home after lesson 3, "Conversation: Pas gydytoją", the dead Start conversation button.
- `nu_13_unit_tip.png`: three ticked lessons with "Labas vakaras! Opens after the lesson above" still greyed out.
- `nu_14_testout.png`: "One try a day for each unit. Try again tomorrow".
- `nu_L2b_cloze_full_16.png`: full phrase typed into the gap, marked wrong, "You wrote: Labas vakaras vakaras".
- `nu_L1_makefb_28.png`: "OK. Please." prompt and the double full stop.
- `nu_L1_speak_reveal.png`: "I got it / Close / Missed it", "(keys 1, 2, 3)", greyed "How did it go?".
- `nu_L1r_noacc_1.png`: the good accent-mark feedback for "aciu".
- `nu_L1_gaps.png`: fill-the-letters card with the letter buttons.
- `nu_04_l1_card1.png`: a new word card at its best.
- `nu_L2_tip.png`: the long "Before you start" tip.
- `nu_L1_end.png`: end-of-lesson screen.
- `nu_12_pron_guide.png`: pronunciation guide, text only.
- `nu_es1_tiles.png`: Spanish "tortilla" with the "ą" tile and the answer printed as the prompt.
- `nu_es_01_welcome.png`: the bare "course didn't load" page (probably my setup).
- `nu_skill_A1_0.png` and `nu_skill_A1_01.png`: skill unit plan and "Labas - hello" as vocabulary 1 of 8.
- `nu_16_useit_09.png`: Use it listening step.
- `nu_17_conv_ruta_0.png`: conversation opening screen (this part looks good).
- `nu_tab_league.png`, `nu_tab_practice.png`, `nu_tab_profile.png`, `nu_settings.png`: the tabs as a guest.
- `nu_desk_lesson.png`: a lesson card at desktop width.
