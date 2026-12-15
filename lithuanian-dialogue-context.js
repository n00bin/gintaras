/* Bounded native/context-first upgrades. Original language packs, dialogue IDs and audio remain intact. */
(()=>{'use strict';
const diagramNames=['group-action-v1','pay-offer-v1','reciprocal-home-v1','reciprocal-origin-v1','restaurant-question-v1','straight-right-v2','train-arrival-v2','unclear-route-v2','word-question-v1','work-attitude-v1','work-home-v1','work-question-v1','old-town-v1'];
diagramNames.push("rain-cold-v6","flat-compliment-v6","room-layout-v6","bathroom-question-v6","tea-offer-v6","tea-accept-cold-v6","coffee-request-v6","cold-room-v6","close-window-v6","dark-room-v6","light-switch-v6","tired-happy-choice-v6","hospitality-close-v6","weekend-question-v6","basketball-like-v6","basketball-dislike-v6","hobby-options-v6","music-question-v6","music-listen-v6","music-like-v6","saturday-concert-v6","cinema-invite-v6","time-offer-v6","counter-time-v6","accept-seven-v6","cafe-meeting-v6","cinema-goodbye-v6","saturday-late-message-v6");
diagramNames.push(...["lake-rain-decline-v1","accept-not-eaten-v1","coffee-cup-v1","tea-cake-v1","cold-water-going-v1","sister-joins-agree-v1","station-two-deal-bye-v1","late-apology-clock-v1","reason-forgot-v1","reason-restaurant-location-v1","deny-repair-location-v1","missed-message-v1","morning-sleep-v1","ate-already-v1","not-eaten-yet-v1","next-time-apology-v1"]);
diagramNames.push(...["holiday-seaside-v1","visit-friends-v1","one-week-v1","no-train-choose-bus-v1","invite-yes-fun-v1","invite-think-v1","tomorrow-work-v1","good-luck-bye-v1"]);
diagramNames.push(...["cv14-weekend-fun-v1","cv14-town-stroll-v1","cv14-meet-friend-v1","cv14-restaurant-meal-v1","cv14-meal-liked-price-v1","cv14-meal-not-liked-v1","cv14-meal-price-v1","cv14-home-cold-v1","cv14-film-at-home-v1","cv14-next-weekend-v1"]);
const diagram=name=>'pics/art-v2/lt-dialogue-'+name+'.webp';
const refs={buy:['i-m-buying-bread','lt-i-m-buying-bread-female-v1'],search:['i-m-looking-for-the-station','lt-i-m-looking-for-the-station-female-v1'],hurry:['i-m-in-a-hurry','lt-i-m-in-a-hurry-female-v1'],student:['i-am-a-student','a1x-studente'],dog:['es-dog'],station:['station'],jonas:['portrait-jonas'],ruta:['portrait-ruta'],antanas:['portrait-antanas']};
const descriptions={buy:'The learner is buying bread at a checkout.',search:'The learner is looking for the station, with a map.',hurry:'The learner is hurrying to the meeting.',student:'The selected practice role is a student.',dog:'The dog in the scene belongs to Antanas; the learner is outside this cue.',station:'The friends are waiting at the station.',jonas:'Jonas, the named friend at the party.',ruta:'Rūta, the named friend who has offered to pay.',antanas:'Antanas, the named person helping in the old town.',
 'group-action-v1':'A question directed to two friends and their activity.','pay-offer-v1':'Money is offered from the viewer toward the counter.','reciprocal-home-v1':'Exchange information about where people live.','reciprocal-origin-v1':'Exchange information about where people are from.','restaurant-question-v1':'A question about finding the restaurant.','straight-right-v2':'An illustrative route goes forward, then right. This is not a geographic walking map.','train-arrival-v2':'A train is arriving on the railway.','unclear-route-v2':'The route is not clear yet; ask for clarification. This is not a geographic walking map.','word-question-v1':'A question about the meaning of an expression in the native message.','work-attitude-v1':'A question about feelings toward the work already mentioned.','work-home-v1':'A work-from-home practice role.','work-question-v1':'A question about a person’s work.','old-town-v1':'Historic-looking buildings in the old-town scene; a schematic context.'};
Object.assign(descriptions,{"rain-cold-v6":"Raindrops and a cold thermometer set the current weather; no forecast or temperature is asserted.","flat-compliment-v6":"A small, welcoming flat interior as context for a guest’s compliment; no actual floor plan is claimed.","room-layout-v6":"A simple living room, kitchen and bedroom are already identified; the bathroom is not marked, preserving the question.","bathroom-question-v6":"A house and a separate bathroom symbol with a question; no room or door location is supplied.","tea-offer-v6":"A host offers tea; this is the current scene, not a saved drink preference.","tea-accept-cold-v6":"The selected tea branch and the guest feeling cold; no persistent preference is implied.","coffee-request-v6":"The guest declines the offered tea and requests coffee; the image does not say the request was accepted.","cold-room-v6":"A cold room and open window prompt a response; no outside temperature or cause is stated.","close-window-v6":"An open window changes to a closed window; the requested action is grounded in the preceding exchange.","dark-room-v6":"The room is dim before the learner is asked to turn on the light.","light-switch-v6":"A wall switch in the dark room; no action is shown as already completed.","tired-happy-choice-v6":"Two emotional response possibilities are equally visible; no learner gender, feeling or answer is assumed.","hospitality-close-v6":"A neutral close to a visit where a drink was offered; no meal or served food is added to the story.","weekend-question-v6":"Two friends begin a weekend conversation; no personal calendar or preference is filled in.","basketball-like-v6":"Rūta asks about basketball and the learner can express liking it; not a cultural fact about everyone.","basketball-dislike-v6":"Rūta asks about basketball and the learner can express disliking it; both answers remain valid.","hobby-options-v6":"Reading, travel and cooking are selectable fictional practice responses, not saved interests.","music-question-v6":"Rūta asks about music; no liking or listening answer is preselected.","music-listen-v6":"The response is about listening to music; the music itself is not a specific genre.","music-like-v6":"A positive reaction to music, without promising attendance at the concert.","saturday-concert-v6":"A concert is a story event on Saturday; no venue, clock time, booking or attendance promise is supplied.","cinema-invite-v6":"A friend invites the learner to the cinema on Saturday; the cinema is the destination, not the meeting point.","time-offer-v6":"Two distinct possible meeting times, seven and eight; neither is accepted before the friend responds.","counter-time-v6":"After the eight o’clock proposal, the friend counters with seven; this cue belongs only after that reply.","accept-seven-v6":"The learner accepts seven after the counterproposal; the clock is not a device calendar.","cafe-meeting-v6":"The meeting point is by the café; the cinema remains a separate destination.","cinema-goodbye-v6":"They have agreed to meet Saturday for the cinema; no real booking or additional time is implied.","saturday-late-message-v6":"At the existing 6:55 p.m. story stage, the learner is anticipating being late; no arrival after seven or elapsed delay is shown."});
Object.assign(descriptions,{"lake-rain-decline-v1":"Rain cloud above waves crossed out.","accept-not-eaten-v1":"Green check beside an empty plate.","coffee-cup-v1":"Steaming cup with a coffee bean mark.","tea-cake-v1":"Cup with a hanging tea bag and tag beside a slice of cake.","cold-water-going-v1":"Footprint trail approaches cold-water waves beside a thermometer.","sister-joins-agree-v1":"Three figures, a joining arrow and a green check.","station-two-deal-bye-v1":"Fixed station platform and a separate clock showing two; a hand waves.","late-apology-clock-v1":"Clock changes from ten to eleven beside an apology gesture.","reason-forgot-v1":"Calendar reminder beside a thought bubble.","reason-restaurant-location-v1":"Folded map with a restaurant storefront and question bubble.","deny-repair-location-v1":"Cross mark and arrow beside a folded map with a restaurant storefront.","missed-message-v1":"Text message beside a crossed-out eye.","morning-sleep-v1":"Sun over a bed with sleep marks.","ate-already-v1":"Plate with crumbs beside a green check.","not-eaten-yet-v1":"Clock showing eleven before an empty plate.","next-time-apology-v1":"Calendar, forward arrow and apology gesture."});
Object.assign(descriptions,{"holiday-seaside-v1":"Sun, waves and a travel suitcase.","visit-friends-v1":"Doorway with a visitor approaching two people.","one-week-v1":"Calendar with seven highlighted day spaces.","no-train-choose-bus-v1":"Train crossed out beside a selected bus.","invite-yes-fun-v1":"Smiling pair with a check mark and star.","invite-think-v1":"Person beside a thought bubble and calendar.","tomorrow-work-v1":"Calendar advances one marked day above a briefcase.","good-luck-bye-v1":"Star followed by a person raising an open hand to wave."});
Object.assign(descriptions,{"cv14-weekend-fun-v1":"Two friends, a calendar and a smiling face.","cv14-town-stroll-v1":"A person walks along a small town street.","cv14-meet-friend-v1":"Two people approach one another to meet.","cv14-restaurant-meal-v1":"Two plates and forks on a restaurant table.","cv14-meal-liked-price-v1":"A meal beside a smile and a price receipt.","cv14-meal-not-liked-v1":"A meal beside an unhappy face.","cv14-meal-price-v1":"A meal, a receipt and coins.","cv14-home-cold-v1":"A home beside a snowflake and thermometer.","cv14-film-at-home-v1":"A person watches a film on a screen at home.","cv14-next-weekend-v1":"Two friends, a calendar and a repeating arrow."});
diagramNames.push('cv7-no-plans-ask-back-v1','cv7-positive-music-listening-v1');
diagramNames.push('cv31-ask-sea-v1','cv31-how-long-v1','cv31-thanks-bus-station-v1','cv31-yes-from-v1','cv31-not-yet-sea-v1','cv31-like-forest-sea-v1','cv31-suitcase-light-v1','cv31-suitcase-heavy-v1','cv31-thanks-bye-v1');
Object.assign(descriptions,{"cv31-ask-sea-v1": "A person raises a hand; a question bubble shows sea waves.", "cv31-how-long-v1": "A bus beside a clock with a question mark.", "cv31-thanks-bus-station-v1": "A heart beside a bus-stop sign with a question mark.", "cv31-yes-from-v1": "A green check beside a globe with a location pin.", "cv31-not-yet-sea-v1": "Sea waves, a crossed-out eye, a no mark and an hourglass.", "cv31-like-forest-sea-v1": "Trees and sea waves under a heart.", "cv31-suitcase-light-v1": "A no mark beside a suitcase and a feather.", "cv31-suitcase-heavy-v1": "A yes mark beside a suitcase under a heavy kg weight, with downward arrows.", "cv31-thanks-bye-v1": "A person waves goodbye beside a heart."});
Object.assign(descriptions,{'cv14-meal-liked-price-v1':'A meal and smile beside a bill with a tall stack of coins and an upward arrow, suggesting high cost.','cv14-meal-price-v1':'A meal beside a bill, a tall stack of coins and an upward arrow, suggesting high cost.','cv7-no-plans-ask-back-v1':'A person shrugs beside a blank calendar, with a question bubble passed back toward a friend.','cv7-positive-music-listening-v1':'A person listens through headphones; music notes and a heart show a positive response.'});
/* (3.205) cv31 v2 cues after the 3.204 review */
diagramNames.push('cv31-how-long-v2','cv31-thanks-bus-station-v2','cv31-like-forest-sea-v2');
Object.assign(descriptions,{"cv31-how-long-v2": "A bus beside a clock with a shaded span and a question mark.", "cv31-thanks-bus-station-v2": "A heart beside a bus station building with bus bays and a question mark.", "cv31-like-forest-sea-v2": "Trees and sea waves with a thumbs-up."});
diagramNames.push('cv32-caught-cold-v1','cv32-cough-runny-v1','cv32-head-spinning-v1','cv32-back-hurts-v1','cv32-need-medicine-v1','cv32-sea-allowed-v1','cv32-agree-thanks-v1','cv32-feel-better-v1');
Object.assign(descriptions,{"cv32-caught-cold-v1": "A person with a runny nose and a tissue box beside a snowflake and cold wind.", "cv32-cough-runny-v1": "A yes mark, a person coughing with a runny nose, and a tissue box.", "cv32-head-spinning-v1": "A yes mark beside a face with spinning swirls above it.", "cv32-back-hurts-v1": "A no mark beside a person with a red pain mark on the back.", "cv32-need-medicine-v1": "A medicine bottle and pills with a question mark.", "cv32-sea-allowed-v1": "A person, an arrow toward the sea and a question bubble.", "cv32-agree-thanks-v1": "A green check beside a big heart and a small heart.", "cv32-feel-better-v1": "A smiling face beside an upward arrow and a heart."});
diagramNames.push('cv33-robbed-v1','cv33-yesterday-town-v1','cv33-passport-money-v1','cv33-fine-no-doctor-v1','cv33-embassy-where-v1','cv33-thanks-much-v1');
Object.assign(descriptions,{"cv33-robbed-v1": "A masked thief runs off with a red bag; a red exclamation mark.", "cv33-yesterday-town-v1": "A calendar pointing back one day beside town buildings.", "cv33-passport-money-v1": "A passport plus a stack of banknotes.", "cv33-fine-no-doctor-v1": "A smiling face beside a crossed-out doctor bag.", "cv33-embassy-where-v1": "A columned embassy building with a flag and a question mark.", "cv33-thanks-much-v1": "One big heart and two small hearts."});
/* (3.206) cv32/cv33 v2 cues after the 3.205 review */
diagramNames.push('cv32-cough-runny-v2','cv32-back-hurts-v2','cv33-fine-no-doctor-v2');
Object.assign(descriptions,{"cv32-cough-runny-v2": "A yes mark, a person coughing white puffs with a runny nose, and a tissue box.", "cv32-back-hurts-v2": "A no mark beside a person with a red pain mark on the upper back.", "cv33-fine-no-doctor-v2": "A smiling face beside a crossed-out stethoscope."});
diagramNames.push('cv34-learning-lt-v1','cv34-seriously-thanks-v1','cv34-from-ask-back-v1','cv34-how-long-here-v1','cv34-like-here-v1','cv34-tell-more-v1','cv34-idea-come-v1','cv34-ask-number-v1','cv34-talk-tomorrow-v1');
Object.assign(descriptions,{"cv34-learning-lt-v1": "A yes mark beside an open book with the Lithuanian flag colours.", "cv34-seriously-thanks-v1": "A surprised face, a question-and-exclamation mark and a heart.", "cv34-from-ask-back-v1": "A globe with a pin, an arrow to the other person and a question mark.", "cv34-how-long-here-v1": "Stacked calendars beside a pin flag and a question mark.", "cv34-like-here-v1": "Town buildings with a thumbs-up and a question mark.", "cv34-tell-more-v1": "A surprised face with an exclamation mark and a speech bubble with dots.", "cv34-idea-come-v1": "A light bulb, a check mark and a person walking toward an arrow.", "cv34-ask-number-v1": "A phone keypad with a question mark.", "cv34-talk-tomorrow-v1": "Two speech bubbles with a heart, a waving hand and a calendar pointing to the next day."});
diagramNames.push('cv35-head-throat-v1','cv35-since-temperature-v1','cv35-night-cough-tea-v1','cv35-work-question-v1','cv35-understood-thanks-v1');
Object.assign(descriptions,{"cv35-head-throat-v1": "A pained face with red pain marks at the head and the throat.", "cv35-since-temperature-v1": "A calendar pointing back a day, a thermometer and a yes mark.", "cv35-night-cough-tea-v1": "A moon, a person coughing, a cup of tea and a honey jar.", "cv35-work-question-v1": "A person, an arrow toward an office building, and a question mark.", "cv35-understood-thanks-v1": "A check mark for understood beside a big heart."});
diagramNames.push('cv36-from-two-years-v1','cv36-reception-v1','cv36-languages-v1','cv36-people-learn-v1','cv36-shifts-start-v1','cv36-great-thanks-v1');
Object.assign(descriptions,{"cv36-from-two-years-v1": "A globe with a pin, an arrow to the Lithuanian flag and two calendars marked 2.", "cv36-reception-v1": "A yes mark and a person behind a hotel reception desk with a bell.", "cv36-languages-v1": "Speech bubbles marked EN and FR, and a smaller one marked LT.", "cv36-people-learn-v1": "Two speech bubbles, a book with Lithuanian flag colours and an upward arrow.", "cv36-shifts-start-v1": "A yes mark, a sun and a moon for day and night shifts, a calendar and a question mark.", "cv36-great-thanks-v1": "Two speech bubbles, a star and a heart."});
/* (3.208) cv36 role cue v2 */
diagramNames.push('cv36-from-two-years-v2');
Object.assign(descriptions,{"cv36-from-two-years-v2": "The Irish flag, an arrow to the Lithuanian flag and two calendars marked 2."});
diagramNames.push('cv37-calling-flat-free-v1','cv37-rent-price-v1','cv37-dog-allowed-v1','cv37-come-tomorrow-v1','cv37-great-see-tomorrow-v1');
Object.assign(descriptions,{"cv37-calling-flat-free-v1": "A phone, a block of flats with a key, and a question mark.", "cv37-rent-price-v1": "A block of flats, a banknote, a calendar month and a question mark.", "cv37-dog-allowed-v1": "A dog beside a block of flats with a question mark.", "cv37-come-tomorrow-v1": "A yes mark, a calendar pointing to the next day, an evening sun, an office with an arrow to the flats, and a question mark.", "cv37-great-see-tomorrow-v1": "A thumbs-up, a calendar pointing to the next day and a waving hand."});
diagramNames.push('cv38-return-jacket-v1','cv38-too-big-colour-v1','cv38-here-receipt-v1','cv38-blue-smaller-v1','cv38-try-where-v1');
Object.assign(descriptions,{"cv38-return-jacket-v1": "A jacket with an arrow turning back to the shop counter.", "cv38-too-big-colour-v1": "A jacket with arrows pointing outward for too big, and a crossed-out colour swatch.", "cv38-here-receipt-v1": "A yes mark and a receipt being handed over.", "cv38-blue-smaller-v1": "A red jacket, an arrow, a smaller blue jacket and a question mark.", "cv38-try-where-v1": "A yes mark, a small heart for thanks, a fitting room with a curtain and a question mark."});
diagramNames.push('cv39-great-norway-v1','cv39-mountains-sea-v1','cv39-tent-cheaper-v1','cv39-gladly-save-v1');
Object.assign(descriptions,{"cv39-great-norway-v1": "A star, a dream bubble with the Norwegian flag, and an arrow to Norway.", "cv39-mountains-sea-v1": "Mountains and sea waves with a thumbs-up and sparkles.", "cv39-tent-cheaper-v1": "A tent beside coins with a downward arrow: cheaper.", "cv39-gladly-save-v1": "A yes mark and a travel suitcase, plus a savings jar with a coin going in."});
diagramNames.push('cv40-late-loud-v1','cv40-birthday-early-v1','cv40-thanks-quiet-ten-v1','cv40-love-come-night-v1');
Object.assign(descriptions,{"cv40-late-loud-v1": "A person apologising, a clock at eleven, and a loudspeaker playing loudly.", "cv40-birthday-early-v1": "A birthday cake, then an early alarm clock and an office building.", "cv40-thanks-quiet-ten-v1": "A heart, a clock at ten, a crossed-out loudspeaker and a weekday calendar.", "cv40-love-come-night-v1": "A yes mark, a cake and a moon for good night."});
diagramNames.push('cv41-summers-village-v1','cv41-play-swim-v1','cv41-granny-baked-v1','cv41-rarely-miss-v1');
Object.assign(descriptions,{"cv41-summers-village-v1": "An arrow back in time, the summer sun, and a grandmother at a country house.", "cv41-play-swim-v1": "An arrow back in time, a child with a ball, and children swimming in a lake.", "cv41-granny-baked-v1": "An arrow back in time, a yes mark, a grandmother and a cake.", "cv41-rarely-miss-v1": "A calendar with just one day marked, and a person thinking of the country house."});
/* (3.210) cv39 v2 cues */
diagramNames.push('cv39-tent-cheaper-v2','cv39-gladly-save-v2');
Object.assign(descriptions,{"cv39-tent-cheaper-v2": "A tent beside coins with a downward arrow: cheaper.", "cv39-gladly-save-v2": "A yes mark and a travel suitcase, plus a savings jar with coins going in."});
diagramNames.push('cv42-said-tomorrow-v1','cv42-ten-office-v1','cv42-asked-report-v1','cv42-sure-tell-v1');
Object.assign(descriptions,{"cv42-said-tomorrow-v1": "A yes mark, the boss saying that a meeting is on the next day.", "cv42-ten-office-v1": "A clock at ten beside an office door with a name plate.", "cv42-asked-report-v1": "The boss asking whether a report is ready.", "cv42-sure-tell-v1": "A yes mark, a message passed on to the boss: it will be sent by evening."});
diagramNames.push('cv43-colleague-v1','cv43-friend-sister-v1','cv43-host-house-v1','cv43-sure-together-v1');
Object.assign(descriptions,{"cv43-colleague-v1": "Two people with a shared laptop on a desk: colleagues.", "cv43-friend-sister-v1": "A friend linked to a woman who is singing: the friend's sister.", "cv43-host-house-v1": "A man at a grill beside his house.", "cv43-sure-together-v1": "A yes mark and two people walking off together."});
diagramNames.push('cv44-soup-cold-v1','cv44-thanks-no-cream-v1','cv44-water-lemon-v1','cv44-very-kind-v1');
Object.assign(descriptions,{"cv44-soup-cold-v1": "A person raising a hand beside a bowl of soup and a snowflake: the soup is cold.", "cv44-thanks-no-cream-v1": "A heart, a bowl of soup and a crossed-out pot of sour cream.", "cv44-water-lemon-v1": "A glass of water with a lemon slice and a question mark.", "cv44-very-kind-v1": "A smiling face and a heart."});
diagramNames.push('cv45-ticket-kaunas-v1','cv45-today-return-v1','cv45-when-train-v1','cv45-ok-card-v1');
Object.assign(descriptions,{"cv45-ticket-kaunas-v1": "One ticket and an arrow to a town: one ticket to a city.", "cv45-today-return-v1": "A calendar for today, a there-and-back arrow and a ticket.", "cv45-when-train-v1": "A train on rails beside a clock and a question mark.", "cv45-ok-card-v1": "A yes mark and a bank card with a question mark."});
diagramNames.push('cv46-too-much-agree-v1','cv46-pay-on-time-v1','cv46-two-years-v1','cv46-agreed-email-v1');
Object.assign(descriptions,{"cv46-too-much-agree-v1": "Rising coins crossed out, and two people meeting to agree.", "cv46-pay-on-time-v1": "A calendar and check for paying on time, a sparkling cared-for home, and a small rise with a question mark.", "cv46-two-years-v1": "A contract and a big 2 with a question mark.", "cv46-agreed-email-v1": "A yes mark, a contract and an arrow to an envelope."});
diagramNames.push('cv47-bill-error-v1','cv47-not-abroad-v1','cv47-keep-refund-v1','cv47-thanks-email-v1');
Object.assign(descriptions,{"cv47-bill-error-v1": "A bill with a red warning mark: there is a mistake.", "cv47-not-abroad-v1": "A phone, a globe for calls abroad, a bill, and a no mark.", "cv47-keep-refund-v1": "A person who keeps the phone with them, and money coming back.", "cv47-thanks-email-v1": "A heart and an email envelope with a check mark."});
diagramNames.push('cv48-heard-disagree-v1','cv48-more-people-v1','cv48-buses-permits-v1','cv48-sometimes-right-v1');
Object.assign(descriptions,{"cv48-heard-disagree-v1": "An ear for \"I heard\", a no mark for disagreeing, and a light bulb for a good idea.", "cv48-more-people-v1": "A globe, a crossed-out car, and more people coming.", "cv48-buses-permits-v1": "A yes mark, a bus, and a disability permit sign.", "cv48-sometimes-right-v1": "A heart, the friend, and a check mark: you are right too."});
diagramNames.push('cv49-patience-listen-v1','cv49-delegate-v1','cv49-lead-team-v1','cv49-dept-learn-v1');
Object.assign(descriptions,{"cv49-patience-listen-v1": "An hourglass for patience, an ear for listening, and two people calming a conflict.", "cv49-delegate-v1": "A person with too many tasks, and an arrow handing work to a team.", "cv49-lead-team-v1": "A person above a team with an upward arrow: more responsibility, leading a team.", "cv49-dept-learn-v1": "An office building for a department, an open book and an upward arrow: keep learning."});
diagramNames.push('cv50-back-week-v1','cv50-furniture-v1','cv50-lower-here-v1','cv50-work-computer-v1');
Object.assign(descriptions,{"cv50-back-week-v1": "A sore back, a calendar marked 7, and a morning sun.", "cv50-furniture-v1": "An arrow back in time and a person carrying a sofa.", "cv50-lower-here-v1": "A no mark and a person with a pain mark low on the back.", "cv50-work-computer-v1": "A laptop with a question mark."});
diagramNames.push('cv51-beach-mountains-v1','cv51-both-v1','cv51-croatia-day-v1','cv51-deal-hotel-v1');
Object.assign(descriptions,{"cv51-beach-mountains-v1": "The Greek flag and a beach with a bored face, and mountains with a check: you prefer the mountains.", "cv51-both-v1": "Sea and mountains together with a question mark.", "cv51-croatia-day-v1": "Mountains with the morning sun, then the sea with the afternoon sun.", "cv51-deal-hotel-v1": "A check mark, the evening moon, a phone and a hotel: you will look for a hotel tonight."});
diagramNames.push('cv52-too-much-v1','cv52-check-tables-v1','cv52-tomorrow-help-v1');
Object.assign(descriptions,{"cv52-too-much-v1": "A tall pile of work, a report and a calendar marked Friday.", "cv52-check-tables-v1": "A table of figures with a check and a question mark: could you check the figures?", "cv52-tomorrow-help-v1": "A calendar pointing to tomorrow with a check, and help passed back to the colleague next time."});
diagramNames.push('cv53-sorry-birthday-v1','cv53-right-hospital-v1','cv53-better-never-again-v1','cv53-coffee-treat-v1');
Object.assign(descriptions,{"cv53-sorry-birthday-v1": "A person apologising beside a birthday cake crossed out: you missed the birthday.", "cv53-right-hospital-v1": "A yes mark, a phone you should have used, and a hospital.", "cv53-better-never-again-v1": "A smiling face for better now, and a no mark: it will not happen again.", "cv53-coffee-treat-v1": "A heart, a coffee cup and a calendar marked Saturday."});
diagramNames.push('cv54-broken-v1','cv54-receipt-refund-v1','cv54-money-back-v1');
Object.assign(descriptions,{"cv54-broken-v1": "An arrow back in time, headphones with a broken line, and a no mark: they no longer work.", "cv54-receipt-refund-v1": "A yes mark, the receipt, and money coming back.", "cv54-money-back-v1": "Money coming back, the headphones, and an unhappy face: you did not like them."});
diagramNames.push('cv55-talk-tree-v1','cv55-branches-light-v1','cv55-cut-few-v1','cv55-thanks-cake-v1');
Object.assign(descriptions,{"cv55-talk-tree-v1": "A person speaking beside the neighbour’s apple tree in the evening.", "cv55-branches-light-v1": "The apple tree over the fence blocking the sun, and small plants that do not grow.", "cv55-cut-few-v1": "A check mark, the apple tree and garden shears: cut just a few branches.", "cv55-thanks-cake-v1": "A heart, a cake, and the neighbour: you will bake a cake and share it."});
diagramNames.push('cv56-other-job-v1','cv56-first-search-v1','cv56-talk-boss-v1','cv56-any-time-v1');
Object.assign(descriptions,{"cv56-other-job-v1": "A heart for understanding, your friend, an office, and a question mark: another job already?", "cv56-first-search-v1": "Step 1 look for a new job, step 2 leave.", "cv56-talk-boss-v1": "Your friend telling the boss what he does not like.", "cv56-any-time-v1": "A heart, a phone and a question: let me know how it went."});
diagramNames.push('cv57-discuss-pay-v1','cv57-grown-v1','cv57-market-v1','cv57-compromise-v1','cv57-appreciate-v1');
Object.assign(descriptions,{"cv57-discuss-pay-v1": "A check mark, a chart of the year’s results and money: discuss your salary.", "cv57-grown-v1": "A person with a growing pile of responsibilities and an upward arrow.", "cv57-market-v1": "A market chart and fifteen per cent.", "cv57-compromise-v1": "A handshake and a written agreement.", "cv57-appreciate-v1": "A heart, an ear for listening, and the manager."});
diagramNames.push('cv58-sorry-check-v1','cv58-right-sea-v1','cv58-suite-v1','cv58-night-dinner-v2','cv58-glad-v1');
Object.assign(descriptions,{"cv58-sorry-check-v1": "A receptionist apologising and checking the booking on a computer.", "cv58-right-sea-v1": "A check mark, the booking and a sea-view window: the booking says sea view.", "cv58-suite-v1": "An arrow to a suite with a balcony, and no extra money.", "cv58-night-dinner-v2": "One night off the bill, and dinner.", "cv58-glad-v1": "A smile and the reception desk bell: ask any time."});
diagramNames.push('cv59-not-clear-cut-v1','cv59-faster-check-v1','cv59-new-tasks-v1','cv59-work-with-v1');
Object.assign(descriptions,{"cv59-not-clear-cut-v1": "A heart for understanding, the AI robot, and balanced scales: it is not so clear-cut.", "cv59-faster-check-v1": "A fast robot, a target hit off-centre, and a person checking the facts.", "cv59-new-tasks-v1": "A task changing, and a new task with a star that nobody imagines yet.", "cv59-work-with-v1": "A person and the AI robot working together, and VS crossed out."});
diagramNames.push('cv60-sympathy-v1','cv60-warm-welcome-v1','cv60-cry-ok-v1','cv60-help-v1');
Object.assign(descriptions,{"cv60-sympathy-v1": "A heart, a phone call and a candle: your deepest sympathy.", "cv60-warm-welcome-v1": "A home, a heart, and a remembered person with a star: he always welcomed you warmly.", "cv60-cry-ok-v1": "A tear, a heart, and a clock crossed out: cry as much as you need, no hurry.", "cv60-help-v1": "Flowers, or coming early to stay with her mum."});
diagramNames.push('cv61-caring-v1','cv61-delegate-v1','cv61-grow-v1','cv61-lead-team-v1');
Object.assign(descriptions,{"cv61-caring-v1": "Caring for a sick parent at a bedside, which taught patience and organisation.", "cv61-delegate-v1": "A person under a pile of tasks, passing work to others, and a book: learning to delegate.", "cv61-grow-v1": "A trophy on a mountain top, then a growing plant and an upward arrow: room to grow and more responsibility.", "cv61-lead-team-v1": "A leader with a star in front of a team, and a globe: new markets."});
diagramNames.push('cv62-no-funds-v1','cv62-initiative-v1','cv62-advise-v1','cv62-replant-v1');
Object.assign(descriptions,{"cv62-no-funds-v1": "The council, money crossed out, the park tree, and three years.", "cv62-initiative-v1": "Blame crossed out, then hands joined for the park: nobody blames you, we must act ourselves.", "cv62-advise-v1": "Heavy lifting crossed out, an old photo of the park, and the neighbour giving advice.", "cv62-replant-v1": "A story book and two neighbours replanting a young tree together."});
diagramNames.push('cv63-no-excuse-v1','cv63-right-angry-v1','cv63-too-much-work-v1','cv63-saturday-dinner-v1');
Object.assign(descriptions,{"cv63-no-excuse-v1": "An apology, the birthday dinner crossed out, and an ashamed face.", "cv63-right-angry-v1": "You understand, she has a right to be angry, and you care about her.", "cv63-too-much-work-v1": "A tall pile of work, and a date forgotten: an explanation, not an excuse.", "cv63-saturday-dinner-v1": "A calendar marked Saturday, then dinner and a heart."});
diagramNames.push('cv64-context-v1','cv64-retraining-v1','cv64-orders-fell-v1','cv64-first-to-know-v1');
Object.assign(descriptions,{"cv64-context-v1": "A microphone with a fair question, and an explanation to give.", "cv64-retraining-v1": "Yes, and every employee gets retraining (a book) and severance pay (money).", "cv64-orders-fell-v1": "Falling orders, down by a third, and twice as many people you do not want to lay off.", "cv64-first-to-know-v1": "You cannot promise what you do not know, but the employees will be the first to learn."});
diagramNames.push('cv65-contract-deadline-v1','cv65-your-risk-v1','cv65-half-invoices-v1','cv65-penalty-v1');
Object.assign(descriptions,{"cv65-contract-deadline-v1": "The contract with its final sum, and a deadline two months ago.", "cv65-your-risk-v1": "His contract, his risk, and two extra months of rent for you.", "cv65-half-invoices-v1": "A compromise: half of the costs with invoices, finished in three weeks.", "cv65-penalty-v1": "For each late day, money comes off the price: fair to both sides."});
diagramNames.push('cv66-music-off-v1','cv66-text-me-v1','cv66-ten-cake-v1');
Object.assign(descriptions,{"cv66-music-off-v1": "Midnight, an apology, and the music switched off.", "cv66-text-me-v1": "You understand his anger, and offer your number so he can text next time.", "cv66-ten-cake-v1": "Quiet after ten in the evening, and cake tomorrow to apologise."});
diagramNames.push('cv67-post-gone-v1','cv67-department-moves-v1','cv67-options-v1','cv67-door-open-v1');
Object.assign(descriptions,{"cv67-post-gone-v1": "A desk crossed out beside Jonas: his post will be abolished.", "cv67-department-moves-v1": "His work is fine; the department is moving to another building.", "cv67-options-v1": "Three options: move, severance pay, or a personal recommendation.", "cv67-door-open-v1": "Take your time, the door is open, and you are sorry."});
diagramNames.push('cv68-no-fake-v1','cv68-reputation-v1','cv68-honest-three-hundred-v1','cv68-eye-plan-v1');
Object.assign(descriptions,{"cv68-no-fake-v1": "The funding matters, but changed figures are crossed out.", "cv68-reputation-v1": "If they check, both the money and the organisation are lost.", "cv68-honest-three-hundred-v1": "Honest results for three hundred, and a plan to reach more next year.", "cv68-eye-plan-v1": "Looking them in the eye, and helping to prepare a strong plan."});
diagramNames.push('cv69-clients-v1','cv69-four-am-v1','cv69-bees-v1');
Object.assign(descriptions,{"cv69-clients-v1": "Not court: happy bakery customers who ask for more.", "cv69-four-am-v1": "More money before; now four in the morning, but you know why you get up.", "cv69-bees-v1": "Grandad’s bees became honey that is still in Uncle’s cupboard."});
diagramNames.push('cv70-both-dear-v1','cv70-talk-open-v1','cv70-neutral-cafe-v1');
Object.assign(descriptions,{"cv70-both-dear-v1": "Two people balanced on the scales, both dear to you: you take no side.", "cv70-talk-open-v1": "You talk to her, but the two of them should talk openly themselves.", "cv70-neutral-cafe-v1": "The two meeting at a café, with your help organising it."});
diagramNames.push('cv8-reservation-v1','cv8-two-nights-v1','cv8-one-night-v1','cv8-passport-v1','cv8-breakfast-v1','cv8-wifi-v1','cv8-shower-broken-v1','cv8-noisy-v1');
Object.assign(descriptions,{"cv8-reservation-v1": "A hotel bed and a calendar with a check mark: a booking.", "cv8-two-nights-v1": "A yes mark and two moons: two nights.", "cv8-one-night-v1": "A no mark and one moon: one night.", "cv8-passport-v1": "A passport being handed over.", "cv8-breakfast-v1": "Bread and coffee with a question mark: breakfast?", "cv8-wifi-v1": "A Wi-Fi sign, a key and a question mark: the password?", "cv8-shower-broken-v1": "A shower crossed out: it does not work.", "cv8-noisy-v1": "Night, a hotel bed and a loud sound: it is noisy."});
diagramNames.push('cv9-sick-v1','cv9-headache-v1','cv9-fever-unknown-v1','cv9-fever-yes-v1','cv9-repeat-v1','cv9-got-it-price-v1');
Object.assign(descriptions,{"cv9-sick-v1": "A sick face beside a thermometer.", "cv9-headache-v1": "A pained face with red pain marks at the head.", "cv9-fever-unknown-v1": "A person shrugging beside a thermometer with a question mark.", "cv9-fever-yes-v1": "A yes mark and a thermometer up high: a fever.", "cv9-repeat-v1": "An ear and a repeat arrow with a question mark: say it again?", "cv9-got-it-price-v1": "A check for understood, the medicine, and a euro sign with a question mark."});
diagramNames.push('cv10-gift-v1','cv10-great-ask-back-v1','cv10-me-too-v1','cv10-hungry-v1','cv10-no-meat-v1','cv10-tasty-v1','cv10-vilnius-beautiful-v1','cv10-kaunas-tomorrow-v1','cv10-cheers-v1');
Object.assign(descriptions,{"cv10-gift-v1": "An evening visit and a gift being given.", "cv10-great-ask-back-v1": "A big smile with a star, then a question back to the other person.", "cv10-me-too-v1": "Two tired faces, the same: me too.", "cv10-hungry-v1": "A yes mark, a face, and a fork and knife: hungry.", "cv10-no-meat-v1": "An apology, and meat crossed out.", "cv10-tasty-v1": "A heart, a plate of food and a happy face: thanks, it is tasty.", "cv10-vilnius-beautiful-v1": "A yes mark, the old town marked Vilnius, and a star: beautiful.", "cv10-kaunas-tomorrow-v1": "A calendar pointing to tomorrow and an arrow to a town marked Kaunas.", "cv10-cheers-v1": "Two glasses clinking: cheers."});
diagramNames.push('cv15-disagree-vilnius-v1','cv15-like-old-town-v1','cv15-agree-v1','cv15-prefer-coffee-v1','cv15-same-to-me-v1','cv15-work-then-home-v1','cv15-how-nice-v1','cv15-me-too-bye-v1');
Object.assign(descriptions,{"cv15-disagree-vilnius-v1": "A no mark for disagreeing, and the old town marked Vilnius with a star.", "cv15-like-old-town-v1": "A heart above the old town: you like it.", "cv15-agree-v1": "Two people with a check mark between them: you agree with him.", "cv15-prefer-coffee-v1": "Coffee with a heart, more than tea.", "cv15-same-to-me-v1": "Coffee equals tea, and a person shrugging: either is fine.", "cv15-work-then-home-v1": "Tomorrow: the office first, then home in the evening.", "cv15-how-nice-v1": "A happy face, a heart and a dinner: how nice, thank you.", "cv15-me-too-bye-v1": "Two hearts for me too, and a person waving goodbye."});
/* pictures another language's conversations add (spanish-dialogue-context.js); not part of the Lithuanian offline set */
const added={},register=map=>{Object.assign(added,map);};
function image(key,g){if(!key?.startsWith('dialogue:'))return null;const name=key.slice(9);if(added[name])return {file:diagram(name),alt:added[name]};const ref=refs[name],file=ref?'pics/art-v2/'+(ref[g==='f'?1:0]||ref[0])+'.webp':diagramNames.includes(name)?diagram(name):null;return file?{file,alt:descriptions[name]||'Conversation context'}:null;}
const files=()=>[...new Set([...diagramNames.map(diagram),...Object.values(refs).flat().map(name=>'pics/art-v2/'+name+'.webp')])];
const cue=name=>'dialogue:'+name,beat=(name,text)=>[[cue(name)],text];
function roleIcon(kind){const body=kind==='eye'?'<path d="M8 40Q50-9 92 40 50 89 8 40Z" fill="#fff8ee" stroke="#14264e" stroke-width="5"/><circle cx="50" cy="40" r="15" fill="#00b9b0" stroke="#14264e" stroke-width="4"/>':kind==='pause'?'<circle cx="50" cy="40" r="33" fill="#fff8ee" stroke="#14264e" stroke-width="4"/><path d="M40 23v34M60 23v34" stroke="#ff6657" stroke-width="10"/>':kind==='remote'?'<path d="M9 36L50 6l41 30v38H9Z" fill="#ffb900" stroke="#14264e" stroke-width="4"/><rect x="26" y="35" width="48" height="29" rx="4" fill="#fff8ee" stroke="#14264e" stroke-width="4"/><path d="M50 64v10M36 74h28" stroke="#14264e" stroke-width="4"/>':kind==='exchange'?'<path d="M11 16h57v34H44L28 65V50H11ZM88 65H58m10-10-10 10 10 10" fill="#fff8ee" stroke="#14264e" stroke-width="4"/>':'<path d="M50 21Q30 9 8 16v52q24-7 42 5 18-12 42-5V16Q70 9 50 21Z" fill="#fff8ee" stroke="#14264e" stroke-width="4"/><path d="M50 21v52M19 30l22 4M59 34l22-4" stroke="#00b9b0" stroke-width="4"/>';return '<svg viewBox="0 0 100 80" aria-hidden="true" focusable="false">'+body+'</svg>';}
function install(c,opening,picture,goals,beats,acceptedReplies,replyMeanings,choiceVisuals){if(!c||c.__dialogueContext)return;c.live={compact:true,pics:[cue(picture)],open:opening,goals,beats,acceptedReplies,replyMeanings,choiceVisuals,say:Object.fromEntries(c.all.filter(l=>l.kind==='m').map(l=>[l.id,'What do you say?']))};c.__dialogueContext=true;}
function apply(by){
 install(by?.cv18,'You are meeting Rūta and Jonas at the station. Rūta messages you while you are out.','buy',[['Answer Rūta','cv18:3'],['Find the meeting','cv18:5'],['Join the friends','cv18:12'],['Catch the train','cv18:18']],{
 'cv18:0':beat('buy','You are at the bread counter.'),'cv18:2':beat('hurry','Your friends are waiting.'),'cv18:4':beat('search','You still need to find the meeting place.'),'cv18:6':beat('station','They are already there.'),'cv18:7o0-0':beat('station','You have spotted the meeting place.'),'cv18:7o1-0':beat('search','They give you a moment.'),'cv18:9':beat('group-action-v1','You reach both friends.'),'cv18:11':beat('pay-offer-v1','It is your turn to respond at the counter.'),'cv18:13':beat('ruta','Rūta insists.'),'cv18:15':beat('train-arrival-v2','The train is arriving.'),'cv18:17':beat('train-arrival-v2','The group is ready to move.')
 },{'cv18:14':['Ačiū!'],'cv18:18':['Einame!']},{'cv18:14':'Thank you!','cv18:18':"Let's go!"},{'cv18:7':{prompt:'Choose how to respond.',options:[{label:'You can see it',html:roleIcon('eye')},{label:'You need a moment',html:roleIcon('pause')}]}});
 const station=by?.cv18;if(station){const scene=station.lines.find(l=>l.kind==='t');if(scene)scene.pics=[cue('station')];}
 install(by?.cv19,'In the old town, you need directions. Antanas is nearby with his dog.','unclear-route-v2',[['Ask for help','cv19:3'],['Repair a misunderstanding','cv19:10'],['Clarify the route','cv19:16'],['Close politely','cv19:22']],{
 'cv19:2':beat('unclear-route-v2','You have his attention.'),'cv19:4':beat('dog','The dog comes into view.'),'cv19:7':beat('unclear-route-v2','You still need directions.'),'cv19:9':beat('word-question-v1','An expression in his reply is the focus now.'),'cv19:11':beat('old-town-v1','He points around the old streets.'),'cv19:12o0-0':beat('old-town-v1','You continue the exchange.'),'cv19:12o1-0':beat('old-town-v1','You continue the exchange.'),'cv19:13':beat('restaurant-question-v1','You need to find the place.'),'cv19:15':beat('unclear-route-v2','The directions come quickly.'),'cv19:17':beat('straight-right-v2','He repeats the route in shorter steps.'),'cv19:19':beat('reciprocal-home-v1','He asks about your situation.'),'cv19:21':beat('antanas','The exchange is ending.')
 },{'cv19:3':['Ar galite padėti?'],'cv19:16':['Dar kartą, prašau.']},{'cv19:3':'Can you help?','cv19:16':'One more time, please.'},{'cv19:12':{prompt:'Choose an approach for this practice.',options:[{label:'Continue in Lithuanian',html:roleIcon('study')},{label:'Ask about English',html:roleIcon('exchange')}]}});
 const directions=by?.cv19;if(directions){directions.live.contextNames=['Reksas'];const event=directions.lines.filter(l=>l.kind==='t');if(event[0])event[0].pics=[cue('unclear-route-v2')];if(event[1])event[1].pics=[cue('dog')];for(const id of ['cv19:7','cv19:11','cv19:15']){const l=directions.all.find(l=>l.id===id);if(l){l.en=l.en.replace('Her dog','His dog').replace('She points','He points').replace('She says','He says');if(l.en0!==undefined)l.en0=l.en;}}}
 install(by?.cv2,'Rūta introduces you to Jonas at a party. Get to know each other.','jonas',[['Introduce yourself','cv2:3'],['Exchange details','cv2:5'],['Ask about work','cv2:9'],['Close the conversation','cv2:15']],{
 'cv2:0':beat('jonas','Jonas introduces himself.'),'cv2:2':beat('reciprocal-origin-v1','You exchange details.'),'cv2:4':beat('reciprocal-home-v1','The conversation continues.'),'cv2:6':beat('work-question-v1','It is your turn to ask about him.'),'cv2:8':beat('work-attitude-v1','Follow up on what he has told you.'),'cv2:10':beat('work-question-v1','Choose a role for the next part of this practice.'),'cv2:11o0-0':beat('student','For this branch, you are practising a student role.'),'cv2:11o1-0':beat('work-home-v1','For this branch, you are practising a work-from-home role.'),'cv2:12':beat('jonas','Jonas responds warmly.'),'cv2:14':beat('jonas','He says goodbye.')
 },{}, {},{'cv2:11':{prompt:'Choose a role for this practice.',options:[{label:'Student role',html:roleIcon('study')},{label:'Work-from-home role',html:roleIcon('remote')}]}});
 const party=by?.cv2;if(party){party.live.contextNames=['Kauno'];const student=party.all.find(l=>l.id==='cv2:11o0');if(student)student.preserveStudentRole=true;}
 foodApply(by);
 transportApply(by);
 numberTimeRoutineApply(by);
 movingShoppingApply(by);
 luggageFamilyApply(by);
 trainContextApply(by);
 homeWeekendApply(by);
 homeHolidayApply(by);
 lakeLateApply(by);
 klaipedaApply(by);
 doctorApply(by);
 policeApply(by);
 eveningApply(by);
 clinicApply(by);
 interviewApply(by);
 flatApply(by);
 returnApply(by);
 dreamsApply(by);
 neighbourApply(by);
 childhoodApply(by);
 messageApply(by);
 partyApply(by);
 soupApply(by);
 stationApply(by);
 rentApply(by);
 billApply(by);
 newsApply(by);
 leaderApply(by);
 backApply(by);
 holidayApply(by);
 helpApply(by);
 apologyApply(by);
 refundApply(by);
 treeApply(by);
 adviceApply(by);
 salaryApply(by);
 hotelApply(by);
 aiApply(by);
 condolenceApply(by);
 hardInterviewApply(by);
 parkApply(by);
 amendsApply(by);
 spokespersonApply(by);
 contractorApply(by);
 midnightApply(by);
 badNewsApply(by);
 ethicsApply(by);
 bakerApply(by);
 neutralApply(by);
 checkinApply(by);
 pharmacyApply(by);
 friendsDinnerApply(by);
 debateApply(by);
 const train=by?.cv26;if(train)train.replyContextNotes={'cv26:12':'Agnė tells you how long she works. She has not said when she finishes.'};
}
diagramNames.push('salt-request-v1','table-two-v1','recommendation-v1','bill-request-v1','food-enjoyed-v1','straight-left-station-v1','here-there-station-v1','map-request-v1','station-distance-v1');
Object.assign(refs,{hungry:['i-am-hungry','lt-i-am-hungry-female-v1'],full:['i-m-full','lt-i-m-full-female-v1'],allergy:['i-m-allergic-to-nuts','lt-i-m-allergic-to-nuts-female-v1'],soup:['soup'],coffee:['coffee'],tea:['tea'],beer:['beer'],meat:['meat'],fish:['fish'],still:['still-water'],sparkling:['sparkling-water'],egle:['portrait-egle'],vytautas:['portrait-vytautas'],petras:['portrait-petras'],menu:['menu'],card:['cafe-payment-terminal'],salt:['salt']});
Object.assign(descriptions,{hungry:'A hungry guest role matching the saved learner gender.',full:'A full guest role matching the saved learner gender.',allergy:'A nut-allergy practice scenario matching the learner gender; not a real medical profile.',soup:'Soup at the shared lunch.',coffee:'Coffee is offered in the scene.',tea:'Tea is served in the selected branch.',beer:'A beer is offered; accepting or declining is a practice choice.',meat:'Meat in this food-practice choice.',fish:'Fish in this food-practice choice; this is not labelled vegetarian.',still:'Still water, with no bubbles in the glass.',sparkling:'Sparkling water, with bubbles in the glass.',egle:'Eglė, the named waitress.',vytautas:'Vytautas, Rūta’s father.',petras:'Petras, the named person giving directions.',menu:'The restaurant menu.',card:'A card and payment terminal; ask about paying by card.',salt:'The salt has now been passed.', 'salt-request-v1':'The salt is beyond the diner’s plate; request it toward the diner.','table-two-v1':'Two chairs and place settings for the learner and Jonas.','recommendation-v1':'An open menu and a question for the waitress.','bill-request-v1':'After the meal, request the bill toward the diner.','food-enjoyed-v1':'A positive reaction to the meal.','straight-left-station-v1':'An illustrative route goes forward, then left toward the railway station; not geographic navigation.','here-there-station-v1':'Current-position and station markers on the same left-turn schematic; native speech supplies here and there.','map-request-v1':'Ask to use the map for the route.','station-distance-v1':'An open question about the distance to the railway station; neither near nor far is supplied.'});
function foodSymbol(kind){return '<svg viewBox="0 0 128 128" aria-hidden="true" focusable="false"><circle cx="64" cy="64" r="49" fill="#fff8ee" stroke="#14264e" stroke-width="7"/>'+(kind==='slow'?'<path d="M64 30v34l23 14M24 26 14 53l28-2" fill="none" stroke="#00b9b0" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>':'<path d="m32 65 23 23 42-49" fill="none" stroke="#00b9b0" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>')+'</svg>';}
function foodTile(name,mark,g){const file=image(cue(name),g)?.file;if(!file)return '';return '<svg viewBox="0 0 128 128" aria-hidden="true" focusable="false"><image href="'+file+'" width="128" height="128"/>'+(mark?'<circle cx="102" cy="28" r="24" fill="#fff8ee" stroke="#14264e" stroke-width="4"/><path d="'+(mark==='no'?'M88 14l28 28M116 14 88 42':mark==='more'?'M88 28h28M102 14v28':'m87 28 10 11 18-23')+'" fill="none" stroke="'+(mark==='no'?'#ff6657':'#00b9b0')+'" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>':'')+'</svg>';}
const option=(label,name,mark)=>({label,html:foodTile(name,mark)});
function foodApply(by){
 install(by?.cv22,'Sunday lunch with Rūta and her father, Vytautas. Practise a hungry guest role. Food choices belong to this scene.','ruta',[['Meet the hosts','cv22:3'],['Join the meal','cv22:12'],['Request something','cv22:16'],['Thank the hosts','cv22:27']],{
 'cv22:0':beat('ruta','Rūta welcomes you.'),'cv22:2':beat('vytautas','She introduces her father.'),'cv22:4':beat('hungry','Your guest role starts before lunch.'),'cv22:6':beat('coffee','Choose a drink for the scene.'),'cv22:7o0-0':beat('tea','Your selected drink arrives.'),'cv22:7o1-0':beat('coffee','Your selected drink arrives.'),'cv22:8':beat('beer','You can accept or decline.'),'cv22:9o0-0':beat('vytautas','The host raises a toast.'),'cv22:9o1-0':beat('vytautas','The host accepts your choice and raises a toast.'),'cv22:11':beat('soup','Everyone is at the table.'),'cv22:13':beat('meat','Choose a food scenario for this practice.'),'cv22:14o0-0':beat('meat','The host responds to your selected role.'),'cv22:14o1-0':beat('fish','The host responds to your selected role.'),'cv22:15':beat('salt-request-v1','Something is beyond your place at the table.'),'cv22:17':beat('salt','It has been passed to you.'),'cv22:19':beat('food-enjoyed-v1','The host asks about the meal.'),'cv22:21':beat('soup','Choose how the meal continues.'),'cv22:22o0-0':beat('soup','A little more is served.'),'cv22:22o1-0':beat('full','Your guest role has finished eating.'),'cv22:24':beat('ruta','The visit is ending.'),'cv22:26':beat('vytautas','The hosts say goodbye.')
 },{'cv22:16':['Paduok druską, prašau.'],'cv22:20':['Labai skanu!']},{'cv22:16':'Pass the salt, please.','cv22:20':'Very tasty!'}, {
 'cv22:7':{prompt:'Choose a drink for this scene.',options:[option('Tea','tea'),option('Coffee','coffee')]},'cv22:9':{prompt:'Choose how this practice continues.',options:[option('Accept the offered beer','beer','yes'),option('Decline the offered beer','beer','no')]},'cv22:14':{prompt:'Choose a food role for this practice.',options:[option('Practise eating meat','meat'),option('Practise eating fish instead of meat','fish')]},'cv22:22':{prompt:'Choose how the meal continues.',options:[option('A little more soup','soup','more'),option('The guest is full','full')]}
 });
 install(by?.cv3,'You and Jonas arrive for lunch: two diners. Eglė is the waitress. Food and allergy choices are practice scenarios.','table-two-v1',[['Find a table','cv3:1'],['Explore the menu','cv3:6'],['Finish the meal','cv3:15'],['Arrange payment','cv3:20']],{
 'cv3:0':beat('table-two-v1','You and Jonas arrive together.'),'cv3:2':beat('menu','The waitress offers water.'),'cv3:3o0-0':beat('still','Your selected water arrives.'),'cv3:3o1-0':beat('sparkling','Your selected water arrives.'),'cv3:4':beat('jonas','Jonas adds his own drink.'),'cv3:5':beat('recommendation-v1','You are considering the menu.'),'cv3:7':beat('menu','Choose a food scenario for this practice.'),'cv3:8o0-0':beat('soup','The waitress notes your selection.'),'cv3:8o1-0':beat('egle','The waitress notes your selected food role.'),'cv3:9':beat('egle','Choose an allergy scenario for this practice.'),'cv3:10o0-0':beat('allergy','The waitress notes the practice scenario.'),'cv3:10o1-0':beat('egle','The waitress notes the practice scenario.'),'cv3:12':beat('food-enjoyed-v1','The waitress checks on your meal.'),'cv3:14':beat('bill-request-v1','Lunch is over and you are preparing to leave.'),'cv3:16':beat('card','You have your card ready.'),'cv3:18':beat('card','The waitress answers your payment question.'),'cv3:19':beat('pay-offer-v1','Jonas asks about leaving something extra.'),'cv3:21':beat('egle','The waitress says goodbye.')
 },{'cv3:1':['Staliuką dviem, prašau.'],'cv3:13':['Skanu, ačiū!'],'cv3:20':['Gerai!']},{'cv3:1':'A table for two, please.','cv3:13':'Tasty, thank you!','cv3:20':'OK!'}, {
 'cv3:3':{prompt:'Choose water for this scene.',options:[option('Still water','still'),option('Sparkling water','sparkling')]},'cv3:8':{prompt:'Choose a food scenario for this practice.',options:[option('Order soup','soup'),option('Practise not eating meat','meat','no')]},'cv3:10':{prompt:'Choose an allergy scenario for this practice.',options:[option('Practise a nut allergy','allergy'),{label:'Practise having no allergies',html:foodSymbol('yes')}]}
 });
 install(by?.cv4,'You need the railway station. Petras is nearby; start the exchange. The route picture is an illustration.','station-distance-v1',[['Start the exchange','cv4:0'],['Find the station','cv4:2'],['Use the map','cv4:7'],['Close politely','cv4:11']],{
 'cv4:1':beat('station-distance-v1','He is ready to help.'),'cv4:3':beat('straight-left-station-v1','He gives the route.'),'cv4:4o0-0':beat('straight-left-station-v1','He repeats the route.'),'cv4:4o1-0':beat('station-distance-v1','You are planning the walk.'),'cv4:6':beat('map-request-v1','You have a map available.'),'cv4:8':beat('here-there-station-v1','He points out the two places.'),'cv4:10':beat('petras','The exchange is ending.')
 },{'cv4:0':['Atsiprašau!']},{'cv4:0':'Excuse me!'}, {'cv4:4':{prompt:'Choose how this practice continues.',options:[{label:'Ask for slower directions',html:foodSymbol('slow')},{label:'You understood the directions',html:foodSymbol('yes')}]}});
 foodProfile(by,'m');
}
function foodProfile(by,g){if(by?.cv22?.__dialogueContext)by.cv22.live.choiceVisuals['cv22:22'].options[1].html=foodTile('full',null,g);if(by?.cv3?.__dialogueContext)by.cv3.live.choiceVisuals['cv3:10'].options[0].html=foodTile('allergy',null,g);}
function profile(by){foodProfile(by,typeof S!=='undefined'?S.me?.g:'m');const c=by?.cv2;if(!c?.__dialogueContext)return;for(const [id,prefix] of [['cv2:3','Aš esu '],['cv2:5','Aš ']]){const line=c.all.find(l=>l.id===id);if(!line?.lt.startsWith(prefix))continue;const short=line.lt.slice(prefix.length);c.live.acceptedReplies[id]=[short];c.live.replyMeanings[id]=id==='cv2:3'?line.en.replace(/^(?:I am|I'm) from /,'From '):line.en;}}
diagramNames.push('bus-ticket-kaunas-v1','bus-departure-time-v2','bus-arrival-time-v2','bus-bay-question-v1','bus-bay-left-v1','taxi-hotel-request-v1','show-hotel-address-v1','taxi-fare-question-v1','taxi-start-v1','taxi-stop-here-v2');
Object.assign(refs,{irena:['portrait-irena'],mindaugas:['portrait-mindaugas']});
Object.assign(descriptions,{irena:'Irena, the named bus-ticket clerk.',mindaugas:'Mindaugas, the named taxi driver.','bus-ticket-kaunas-v1':'A bus ticket with Kaunas as the native destination label.','bus-departure-time-v2':'Ask about time at the Vilnius start of the bus journey; no actual time is printed.','bus-arrival-time-v2':'Ask about time at the Kaunas end of the bus journey; no actual time is printed.','bus-bay-question-v1':'An open question about the bus boarding bay.','bus-bay-left-v1':'The bus boarding bays are to the left; a schematic, not a geographic station plan.','taxi-hotel-request-v1':'A taxi ride toward a hotel/bed symbol.','show-hotel-address-v1':'The hotel address card is available to show the driver; no real personal address is supplied.','taxi-fare-question-v1':'An open question about the taxi fare; no price is printed.','taxi-start-v1':'The taxi is ready to begin moving.','taxi-stop-here-v2':'An open-palm stop gesture and current-place marker for the taxi.'});
function transportRoleIcon(first){const body=first?'<circle cx="44" cy="45" r="31" fill="#fff8ee" stroke="#14264e" stroke-width="5"/><ellipse cx="44" cy="45" rx="14" ry="31" fill="none" stroke="#00b9b0" stroke-width="4"/><path d="M13 45h62M22 26h44M22 64h44" fill="none" stroke="#00b9b0" stroke-width="4"/><circle cx="77" cy="19" r="17" fill="#ffb900" stroke="#14264e" stroke-width="4"/><text x="77" y="26" text-anchor="middle" font-family="sans-serif" font-size="23" font-weight="700" fill="#14264e">1</text>':'<path d="M17 39 48 12l31 27v33H17Z" fill="#ffb900" stroke="#14264e" stroke-width="5"/><path d="M39 72V45h19v27M78 16q21 21 9 43m-12-8 12 8 8-13" fill="none" stroke="#ff6657" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>';return '<svg viewBox="0 0 100 85" aria-hidden="true" focusable="false">'+body+'</svg>';}
function transportApply(by){
 const c=by?.cv23;
 install(c,'At the Vilnius bus ticket window, you need a ticket to Kaunas. Later you take a taxi to a hotel. Visitor choices are practice roles.','bus-ticket-kaunas-v1',[['Buy the bus ticket','cv23:3'],['Plan the journey','cv23:11'],['Arrange the taxi ride','cv23:20'],['Finish the taxi ride','cv23:29']],{
 'cv23:0':beat('bus-ticket-kaunas-v1','You are at the bus ticket window.'),'cv23:2':beat('card','You have your card ready.'),'cv23:4':beat('bus-departure-time-v2','You need to plan the beginning of the journey.'),'cv23:6':beat('bus-bay-question-v1','You still need to find the boarding place.'),'cv23:8':beat('bus-arrival-time-v2','Now consider the other end of the journey.'),'cv23:10':beat('irena','The ticket-window exchange is ending.'),'cv23:13':beat('taxi-hotel-request-v1','Later, a different part of the journey begins.'),'cv23:15':beat('show-hotel-address-v1','You have the hotel address available.'),'cv23:17':beat('taxi-fare-question-v1','Before setting off, one detail is still open.'),'cv23:19':beat('taxi-start-v1','You have heard the fare.'),'cv23:22':beat('mindaugas','Choose a visitor role for this practice.'),'cv23:23o0-0':beat('mindaugas','The driver welcomes you.'),'cv23:23o1-0':beat('mindaugas','The driver responds to your selected role.'),'cv23:24':beat('taxi-stop-here-v2','You are approaching the indicated place.'),'cv23:26':beat('card','The ride is finished and your card is ready.'),'cv23:28':beat('mindaugas','The driver says goodbye.')
 },{'cv23:1':['Bilietą į Kauną, prašau.'],'cv23:9':['Kada atvyksta?'],'cv23:14':['Nuvežkite mane į viešbutį.'],'cv23:16':['Čia.'],'cv23:20':['Važiuojam!'],'cv23:23o0':['Taip.']},{'cv23:1':'A ticket to Kaunas, please.','cv23:9':'When does it arrive?','cv23:14':'Take me to the hotel.','cv23:16':'Here.','cv23:20':"Let's go!",'cv23:23o0':'Yes.'},{'cv23:23':{prompt:'Choose a visitor role for this practice.',options:[{label:'First visit; your selected country of origin',html:transportRoleIcon(true)},{label:'Returning visitor who lives in Vilnius',html:transportRoleIcon(false)}]}});
 if(c){c.live.contextNames=['Kauną','Kaunas','Vilnius'];c.live.glossForms={'važiuojate':'cv23:0','pirmą':'cv23:22'};const events=c.lines.filter(l=>l.kind==='t');if(events[0])events[0].pics=[cue('taxi-hotel-request-v1')];if(events[1])events[1].pics=[cue('taxi-start-v1')];}
}

Object.assign(refs,{"coffee-price-v1":["lt-context-coffee-price-v1"],"cake-price-v1":["lt-context-cake-price-v1"],"three-cakes-coffee-v1":["lt-context-three-cakes-coffee-v1"],"clarify-money-v1":["lt-context-clarify-money-v1"],"pay-ten-v1":["lt-context-pay-ten-v1"],"lukas-age-question-v2":["lt-context-lukas-age-question-v2"],"work-now-v1":["lt-context-work-now-v1"],"work-next-day-v1":["lt-context-work-next-day-v1"],"study-today-lt-v1":["lt-context-study-today-lt-v1"],"meeting-place-question-v1":["lt-context-meeting-place-question-v1"],"hurry-cafe-time-question-v1":["lt-context-hurry-cafe-time-question-v1"],"wake-seven-v2":["lt-context-wake-seven-v2"],"wash-coffee-v2":["lt-context-wash-coffee-v2"],"home-cook-dinner-v1":["lt-context-home-cook-dinner-v1"],"never-late-v2":["lt-context-never-late-v2"],"birute":["portrait-birute"],"museum":["es-museum"],"bus":["bus"],"endwork":["i-work-until-five","lt-i-work-until-five-female-v1"],"sleep8":["i-sleep-eight-hours","lt-i-sleep-eight-hours-female-v1"],"sometimes":["lt-frequency-sometimes-v1"]});
Object.assign(descriptions,{"coffee-price-v1":"Ask about the coffee price; no amount or full native reply is printed.","cake-price-v1":"Ask about cake after coffee. The tag is an open euro price question, not an availability question.","three-cakes-coffee-v1":"The assigned order contains three cakes and one coffee; count the cakes, not thirty or three coffees.","clarify-money-v1":"Ask for the amount again. The amount spoken by the partner is not exposed visually.","pay-ten-v1":"The shopper offers a ten-euro note toward the counter. This is assigned payment, not the change received or the partner’s spoken total.","lukas-age-question-v2":"Fixed boy Lukas and a cake marked with an unknown-age question, not counted candles, an actual birthday event or the learner’s age. Birutė remains the narrator/recorded voice; no numeric child age is exposed.","work-now-v1":"In the assigned practice schedule, the currently marked day is highlighted for working now; another work day follows. No full-day exclusivity or specific hours are implied.","work-next-day-v1":"The same practice schedule highlights the next work day, relative to the marked current day. No real date or hours are invented.","study-today-lt-v1":"The current practice day includes Lithuanian study as well as work. The language flag is a course-language cue, not learner nationality; no full target words are printed.","meeting-place-question-v1":"Ask where the meeting will be. No incoming proposed time or place answer is exposed.","hurry-cafe-time-question-v1":"The source explicitly has the learner hurry to the café. An open clock question supplies the response goal without exposing the incoming 12:30 or proposed 12:00.","wake-seven-v2":"An assigned seven-o’clock wake-up routine, with correct short hour hand, numeric7:00, rising arrow and morning sun. This is a response goal, not a real learner habit or bedtime.","wash-coffee-v2":"A neutral face-washing symbol followed by coffee in the assigned morning routine; no learner identity or gender trait is drawn.","home-cook-dinner-v1":"Return home and then cook the evening meal in the assigned routine; no exact home address or meal preference is invented.","never-late-v2":"The assigned arrival record is consistently on time: checked clock symbols and an always marker. It is interpreted with the native question about lateness; no real learner record or specific appointment time is claimed.","birute":"Birutė, the fixed grandmother and recorded narrator; never the learner or child.","museum":"The generic museum destination in this practice; not the Cathedral café.","bus":"A bus in the assigned commute role.","endwork":"The learner in the assigned work-until-five routine, matching saved gender.","sleep8":"The learner in an assigned eight-hour sleep routine, matching saved gender; duration, not bedtime.","sometimes":"Some occasions in this practice; not a fixed percentage or real weekly schedule."});
function numberRoutineRole(value,kind){
 const body=kind==='age'?'<rect x="10" y="10" width="108" height="72" rx="16" fill="#fff8ee" stroke="#14264e" stroke-width="5"/><text x="64" y="62" text-anchor="middle" font-family="sans-serif" font-size="42" font-weight="700" fill="#14264e">'+value+'</text>':kind==='away'?'<path d="M6 38 31 13l25 25v40H6Z" fill="#ffb900" stroke="#14264e" stroke-width="5"/><path d="M61 49h29m-10-10 10 10-10 10" fill="none" stroke="#ff6657" stroke-width="5"/><rect x="94" y="35" width="28" height="34" rx="5" fill="#00b9b0" stroke="#14264e" stroke-width="5"/><path d="M100 35v-9h16v9" fill="none" stroke="#14264e" stroke-width="5"/>':
 '<rect x="7" y="12" width="114" height="70" rx="10" fill="#fff8ee" stroke="#14264e" stroke-width="5"/><path d="M9 34h110M29 5v18M99 5v18" fill="none" stroke="#14264e" stroke-width="4"/>'+Array.from({length:7},(_,i)=>'<rect x="'+(14+i*14)+'" y="44" width="12" height="22" rx="3" fill="'+(i+1===value?'#ffb900':'#fff8ee')+'" stroke="#14264e" stroke-width="2"/><text x="'+(20+i*14)+'" y="59" text-anchor="middle" font-family="sans-serif" font-size="11" font-weight="700" fill="#14264e">'+(i+1)+'</text>').join('');
 return '<svg viewBox="0 0 128 '+(kind==='day'?'126':'92')+'" aria-hidden="true" focusable="false">'+body+(kind==='day'?'<text x="64" y="120" text-anchor="middle" font-family="sans-serif" font-size="40" font-weight="700" fill="#14264e">'+value+'</text>':'')+'</svg>';
}
function numberTimeRoutineApply(by){
 const essential=(name,text)=>[[cue(name)],text,true];
 install(by?.cv20,'Birutė runs the kiosk and introduces her grandson Lukas. She narrates and relays his words in this recorded episode. The adult age choices are practice roles, not your real age.','coffee-price-v1',[['Ask the prices','cv20:3'],['Order and pay','cv20:9'],['Meet Lukas','cv20:16'],['Close politely','cv20:18']],{
  'cv20:0':beat('coffee-price-v1','You are at Birutė’s kiosk.'),
  'cv20:2':beat('cake-price-v1','Consider the other item at the counter.'),
  'cv20:4':beat('three-cakes-coffee-v1','This is the assigned order for the practice.'),
  'cv20:6':beat('clarify-money-v1','You need the amount repeated; it is not printed in the cue.'),
  'cv20:8':beat('pay-ten-v1','This is the note you offer for payment.'),
  'cv20:10':beat('birute','Birutė hands back change; the amount stays in her message.'),
  'cv20:12':essential('lukas-age-question-v2','Ask Birutė’s grandson about his age.'),
  'cv20:14':essential('lukas-age-question-v2','Birutė relays Lukas’s answer.'),
  'cv20:15':essential('lukas-age-question-v2','Birutė relays his question to you.'),
  'cv20:16o0-0':beat('birute','Birutė relays her grandson’s response to the selected role.'),
  'cv20:16o1-0':beat('birute','Birutė relays her grandson’s response to the selected role.'),
  'cv20:17':beat('birute','The kiosk visit is ending.')
 },{'cv20:1':['Kiek kainuoja kava?'],'cv20:7':['Kiek?']},{'cv20:1':'How much is the coffee?','cv20:7':'How much?'},{'cv20:16':{prompt:'Choose an adult age role for this practice.',options:[{label:'Adult practice age: twenty',context:'Adult practice age.',html:numberRoutineRole(20,'age')},{label:'Adult practice age: thirty',context:'Adult practice age.',html:numberRoutineRole(30,'age')}]}});
 const kiosk=by?.cv20;if(kiosk?.__dialogueContext){kiosk.live.pics=[cue('birute'),cue('coffee-price-v1')];kiosk.live.retainRoleCue=true;const event=kiosk.lines.find(l=>l.kind==='t');if(event){event.text='Birutė introduces and relays the words of her grandson Lukas; she remains the recorded narrator.';event.pics=[cue('birute'),cue('lukas-age-question-v2')];}}
 install(by?.cv21,'Plan a museum visit with Jonas. In this practice you are working now and tomorrow, and also studying Lithuanian today; those are not exclusive whole-day schedules. Choose a practice meeting day. Your saved work and availability are unchanged.','work-now-v1',[['Answer about the practice plan','cv21:5'],['Arrange the meeting','cv21:11'],['Repair the late arrival','cv21:16'],['Go to the museum','cv21:18']],{
  'cv21:0':beat('work-now-v1','Use the currently marked day in the practice plan.'),
  'cv21:2':beat('work-next-day-v1','The same plan highlights the following day.'),
  'cv21:4':beat('study-today-lt-v1','Work and study can both occur in this practice day.'),
  'cv21:6':beat('museum','Choose a day for this practice museum visit.'),
  'cv21:7o0-0':beat('museum','Jonas responds to the selected practice day.'),
  'cv21:7o1-0':beat('museum','Jonas responds to the selected practice day.'),
  'cv21:8':beat('meeting-place-question-v1','He proposes a time; the meeting place is still open.'),
  'cv21:10':beat('jonas','He names the meeting place. Close this part of the exchange.'),
  'cv21:13':beat('hurry-cafe-time-question-v1','The source has you hurry to the café. No current time is printed.'),
  'cv21:15':beat('pay-offer-v1','You offer to pay in this practice situation.'),
  'cv21:17':beat('museum','The friends are ready to continue to the museum.')
 },{'cv21:9':['Kur?'],'cv21:11':['Iki pasimatymo!'],'cv21:14':['Kiek valandų?'],'cv21:18':['Einame!']},{'cv21:9':'Where?','cv21:11':'See you then!','cv21:14':'What time is it?','cv21:18':"Let’s go!"},{'cv21:7':{prompt:'Choose a practice day. This calendar week starts Monday.',options:[{label:'Saturday practice meeting',context:'Practice week starts Monday.',wide:true,html:numberRoutineRole(6,'day')},{label:'Sunday practice meeting',context:'Practice week starts Monday.',wide:true,html:numberRoutineRole(7,'day')}]}});
 const meeting=by?.cv21;if(meeting?.__dialogueContext){meeting.live.retainRoleCue=true;const line=meeting.all.find(l=>l.id==='cv21:2');if(line){line.en=line.en.replace('She wants','He wants');if(line.en0!==undefined)line.en0=line.en0.replace('She wants','He wants');}const event=meeting.lines.find(l=>l.kind==='t');if(event)event.pics=[cue('hurry-cafe-time-question-v1')];}
 install(by?.cv11,'Rūta asks about a practice routine. Use the pictured facts and choose a work-setting role; these are not claims about your real habits, work, home or punctuality.','wake-seven-v2',[['Describe the morning','cv11:3'],['Choose the work setting','cv11:5'],['Continue the routine','cv11:9'],['Finish the day','cv11:15']],{
  'cv11:0':beat('wake-seven-v2','The assigned routine starts here.'),
  'cv11:2':beat('wash-coffee-v2','Two morning actions, in order.'),
  'cv11:4':beat('work-question-v1','Choose a work setting for this practice routine.'),
  'cv11:5o0-0':beat('bus','This practice role commutes by bus.'),
  'cv11:5o0-2':beat('endwork','The assigned workday finishes at the pictured time.'),
  'cv11:5o1-0':beat('sometimes','Use the pictured frequency for this practice role.'),
  'cv11:6':beat('home-cook-dinner-v1','The routine continues at home in the evening.'),
  'cv11:8':beat('sometimes','Use the practice frequency, rather than Rūta’s daily habit.'),
  'cv11:10':beat('sleep8','The picture gives sleep duration, not a bedtime.'),
  'cv11:12':essential('never-late-v2','Practice arrival record: always on time.'),
  'cv11:14':beat('ruta','Rūta is closing the exchange.')
 },{'cv11:1':['Septintą valandą.'],'cv11:11':['Aštuonias valandas.']},{'cv11:1':'At seven.','cv11:11':'Eight hours.'},{'cv11:5':{prompt:'Choose a work-setting role for this practice.',options:[{label:'Go to a workplace in this practice',context:'Practice work setting.',html:numberRoutineRole(0,'away')},{label:'Sometimes work from home in this practice',context:'Practice work setting.',html:roleIcon('remote')}]}});
 if(by?.cv11?.__dialogueContext)by.cv11.live.retainRoleCue=true;
}

Object.assign(refs,{"move-sofa-v1":["lt-context-move-sofa-v1"],"decline-money-v1":["lt-context-decline-money-v1"],"select-apple-v2":["lt-context-select-apple-v2"],"two-kg-apples-v2":["lt-context-two-kg-apples-v2"],"cheese-price-v1":["lt-context-cheese-price-v1"],"browse-jacket-v2":["lt-context-browse-jacket-v2"],"like-jacket-v1":["lt-context-like-jacket-v1"],"medium-jacket-v1":["lt-context-medium-jacket-v1"],"larger-jacket-v3":["lt-context-larger-jacket-v3"],"jacket-price-v2":["lt-context-jacket-price-v2"],"card-question-v1":["lt-context-card-question-v1"],"cash-payment-v1":["lt-context-cash-payment-v1"],"stock-apples":["lt-market-stock-apples-v2"],"car-object":["es-car"],"sofa-object":["es-sofa"],"jacket-object":["jacket"],"discount-object":["discount"],"thinking":["i-m-thinking","lt-i-m-thinking-female-v1"]});
Object.assign(descriptions,{"move-sofa-v1":"Help with the heavy sofa during Jonas’s flat move. House/box and lifting arrows distinguish moving house from waking up; no learner or fixed actor is drawn.","decline-money-v1":"A neutral open hand declines the offered taxi money. Needs the native offer and the visible practice goal; not a shop cash prohibition or real learner finances.","select-apple-v2":"Point at the green apple variety in the practice; this is choosing which kind, not the eventual kilogram quantity.","two-kg-apples-v2":"The assigned apple purchase is two kilograms. The basket contains a symbolic collection of three apples, so counting fruit does not yield the weight answer. The printed2kg label assigns weight; no actual fruit weight is claimed.","cheese-price-v1":"Ask the missing cheese price after the apples. No amount, apple unit price or calculated change is printed.","browse-jacket-v2":"Browse jackets before deciding; actor-free eye/clothing context interpreted with the shop assistant’s native offer.","like-jacket-v1":"Express liking the jacket; no learner appearance, size or gender is drawn.","medium-jacket-v1":"Medium is an assigned practice clothing size, shown on the M tag; not the saved learner’s actual size.","larger-jacket-v3":"Request a larger jacket after the first does not fit. Rejected smaller jacket, smaller-to-larger arrow; no body judgement or gender is shown.","jacket-price-v2":"Ask the missing jacket price after finding a fit. The partner’s otherwise-hidden100-euro answer is not printed.","card-question-v1":"Ask whether card payment is possible. No permission or cash-only answer is exposed; actor-free card and terminal question.","cash-payment-v1":"Hand over cash in the assigned market payment role. No note value, apple price, total or change amount is invented.","stock-apples":"Ask about apple stock, not price.","car-object":"Jonas’s car in the moving practice; no learner driving ability is implied.","sofa-object":"The sofa in the new-flat moving practice.","jacket-object":"The jacket in Inga’s shop.","discount-object":"A possible discount; no numerical rate is supplied.","thinking":"The learner considering this purchase, matching saved gender; not a concluded decision."});
function shoppingRole(kind,yes=true){
 const badge=yes?'<path d="m77 59 8 8 14-18" fill="none" stroke="#00a56a" stroke-width="6"/>':'<path d="m78 49 18 18m0-18-18 18" stroke="#ff6657" stroke-width="6"/>';
 const body=kind==='drive'?'<path d="m12 33 12-20h38l12 20v30H12Z" fill="#00b9b0" stroke="#14264e" stroke-width="5"/><path d="M18 33h48M24 63v9M62 63v9" stroke="#14264e" stroke-width="5"/>':kind==='work'?'<rect x="10" y="24" width="61" height="46" rx="8" fill="#ffb900" stroke="#14264e" stroke-width="5"/><path d="M28 24V12h25v12M12 43h57" fill="none" stroke="#14264e" stroke-width="5"/>':kind==='eat'?'<circle cx="42" cy="42" r="24" fill="#fff8ee" stroke="#14264e" stroke-width="5"/><path d="M8 16v50M76 16v50M3 16v14h10V16" fill="none" stroke="#14264e" stroke-width="4"/>':kind==='rest'?'<path d="M9 20v48M9 50h63v18M12 34h25v16H12Zm25 16V30h22q13 0 13 20" fill="#00b9b0" stroke="#14264e" stroke-width="5"/>':kind==='costly'?'<text x="35" y="60" text-anchor="middle" font-size="48" font-family="sans-serif" fill="#14264e">€</text><path d="M67 62V16m-12 12 12-12 12 12" fill="none" stroke="#ff6657" stroke-width="6"/>':kind==='take'?'<path d="M13 29h53l6 41H7Zm13 0V15h27v14" fill="#ffb900" stroke="#14264e" stroke-width="5"/>':'<path d="M10 44h61M51 24l20 20-20 20" fill="none" stroke="#00b9b0" stroke-width="8"/>';
 return '<svg viewBox="0 0 105 82" aria-hidden="true" focusable="false">'+body+(kind==='costly'?'':badge)+'</svg>';
}
function shoppingPictureRole(name){const g=typeof S!=='undefined'?S.me?.g:'m';return '<svg viewBox="0 0 112 112" aria-hidden="true" focusable="false"><image href="'+image(cue(name),g).file+'" width="112" height="112"/></svg>';}
function movingShoppingApply(by){
 const essential=(name,text)=>[[cue(name)],text,true];
 const role=(label,context,kind,yes=true)=>({label,context,wide:true,html:shoppingRole(kind,yes)});
 install(by?.cv28,'Jonas is moving to a new flat. Availability, driving and meal choices are practice roles, not changes to your real profile. Jonas remains the named friend and recorded voice.','move-sofa-v1',[['Arrange help','cv28:1'],['Choose a driving role','cv28:3'],['Help with the move','cv28:5'],['Close the visit','cv28:12']],{
 'cv28:0':beat('move-sofa-v1','Jonas is arranging help with his flat move.'),
 'cv28:1o0-0':beat('move-sofa-v1','Jonas is moving house, not waking up.'),
 'cv28:1o1-0':essential('move-sofa-v1','Practice availability: free to help on Sunday.'),
 'cv28:1o1-2':beat('move-sofa-v1','The practice moving day is agreed.'),
 'cv28:2':beat('car-object','Jonas has the car. Choose your practice driving ability.'),
 'cv28:3o0-0':beat('move-sofa-v1','You continue helping with the move.'),
 'cv28:3o1-0':beat('move-sofa-v1','Jonas can drive; you continue helping.'),
 'cv28:4':beat('move-sofa-v1','The sofa needs lifting during the flat move.'),
 'cv28:7':beat('sofa-object','At the new flat, choose a practice meal preference.'),
 'cv28:8o0-0':beat('sofa-object','The visit continues at the new flat.'),
 'cv28:8o1-0':beat('sofa-object','The visit continues at the new flat.'),
 'cv28:9':essential('decline-money-v1','Decline the offered taxi money in this practice.'),
 'cv28:11':essential('sofa-object','Practice plan: leave now and close the visit.')
 },{'cv28:5':['Aš galiu padėti.'],'cv28:10':['Nereikia.']},{'cv28:5':'I can help.','cv28:10':"There’s no need."},{
 'cv28:1':{prompt:'Choose a practice availability role.',options:[role('Available to help','Practice availability: can help.','go'),role('Unavailable because of work','Practice availability: must work.','work',false)]},
 'cv28:3':{prompt:'Choose a practice driving role.',options:[role('Can drive in this practice','Practice driving ability: can drive.','drive'),role('Cannot drive in this practice','Practice driving ability: cannot drive.','drive',false)]},
 'cv28:8':{prompt:'Choose a practice meal preference.',options:[role('Want to eat in this practice','Practice preference: eat.','eat'),role('Prefer sleep in this practice','Practice preference: sleep instead of food.','rest',false)]}
 });
 install(by?.cv5,'At Aldona’s market stall, select an apple variety, buy an assigned weight and ask about cheese. Price reactions are practice choices. No apple unit price or change amount is invented.','stock-apples',[['Choose apples','cv5:3'],['Ask about cheese','cv5:7'],['React to the price','cv5:9'],['Pay and close','cv5:14']],{
 'cv5:0':beat('stock-apples','Ask about apple stock at the stall.'),
 'cv5:2':beat('select-apple-v2','The pointer marks your chosen apple variety.'),
 'cv5:4':essential('two-kg-apples-v2','Practice purchase: two kilograms of apples.'),
 'cv5:6':beat('cheese-price-v1','Now the cheese is the price question.'),
 'cv5:8':beat('cheese-price-v1','Choose a reaction to the cheese price you were told.'),
 'cv5:9o0-0':beat('cheese-price-v1','The seller has revised the cheese price.'),
 'cv5:9o0-2':beat('card-question-v1','Ask whether card payment is possible.'),
 'cv5:9o1-0':beat('card-question-v1','Ask whether card payment is possible.'),
 'cv5:11':beat('cash-payment-v1','Hand over the practice cash payment.'),
 'cv5:13':beat('cash-payment-v1','The seller gives change; close politely.')
 },{'cv5:1':['Ar turite obuolių?'],'cv5:12':['Prašau.']},{'cv5:1':'Do you have apples?','cv5:12':'Here you are.'},{'cv5:9':{prompt:'Choose a practice reaction to the price.',options:[role('React that the price is high','Practice reaction: the price is high.','costly'),role('Accept and take the cheese','Practice decision: take the cheese.','take')]}});
 const market=by?.cv5;if(market?.__dialogueContext)market.live.replyBeats={'cv5:10':essential('card-question-v1','Payment question: card.')};
 const consider={label:'Consider the jacket purchase',context:'Practice choice: consider this purchase.',wide:true,get html(){return shoppingPictureRole('thinking');}};
 install(by?.cv12,'Inga helps you try jackets. Medium is the assigned starting size for this practice. Fit and buying choices describe this scene, not your real body, preferences or finances.','browse-jacket-v2',[['Browse and choose','cv12:4'],['Try the practice size','cv12:10'],['Ask price and discount','cv12:14'],['Decide and pay','cv12:20']],{
 'cv12:0':beat('browse-jacket-v2','Browse the jackets before deciding.'),
 'cv12:3':beat('like-jacket-v1','This is the jacket you like in the practice.'),
 'cv12:5':essential('medium-jacket-v1','Practice clothing size: medium.'),
 'cv12:7':beat('medium-jacket-v1','Try the assigned size in the fitting room.'),
 'cv12:9':beat('larger-jacket-v3','The first jacket does not fit; request a larger one.'),
 'cv12:11':essential('jacket-price-v2','Practice fit: the larger jacket fits.'),
 'cv12:13':essential('discount-object','Ask about a possible discount.'),
 'cv12:15':beat('jacket-object','Choose a purchase decision after the offer.'),
 'cv12:16o1-0':essential('jacket-object','Practice decision now: take the jacket.'),
 'cv12:17':essential('card','Practice payment method: card.'),
 'cv12:19':beat('jacket-object','The purchase is complete; close politely.')
 },{'cv12:10':['Ar yra didesnis?'],'cv12:14':['Ar yra nuolaida?']},{'cv12:10':'Is there a bigger one?','cv12:14':'Is there a discount?'},{'cv12:16':{prompt:'Choose a practice purchase decision.',options:[role('Take the jacket now','Practice decision: take the jacket.','take'),consider]}});
 for(const id of ['cv28','cv5','cv12']){const c=by?.[id];if(!c?.__dialogueContext)continue;c.live.retainRoleCue=true;c.live.minCueSize=112;}
 const events=by?.cv28?.lines.filter(l=>l.kind==='t');if(events?.[0])events[0].pics=[cue('move-sofa-v1')];
 const fitting=by?.cv12?.lines.filter(l=>l.kind==='t');if(fitting?.[0])fitting[0].pics=[cue('jacket-object')];if(fitting?.[1])fitting[1].pics=[cue('medium-jacket-v1')];
}

Object.assign(refs,{"luggage-where-v1":["lt-context-luggage-where-v1"],"luggage-big-black-v1":["lt-context-luggage-big-black-v1"],"luggage-offer-small-v1":["lt-context-luggage-offer-small-v1"],"luggage-offer-blue-v1":["lt-context-luggage-offer-blue-v1"],"luggage-claim-black-v1":["lt-context-luggage-claim-black-v1"],"luggage-new-v1":["lt-context-luggage-new-v1"],"luggage-old-v1":["lt-context-luggage-old-v1"],"family-phone-man-who-v1":["lt-context-family-phone-man-who-v1"],"family-phone-man-traits-v1":["lt-context-family-phone-man-traits-v1"],"family-phone-woman-who-v1":["lt-context-family-phone-woman-who-v1"],"family-phone-woman-name-v2":["lt-context-family-phone-woman-name-v2"],"family-practice-brother-cheerful-v1":["lt-context-family-practice-brother-cheerful-v1"],"family-practice-sister-clever-v1":["lt-context-family-practice-sister-clever-v1"],"family-practice-two-children-v1":["lt-context-family-practice-two-children-v1"],"family-practice-daughter-v1":["lt-context-family-practice-daughter-v1"],"family-practice-none-v1":["lt-context-family-practice-none-v1"],"family-phone-parents-warm-v1":["lt-context-family-phone-parents-warm-v1"],"accept-more-coffee-v1":["lt-context-accept-more-coffee-v1"],"personal-name":["lt-personal-name-v1"]});
Object.assign(descriptions,{"luggage-where-v1":"Ask where your suitcase is at the lost-luggage desk. The location remains unknown; no airport directions or real baggage claim are invented.","luggage-big-black-v1":"The assigned owned suitcase is big and black. A small neutral reference shape supports size; no dimensions or weight are supplied.","luggage-offer-small-v1":"The clerk offers the pointed-at small neutral suitcase on the left; the practice owner’s big black reference bag is on the right. English referent labels distinguish offered from yours, not full target replies.","luggage-offer-blue-v1":"The clerk now offers the pointed-at big blue suitcase on the left; the owned practice bag remains big black on the right. Size is equal, color differs; labels ground this/my.","luggage-claim-black-v1":"Identify the big black suitcase as the assigned owner’s bag. No name, weight, new/old condition or incoming heavy description is printed.","luggage-new-v1":"New-looking big black suitcase assigned by the practice choice; shine is a mnemonic, not a real learner possession claim.","luggage-old-v1":"Worn big black suitcase with patches assigned by the practice choice; not a real learner possession or financial-status claim.","family-phone-man-who-v1":"A man in Jonas’s family photo; ask who he is. His name/relationship/traits are not printed; visible Jonas-phone ownership context is required.","family-phone-man-traits-v1":"Ask for a description of the same man in Jonas’s photo. The question/ruler placeholders do not supply his incoming cheerful/clever/tall answers or name.","family-phone-woman-who-v1":"The next woman in Jonas’s family photo; ask who she is. Do not print the incoming sister relation, name or town before listening.","family-phone-woman-name-v2":"Ask the pictured woman’s name; the blank name badge and pencil do not show Gintarė, Kaunas or a learner name. Requires visible Jonas-photo context.","family-practice-brother-cheerful-v1":"A fictional learner sibling relation and cheerful mnemonic. Requires visible practice brother/cheerful assignment; do not infer a real person’s lasting character from a smile or confuse with Jonas’s brother.","family-practice-sister-clever-v1":"A fictional learner sibling relation plus solved-puzzle mnemonic. Requires visible assigned sister/very-clever context; appearance does not prove intelligence, and this is not Jonas’s sister.","family-practice-two-children-v1":"Fictional learner parent relation with exactly two lower child nodes. Both child figures are neutral; do not invent their gender or imply real learner children.","family-practice-daughter-v1":"Fictional learner parent relation with one lower daughter node. Requires explicit practice-daughter context; not a sister at peer level or real family disclosure.","family-practice-none-v1":"Zero is an explicit no-children practice role; no crossed-out/deceased child is drawn. Do not reuse as a no-siblings graph without appropriate separate role framing.","family-phone-parents-warm-v1":"Warm reaction to two adults in Jonas’s family photo. Requires visible owner and warm-response context; no real personality, names or learner-parent identity is established by the faces.","accept-more-coffee-v1":"Accept more coffee offered in the native question. Cup, receiving arrow and check supply outgoing intention; not a price, real learner preference or unsupported tea/coffee discrimination test.","personal-name":"Your current saved name; the blank badge does not supply a fixed name or learner appearance."});
function luggageFamilyPictureRole(name,label,context,replaceBeatContext=false){return {label,context,replaceBeatContext,get html(){return shoppingPictureRole(name)+'<small class="role-choice-label">'+label+'</small>';}};}
function noSiblingRole(){return '<svg viewBox="0 0 112 112" aria-hidden="true" focusable="false"><circle cx="24" cy="34" r="13" fill="#fff8ee" stroke="#14264e" stroke-width="4"/><path d="M8 86V63q16-26 32 0v23Z" fill="#00b9b0" stroke="#14264e" stroke-width="4"/><path d="M45 68h22" stroke="#14264e" stroke-width="5"/><text x="88" y="80" text-anchor="middle" font-family="sans-serif" font-size="45" font-weight="700" fill="#14264e">0</text></svg><small class="role-choice-label">None</small>';}
function luggageFamilyApply(by){
 const essential=(name,text)=>[[cue(name)],text,true];
 install(by?.cv24,'At Rasa’s lost-luggage desk, the assigned suitcase is big and black. Its new/old condition is a practice choice. Offered bags and your practice bag stay distinct; this does not describe your real luggage.','luggage-where-v1',[['Find the suitcase','cv24:3'],['Choose its condition','cv24:5'],['Compare offered bags','cv24:10'],['Identify yourself and close','cv24:14']],{
 'cv24:0':essential('luggage-where-v1','Lost-luggage desk: your suitcase’s location is unknown.'),
 'cv24:2':essential('luggage-big-black-v1','Your assigned practice suitcase.'),
 'cv24:4':essential('luggage-big-black-v1','Your assigned practice suitcase.'),
 'cv24:5o0-0':essential('luggage-offer-small-v1','Offered bag: left. Your practice bag: right.'),
 'cv24:5o1-0':essential('luggage-offer-small-v1','Offered bag: left. Your practice bag: right.'),
 'cv24:7':essential('luggage-offer-blue-v1','Offered bag: left. Your practice bag: right.'),
 'cv24:9':essential('luggage-claim-black-v1','This is your practice suitcase.'),
 'cv24:11':essential('personal-name','Use your saved name.'),
 'cv24:13':essential('luggage-claim-black-v1','Your practice bag is returned.')
 },{'cv24:1':['Kur mano lagaminas?'],'cv24:10':['Tai mano lagaminas!']},{'cv24:1':'Where is my suitcase?','cv24:10':"That’s my suitcase!"},{'cv24:5':{prompt:'Choose a practice luggage condition.',options:[luggageFamilyPictureRole('luggage-new-v1','New','Practice luggage condition: new.'),luggageFamilyPictureRole('luggage-old-v1','Worn','Practice luggage condition: old.')]}});
 const luggage=by?.cv24;if(luggage?.__dialogueContext)luggage.live.replyBeats={'cv24:6':essential('luggage-offer-small-v1','Say no, this suitcase is small')};
 const siblings=[luggageFamilyPictureRole('family-practice-brother-cheerful-v1','Brother','Practice sibling: a brother; cheerful.',true),luggageFamilyPictureRole('family-practice-sister-clever-v1','Sister','Practice sibling: a sister; very clever.',true),{label:'None',context:'Practice sibling role: none.',replaceBeatContext:true,html:noSiblingRole()}];
 const children=[luggageFamilyPictureRole('family-practice-two-children-v1','2 children','Practice role: parent of two children.',true),luggageFamilyPictureRole('family-practice-daughter-v1','Daughter','Practice role: parent of a daughter.',true),luggageFamilyPictureRole('family-practice-none-v1','None','Practice role: no children.',true)];
 install(by?.cv25,'Jonas shows photos of his family. The sibling and children choices are fictional practice roles for you, not real family questions or changes to your profile. Photo ownership and practice relatives remain separate.','family-phone-man-who-v1',[['Ask about the photos','cv25:7'],['Choose a practice sibling','cv25:10'],['Choose a practice parent role','cv25:12'],['Respond and close','cv25:16']],{
 'cv25:0':essential('family-phone-man-who-v1','Jonas’s family photo: an unidentified person.'),
 'cv25:2':essential('family-phone-man-traits-v1','Jonas’s family photo: a person description.'),
 'cv25:4':essential('family-phone-woman-who-v1','Jonas’s next family photo.'),
 'cv25:6':essential('family-phone-woman-name-v2','Jonas’s family photo: an unknown name.'),
 'cv25:8':essential('family-phone-woman-name-v2','Jonas’s family photo.'),
 'cv25:9':essential('family-phone-man-who-v1','Jonas’s family photo.'),
 'cv25:10o0-0':essential('family-practice-brother-cheerful-v1','Practice sibling: a brother; cheerful.'),
 'cv25:10o1-0':essential('family-practice-sister-clever-v1','Practice sibling: a sister; very clever.'),
 'cv25:10o2-0':essential('family-phone-man-who-v1','Jonas’s family photo.'),
 'cv25:11':essential('family-phone-man-who-v1','Jonas’s family photo.'),
 'cv25:12o0-0':essential('family-practice-two-children-v1','Practice role: parent of two children.'),
 'cv25:12o1-0':essential('family-practice-daughter-v1','Practice role: parent of a daughter.'),
 'cv25:12o2-0':essential('family-practice-none-v1','Practice role: no children.'),
 'cv25:13':essential('family-phone-parents-warm-v1','Jonas’s family photo: a warm reaction.'),
 'cv25:15':essential('accept-more-coffee-v1','Practice choice: coffee accepted.')
 },{'cv25:10o0':['Aš turiu brolį.'],'cv25:10o1':['Aš turiu seserį.'],'cv25:12o0':['Aš turiu du vaikus.'],'cv25:12o1':['Aš turiu dukrą.'],'cv25:14':['Labai mieli.']},{'cv25:10o0':'I have a brother.','cv25:10o1':'I have a sister.','cv25:12o0':'I have two children.','cv25:12o1':'I have a daughter.','cv25:14':'Very sweet.'},{'cv25:10':{prompt:'Choose a practice sibling role.',options:siblings},'cv25:12':{prompt:'Choose a practice parent role.',options:children}});
 for(const id of ['cv24','cv25']){const c=by?.[id];if(c?.__dialogueContext){c.live.retainRoleCue=true;c.live.minCueSize=112;}}
}

/* Plain visual alternatives; source-review notes stay in private authoring records. */
Object.assign(descriptions,{"buy":"Person buying bread at a checkout.","search":"Person looking for the station with a map.","hurry":"Person hurrying toward a meeting.","student":"Student practice role.","dog":"Antanas’s dog.","station":"Friends waiting at a railway station.","jonas":"Jonas.","ruta":"Rūta.","antanas":"Antanas.","group-action-v1":"Question bubble directed toward two people and their activity.","pay-offer-v1":"Banknote offered toward a counter.","reciprocal-home-v1":"Two people exchanging home-location information.","reciprocal-origin-v1":"Two people exchanging place-of-origin information.","restaurant-question-v1":"Restaurant symbol beside a question mark.","straight-right-v2":"Schematic route goes straight, then turns right.","train-arrival-v2":"Train arriving on a railway.","unclear-route-v2":"Route with an unresolved direction question.","word-question-v1":"Speech bubble and a question about an expression.","work-attitude-v1":"Work symbol and a question about feelings toward it.","work-home-v1":"Work-from-home practice picture.","work-question-v1":"Question about a person’s work.","old-town-v1":"Historic-looking buildings in the old town.","hungry":"Hungry guest practice picture.","full":"Full guest practice picture.","allergy":"Nut-allergy practice picture.","soup":"Bowl of soup.","coffee":"Cup of coffee.","tea":"Cup of tea.","beer":"Beer offered in the practice scene.","meat":"Meat dish.","fish":"Fish dish.","still":"Glass of still water, without bubbles.","sparkling":"Glass of sparkling water, with bubbles.","egle":"Eglė, the waitress.","vytautas":"Vytautas, Rūta’s father.","petras":"Petras.","menu":"Restaurant menu.","card":"Payment card and terminal.","salt":"Salt at the table.","salt-request-v1":"Salt beyond a plate, with an arrow toward the diner.","table-two-v1":"Two chairs and two place settings.","recommendation-v1":"Open menu and a question for the waitress.","bill-request-v1":"Bill requested toward the diner after a meal.","food-enjoyed-v1":"Positive reaction to a meal.","straight-left-station-v1":"Schematic route goes straight, then left toward a station.","here-there-station-v1":"Current-position and station markers on a left-turn route.","map-request-v1":"Map and a request gesture.","station-distance-v1":"Station marker and an open distance question.","irena":"Irena, the ticket clerk.","mindaugas":"Mindaugas, the taxi driver.","bus-ticket-kaunas-v1":"Bus ticket with the destination label Kaunas.","bus-departure-time-v2":"Bus journey starts in Vilnius beside an unknown-time question.","bus-arrival-time-v2":"Bus journey ends in Kaunas beside an unknown-time question.","bus-bay-question-v1":"Question about a bus boarding bay.","bus-bay-left-v1":"Arrow points left toward bus boarding bays.","taxi-hotel-request-v1":"Taxi route toward a hotel and bed symbol.","show-hotel-address-v1":"Hotel address card held ready to show.","taxi-fare-question-v1":"Taxi beside a question about its fare.","taxi-start-v1":"Taxi ready to start moving.","taxi-stop-here-v2":"Open-palm stop gesture and a current-position marker.","coffee-price-v1":"Coffee beside a question mark and euro symbol.","cake-price-v1":"Cake beside a question mark and euro symbol.","three-cakes-coffee-v1":"Three slices of cake and one coffee.","clarify-money-v1":"Euro symbol, question mark and repeat arrow.","pay-ten-v1":"Ten-euro note offered downward toward a counter.","lukas-age-question-v2":"Lukas beside a cake marked with an age question.","work-now-v1":"Two work-calendar pages, with the current day highlighted.","work-next-day-v1":"Two work-calendar pages, with the next day highlighted.","study-today-lt-v1":"Current day highlights Lithuanian study alongside work.","meeting-place-question-v1":"Location marker containing a question mark.","hurry-cafe-time-question-v1":"Footsteps toward a café beside a question-mark clock.","wake-seven-v2":"Seven-o’clock wake-up cue with morning sun and a rising arrow beside a bed.","wash-coffee-v2":"Face-washing symbol followed by coffee.","home-cook-dinner-v1":"House, evening moon and arrow toward a cooking pot.","never-late-v2":"Repeated clock-and-check symbols with an always marker.","birute":"Birutė, the kiosk owner.","museum":"Museum building.","bus":"Bus.","endwork":"Person at a laptop, ending work at five.","sleep8":"Person in bed with an eight-hour sleep label.","sometimes":"Some occasions highlighted among several occasions.","move-sofa-v1":"Sofa beneath lifting arrows, a packing box and a house.","decline-money-v1":"Open palm held toward a banknote.","select-apple-v2":"Arrow points to a green apple beside a red apple.","two-kg-apples-v2":"Basket with three symbolic apples below a 2 kg label.","cheese-price-v1":"Cheese beside a question mark and euro symbol.","browse-jacket-v2":"Eye symbol beside a jacket.","like-jacket-v1":"Heart above a jacket.","medium-jacket-v1":"Jacket with an M size tag.","larger-jacket-v3":"Smaller jacket marked with a cross; arrow points to a larger jacket.","jacket-price-v2":"Jacket beside a question mark and euro symbol.","card-question-v1":"Payment card beside a terminal and question mark.","cash-payment-v1":"Banknote above a downward arrow toward a counter.","stock-apples":"Apple question directed toward a covered market crate.","car-object":"Car.","sofa-object":"Sofa.","jacket-object":"Jacket.","discount-object":"Percent tag, downward arrow and coin.","thinking":"Person in a thinking pose with a light bulb.","luggage-where-v1":"Black suitcase beside a location question and schematic arrow.","luggage-big-black-v1":"Large black suitcase beside a smaller grey size reference.","luggage-offer-small-v1":"Arrow singles out the small grey suitcase on the left; a large black reference suitcase is on the right.","luggage-offer-blue-v1":"Arrow singles out the large blue suitcase on the left; a large black reference suitcase is on the right.","luggage-claim-black-v1":"Large black suitcase with a check mark.","luggage-new-v1":"Black suitcase with shine marks.","luggage-old-v1":"Black suitcase with patches and scuffs.","family-phone-man-who-v1":"Phone screen shows a man and a question mark.","family-phone-man-traits-v1":"Man on a phone screen beside a ruler and question symbol.","family-phone-woman-who-v1":"Phone screen shows a woman and a question mark.","family-phone-woman-name-v2":"Woman on a phone screen beside a blank name badge, pencil and question mark.","family-practice-brother-cheerful-v1":"Two peer-level figures joined by a line, with a smile symbol above.","family-practice-sister-clever-v1":"Two peer-level figures joined by a line, with a completed puzzle and check above.","family-practice-two-children-v1":"One upper figure connects to two smaller lower figures.","family-practice-daughter-v1":"Parent-and-daughter diagram with one lower child node.","family-practice-none-v1":"Upper person connects to an empty lower branch marked 0.","family-phone-parents-warm-v1":"Two adults pictured on a phone screen beneath a heart.","accept-more-coffee-v1":"Cup of coffee with a receiving arrow and check mark.","personal-name":"Blank name badge and pencil."});
Object.assign(refs,{"train-seat-permission-v1":["lt-context-train-seat-permission-v1"],"train-fatigue-why-v1":["lt-context-train-fatigue-why-v1"],"train-workplace-question-v2":["lt-context-train-workplace-question-v2"],"train-job-search-v1":["lt-context-train-job-search-v1"],"train-interesting-work-v1":["lt-context-train-interesting-work-v1"],"train-work-finish-question-v1":["lt-context-train-work-finish-question-v1"],"train-stop-farewell-v1":["lt-context-train-stop-farewell-v1"]});
Object.assign(descriptions,{"train-seat-permission-v1":"Empty seat with a check mark and arrow toward it.","train-fatigue-why-v1":"Tired-looking face beside a question mark.","train-workplace-question-v2":"Briefcase beside a location pin containing a question mark.","train-job-search-v1":"Briefcase below a magnifying glass containing a question mark.","train-interesting-work-v1":"Briefcase beneath a star and small sparkles.","train-work-finish-question-v1":"Briefcase, end marker and clock containing a question mark; no hour is shown.","train-stop-farewell-v1":"Train beside a platform sign and positive speech bubble."});
/* Unbound train proposal: exact native speakers/lines and stable progress IDs remain. */
function trainContextApply(by){
 const essential=(name,text)=>[[cue(name)],text,true];
 install(by?.cv26,'On the train home from Kaunas, Agnė asks to sit beside you. Use your saved work/study role or choose a fictional job-search role. Her work and tiredness belong to her.','train-seat-permission-v1',[
  ['Welcome the passenger','cv26:3'],['Explore her work','cv26:7'],['Choose a role and follow up','cv26:11'],['Close the exchange','cv26:15']
 ],{
  'cv26:0':essential('train-seat-permission-v1','Practice: the seat beside you is free.'),
  'cv26:2':essential('train-fatigue-why-v1','Agnė is tired. The reason is unknown.'),
  'cv26:4':essential('train-workplace-question-v2','Agnė’s workplace is not known yet.'),
  'cv26:6':essential('work-attitude-v1','Agnė’s view of her work.'),
  'cv26:8':essential('work-question-v1','Agnė’s work.'),
  'cv26:9':essential('work-question-v1','Choose a work/study role for this practice.'),
  'cv26:10o0-0':essential('train-interesting-work-v1','Practice role: you find the work interesting.'),
  'cv26:10o1-0':essential('train-job-search-v1','Your selected job-search practice role.'),
  'cv26:14':essential('train-stop-farewell-v1','Agnė reaches her train stop.')
 },{},{},{'cv26:10':{prompt:'Choose a work/study practice role.',options:[
  luggageFamilyPictureRole('work-question-v1','Saved role','Use your saved work/study role.',true),
  luggageFamilyPictureRole('train-job-search-v1','Job search','Practice role: looking for work.',true)
 ]}});
 const c=by?.cv26;if(c?.__dialogueContext){c.live.retainRoleCue=true;c.live.minCueSize=112;c.live.replyBeats={'cv26:11':essential('train-work-finish-question-v1','Agnė’s finishing time is unknown.')};}
}

/* Next PATH scenes: image-first outgoing cues; complete source replies stay unchanged. */
function homeWeekendChoice(name,label,context,viewBox='0 0 512 512'){
 const file=diagram(name);
 return {label,context,replaceBeatContext:true,html:'<svg viewBox="'+viewBox+'" aria-hidden="true" focusable="false"><image href="'+file+'" width="512" height="512"/></svg>'};
}
function homeWeekendBeat(name,caption){return [(Array.isArray(name)?name:[name]).map(cue),caption,true];}
function homeWeekendApply(by){
 install(by?.cv27,'A cold, rainy evening at Laura’s new flat. You are the guest.','rain-cold-v6',[
  ['Weather','cv27:1'],['Laura’s flat','cv27:5'],['The offer','cv27:8'],['Close the visit','cv27:18']
 ],{}, {}, {}, {'cv27:8':{prompt:'Choose a response.',options:[
  homeWeekendChoice('tea-accept-cold-v6','Tea, please','Tea · yes, please · you are cold','120 220 150 145'),homeWeekendChoice('coffee-request-v6','Coffee, please','No tea, thanks · you want coffee','285 230 135 130')
 ]},'cv27:14':{prompt:'Choose how you feel in this practice.',options:[
  homeWeekendChoice('tired-happy-choice-v6','Tired','Say no, you are happy','70 205 125 125'),homeWeekendChoice('tired-happy-choice-v6','Happy','Say no, you are happy','315 205 125 125')
 ]}});
 const home=by?.cv27;if(home?.__dialogueContext){
  home.live.retainRoleCue=true;home.live.minCueSize=112;
  home.live.replyBeats={
   'cv27:1':homeWeekendBeat('rain-cold-v6','Say it’s raining, and cold'),
   'cv27:3':homeWeekendBeat('flat-compliment-v6','Thank her, and say her flat is very beautiful'),
   'cv27:5':homeWeekendBeat('bathroom-question-v6','Ask where the bathroom is'),
   'cv27:8o0':homeWeekendBeat('tea-accept-cold-v6','Tea · yes, please · you are cold'),
   'cv27:8o1':homeWeekendBeat('coffee-request-v6','No tea, thanks · you want coffee'),
   'cv27:10':homeWeekendBeat('close-window-v6','Agree, and ask her to close the window'),
   'cv27:12':homeWeekendBeat('light-switch-v6','Tell her to turn on the light'),
   'cv27:14o0':homeWeekendBeat('tired-happy-choice-v6','Say yes, you are tired'),
   'cv27:14o1':homeWeekendBeat('tired-happy-choice-v6','Say no, you are happy'),
   'cv27:16':homeWeekendBeat('hospitality-close-v6','Thank her for the food'),
   'cv27:18':homeWeekendBeat('hospitality-close-v6','Thank Laura · say bye')
  };
 }

 install(by?.cv7,'A Friday conversation with Rūta turns to weekend interests and a Saturday concert.','weekend-question-v6',[
  ['Weekend','cv7:1'],['Basketball','cv7:3'],['Free time','cv7:5'],['Music','cv7:9'],['Close','cv7:11']
 ],{}, {}, {}, {'cv7:3':{prompt:'Basketball',options:[
  homeWeekendChoice('basketball-like-v6','Like basketball','Say yes, you like it a lot','80 150 380 240'),homeWeekendChoice('basketball-dislike-v6','Dislike basketball','Basketball · no, don\'t like it','80 150 380 240')
 ]},'cv7:5':{prompt:'Choose an activity.',options:[
  homeWeekendChoice('hobby-options-v6','Read','Say you like to cook','35 210 135 120'),homeWeekendChoice('hobby-options-v6','Travel','Say you like to cook','180 205 145 130'),homeWeekendChoice('hobby-options-v6','Cook','Say you like to cook','325 220 155 140')
 ]}});
 const weekend=by?.cv7;if(weekend?.__dialogueContext){
  weekend.live.retainRoleCue=true;weekend.live.minCueSize=112;
  weekend.live.replyBeats={
   'cv7:1':homeWeekendBeat('cv7-no-plans-ask-back-v1','Say nothing special, and ask her back'),
   'cv7:3o0':homeWeekendBeat('basketball-like-v6','Say yes, you like it a lot'),
   'cv7:3o1':homeWeekendBeat('basketball-dislike-v6','Basketball · no, don\'t like it'),
   'cv7:5o0':homeWeekendBeat('hobby-options-v6','Say you like to read'),
   'cv7:5o1':homeWeekendBeat('hobby-options-v6','Say you like to travel'),
   'cv7:5o2':homeWeekendBeat('hobby-options-v6','Say you like to cook'),
   'cv7:7':homeWeekendBeat('cv7-positive-music-listening-v1','Say yes, you listen to music'),
   'cv7:9':homeWeekendBeat('music-like-v6','Say you like music'),
   'cv7:11':homeWeekendBeat('weekend-question-v6','Thank Rūta · say goodbye')
  };
 }

 install(by?.cv6,'Rūta invites you to a Saturday cinema plan. The café is the meeting point.','cinema-invite-v6',[
  ['Weekend','cv6:1'],['Invitation','cv6:3'],['Choose a time','cv6:5'],['Meeting point','cv6:6'],['Saturday','cv6:11']
 ],{}, {'cv6:3':['Noriu!'],'cv6:5o1-1':['Gerai, septintą valandą.','Septintą.'],'cv6:6':['Kavinėje.']}, {}, {'cv6:5':{prompt:'Choose a time to suggest.',options:[
  homeWeekendChoice('time-offer-v6','Seven','Suggest eight o’clock','90 190 165 170'),homeWeekendChoice('time-offer-v6','Eight','Suggest eight o’clock','282 190 165 170')
 ]}});
 const cinemaPlan=by?.cv6;if(cinemaPlan?.__dialogueContext){
  cinemaPlan.live.retainRoleCue=true;cinemaPlan.live.minCueSize=112;
  cinemaPlan.live.replyBeats={
   'cv6:1':homeWeekendBeat('cv7-no-plans-ask-back-v1','Say nothing special and ask her'),
   'cv6:3':homeWeekendBeat('cinema-invite-v6','Say yes, you would like to'),
   'cv6:5o0':homeWeekendBeat('time-offer-v6','Suggest seven o’clock'),
   'cv6:5o1':homeWeekendBeat('time-offer-v6','Suggest eight o’clock'),
   'cv6:5o1-1':homeWeekendBeat('cinema-invite-v6','Agree to the time suggested'),
   'cv6:6':homeWeekendBeat('cafe-meeting-v6','Suggest meeting by the café'),
   'cv6:8':homeWeekendBeat('cinema-goodbye-v6','Agree and say bye'),
   'cv6:11':homeWeekendBeat('saturday-late-message-v6','Say sorry, you are running late')
  };
  cinemaPlan.live.storyReplyBeats={'cv6:5o1-1':homeWeekendBeat(['counter-time-v6','accept-seven-v6'],'Counterproposal · OK, seven')};
 }
 install(by?.cv14,'It is Monday. Rūta asks about your weekend. Make up details or use your own.','cv14-weekend-fun-v1',[
  ['Weekend','cv14:1'],['Town','cv14:3'],['Friend','cv14:5'],['Restaurant','cv14:7'],['Your reaction','cv14:9'],['Sunday','cv14:11'],['At home','cv14:13'],['Next weekend','cv14:15']
 ],{}, {}, {}, {'cv14:9':{prompt:'Choose a meal reaction for this fictional practice.',options:[
  homeWeekendChoice('cv14-meal-liked-price-v1','Meal, smile, high cost','Say you liked it a lot but it was expensive'),
  homeWeekendChoice('cv14-meal-not-liked-v1','Meal and unhappy face','Say you didn’t like it')
 ]}});
 const past=by?.cv14;if(past?.__dialogueContext){
  past.live.retainRoleCue=true;past.live.minCueSize=112;
  past.live.replyBeats={
   'cv14:1':homeWeekendBeat('cv14-weekend-fun-v1','Say very good, it was fun'),
   'cv14:3':homeWeekendBeat('cv14-town-stroll-v1','Say you were in town'),
   'cv14:5':homeWeekendBeat('cv14-meet-friend-v1','Say you met a friend'),
   'cv14:7':homeWeekendBeat('cv14-restaurant-meal-v1','Say yes, you ate at a restaurant'),
   'cv14:9o0':homeWeekendBeat('cv14-meal-liked-price-v1','Say you liked it a lot but it was expensive'),
   'cv14:9o1':homeWeekendBeat('cv14-meal-not-liked-v1','Say you didn’t like it'),
   'cv14:9o1-1':homeWeekendBeat('cv14-meal-price-v1','Say because it was expensive'),
   'cv14:11':homeWeekendBeat('cv14-home-cold-v1','Say you stayed home because it was cold'),
   'cv14:13':homeWeekendBeat('cv14-film-at-home-v1','Say you watched a film'),
   'cv14:15':homeWeekendBeat('cv14-next-weekend-v1','Say yes, it will be fun')
  };
 }
}

/* Corrected holiday-plan scene cues: named Jonas stays fixed; all art is actor-neutral. */
function homeHolidayApply(by){
 install(by?.cv13,'Jonas asks about your summer holiday plans.','holiday-seaside-v1',[
  ['Summer holiday','cv13:1'],['Visit friends','cv13:3'],['Stay length','cv13:5'],['Travel choice','cv13:7'],['Jonas’s invitation','cv13:9'],['Tomorrow','cv13:11'],['Close the conversation','cv13:13']
 ],{}, {}, {}, {'cv13:9':{prompt:'Choose how to respond to Jonas.',options:[
  homeWeekendChoice('invite-yes-fun-v1','Smiling pair and check mark','Say yes, it will be fun','0 0 512 512'),
  homeWeekendChoice('invite-think-v1','Thought bubble and calendar','Say you’ll think about it','0 0 512 512')
 ]}});
 const holiday=by?.cv13;if(holiday?.__dialogueContext){
  holiday.live.retainRoleCue=true;holiday.live.minCueSize=112;
  holiday.live.replyBeats={
   'cv13:1':homeWeekendBeat('holiday-seaside-v1','Say you’ll go to the seaside in summer'),
   'cv13:3':homeWeekendBeat('visit-friends-v1','Say you will visit friends'),
   'cv13:5':homeWeekendBeat('one-week-v1','Say you’ll be there for a week'),
   'cv13:7':homeWeekendBeat('no-train-choose-bus-v1','Say no, you’ll go by bus'),
   'cv13:9o0':homeWeekendBeat('invite-yes-fun-v1','Say yes, it will be fun'),
   'cv13:9o1':homeWeekendBeat('invite-think-v1','Say you’ll think about it'),
   'cv13:11':homeWeekendBeat('tomorrow-work-v1','Say tomorrow you will work'),
   'cv13:13':homeWeekendBeat('good-luck-bye-v1','Wish Jonas good luck · say goodbye')
  };
 }
}

/* (3.204) cv31 Klaipėda: picture-led replies. Each caption names every part the reply needs; the English sentence stays
   behind help. The home country in cv31:6 comes from the learner's profile and is never pictured. */
function klaipedaApply(by){
 install(by?.cv31,'You arrive by train in Klaipėda and want to see the sea. Danutė is at the station.','cv31-ask-sea-v1',[
  ['Ask for the sea','cv31:0'],['Ask how long','cv31:2'],['Find the bus station','cv31:4'],['Say where you are from','cv31:6'],['Seen the sea?','cv31:8'],['Forest and sea','cv31:10'],['Your suitcase','cv31:12'],['Close politely','cv31:13']
 ],{}, {}, {}, {'cv31:12':{prompt:'Choose how to answer Danutė.',options:[
  homeWeekendChoice('cv31-suitcase-light-v1','No mark, suitcase and feather','Taxi? · no, this suitcase is light'),
  homeWeekendChoice('cv31-suitcase-heavy-v1','Yes mark, suitcase and heavy weight','Taxi? · yes, this suitcase is heavy')
 ]}});
 const c=by?.cv31;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv31:0':homeWeekendBeat('cv31-ask-sea-v1','Get her attention · ask where the sea is'),
   'cv31:2':homeWeekendBeat('cv31-how-long-v2','Bus ride · ask how long'),
   'cv31:4':homeWeekendBeat('cv31-thanks-bus-station-v2','Thank her · ask where the bus station is'),
   'cv31:6':homeWeekendBeat('cv31-yes-from-v1','Yes · say where you are from'),
   'cv31:8':homeWeekendBeat('cv31-not-yet-sea-v1','Seen the sea? · no, not yet'),
   'cv31:10':homeWeekendBeat('cv31-like-forest-sea-v2','Forest and sea · say you like both'),
   'cv31:12o0':homeWeekendBeat('cv31-suitcase-light-v1','Taxi? · no, this suitcase is light'),
   'cv31:12o1':homeWeekendBeat('cv31-suitcase-heavy-v1','Taxi? · yes, this suitcase is heavy'),
   'cv31:13':homeWeekendBeat('cv31-thanks-bye-v1','Thank her · say goodbye')
  };
 }
}

/* (3.205) cv32 at the doctor's: picture-led replies. Each caption names every part the reply needs; the English sentence
   stays behind help. The illness is the scene's, not the learner's real health. */
function doctorApply(by){
 install(by?.cv32,'Too long on a windy beach: you caught a cold. The hotel sends you to a doctor, Daiva.','cv32-caught-cold-v1',[
  ['Say what is wrong','cv32:1'],['Describe the symptoms','cv32:3'],['Headache?','cv32:5'],['Ask about medicine','cv32:7'],['Ask about the sea','cv32:9'],['Thank the doctor','cv32:11'],['At the check-up','cv32:14']
 ],{}, {}, {}, {'cv32:5':{prompt:'Choose how to answer Daiva.',options:[
  homeWeekendChoice('cv32-head-spinning-v1','Yes mark and a dizzy face','Headache? · yes, your head is spinning'),
  homeWeekendChoice('cv32-back-hurts-v2','No mark and a sore back','Headache? · no, but your back hurts')
 ]}});
 const c=by?.cv32;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv32:1':homeWeekendBeat('cv32-caught-cold-v1','Greet her · say you caught a cold'),
   'cv32:3':homeWeekendBeat('cv32-cough-runny-v2','Yes · you are coughing · and you have a runny nose'),
   'cv32:5o0':homeWeekendBeat('cv32-head-spinning-v1','Headache? · yes, your head is spinning'),
   'cv32:5o1':homeWeekendBeat('cv32-back-hurts-v2','Headache? · no, but your back hurts'),
   'cv32:7':homeWeekendBeat('cv32-need-medicine-v1','Medicine · ask if you need it'),
   'cv32:9':homeWeekendBeat('cv32-sea-allowed-v1','The sea · ask if you may go'),
   'cv32:11':homeWeekendBeat('cv32-agree-thanks-v1','Agree · thank her'),
   'cv32:14':homeWeekendBeat('cv32-feel-better-v1','You feel better · thank her')
  };
 }
}

/* (3.205) cv33 at the police station: picture-led replies. Each caption names every part the reply needs; the English
   sentence stays behind help. The theft belongs to the scene, not the learner. */
function policeApply(by){
 install(by?.cv33,'Back in Vilnius, your bag is stolen in the old town. You go to the police station; Andrius is on duty.','cv33-robbed-v1',[
  ['Say what happened','cv33:1'],['When and where','cv33:3'],['What was taken','cv33:5'],['Do you need a doctor?','cv33:7'],['Ask about the embassy','cv33:9'],['Thank him','cv33:11'],['Say goodbye','cv33:13']
 ],{}, {}, {}, {});
 const c=by?.cv33;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv33:1':homeWeekendBeat('cv33-robbed-v1','Say you have been robbed'),
   'cv33:3':homeWeekendBeat('cv33-yesterday-town-v1','When and where · yesterday · in town'),
   'cv33:5':homeWeekendBeat('cv33-passport-money-v1','What was taken · your passport · and your money'),
   'cv33:7':homeWeekendBeat('cv33-fine-no-doctor-v2','A doctor? · no, you are fine'),
   'cv33:9':homeWeekendBeat('cv33-embassy-where-v1','The embassy · ask where it is'),
   'cv33:11':homeWeekendBeat('cv33-thanks-much-v1','Thank him'),
   'cv33:13':homeWeekendBeat('cv31-thanks-bye-v1','Thank him · say goodbye')
  };
 }
}

/* (3.206) cv34 back at the language evening: picture-led replies. Each caption names every part the reply needs; the
   English sentence stays behind help. The home country in cv34:5 comes from the profile and is never pictured. */
function eveningApply(by){
 install(by?.cv34,'Months later, you go back to the language evening and speak only Lithuanian. Paulius sits down next to you.','cv34-learning-lt-v1',[
  ['Say you are learning','cv34:1'],['React to the compliment','cv34:3'],['Where you are from','cv34:5'],['How long here','cv34:7'],['Does he like it?','cv34:9'],['React and ask more','cv34:11'],['Accept the invitation','cv34:13'],['Ask for his number','cv34:14'],['Say goodbye','cv34:16']
 ],{}, {}, {}, {});
 const c=by?.cv34;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv34:1':homeWeekendBeat('cv34-learning-lt-v1','Yes · you are learning Lithuanian'),
   'cv34:3':homeWeekendBeat('cv34-seriously-thanks-v1','React: seriously? · thank him'),
   'cv34:5':homeWeekendBeat('cv34-from-ask-back-v1','Say where you are from · ask him back'),
   'cv34:7':homeWeekendBeat('cv34-how-long-here-v1','Ask how long he has been here'),
   'cv34:9':homeWeekendBeat('cv34-like-here-v1','Ask if he likes it here'),
   'cv34:11':homeWeekendBeat('cv34-tell-more-v1','React with surprise · ask him to tell you more'),
   'cv34:13':homeWeekendBeat('cv34-idea-come-v1','Will you come? · yes, you will come'),
   'cv34:14':homeWeekendBeat('cv34-ask-number-v1','Ask for his number'),
   'cv34:16':homeWeekendBeat('cv34-talk-tomorrow-v1','Nice to talk · see you tomorrow')
  };
 }
}

/* (3.207) cv35 at the clinic: picture-led replies. Each caption names every part the reply needs; the English sentence
   stays behind help. The illness belongs to the scene, not the learner. */
function clinicApply(by){
 install(by?.cv35,'You feel ill and go to the clinic. Dr Mindaugas sees you.','cv35-head-throat-v1',[
  ['Say what hurts','cv35:1'],['Since when · temperature','cv35:3'],['Cough and medicine','cv35:5'],['Ask about work','cv35:7'],['Thank the doctor','cv35:9']
 ],{}, {}, {}, {});
 const c=by?.cv35;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv35:1':homeWeekendBeat('cv35-head-throat-v1','Greet him · your head · and your throat hurt'),
   'cv35:3':homeWeekendBeat('cv35-since-temperature-v1','Since yesterday · yes, you have a temperature'),
   'cv35:5':homeWeekendBeat('cv35-night-cough-tea-v1','You cough at night · you only drank tea with honey'),
   'cv35:7':homeWeekendBeat('cv35-work-question-v1','Ask if you can go to work'),
   'cv35:9':homeWeekendBeat('cv35-understood-thanks-v1','You understand · thank the doctor')
  };
 }
}

/* (3.207) cv36 job interview: picture-led replies. Each caption names every part the reply needs; the English sentence
   stays behind help. The home country in cv36:1 is any country the course knows; the work history is a practice role. */
function interviewApply(by){
 install(by?.cv36,'A job interview at a hotel. Rasa, the manager, asks you questions. In this practice role you are from Ireland and have worked at a hotel reception.','cv36-from-two-years-v2',[
  ['Introduce yourself','cv36:1'],['Your experience','cv36:3'],['Your languages','cv36:5'],['Why this job','cv36:7'],['Shifts and start','cv36:9'],['Thank her','cv36:11']
 ],{}, {}, {}, {});
 const c=by?.cv36;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv36:1':homeWeekendBeat('cv36-from-two-years-v2','Greet her · in this role you are from Ireland · two years living in Lithuania'),
   'cv36:3':homeWeekendBeat('cv36-reception-v1','Yes · you worked at reception'),
   'cv36:5':homeWeekendBeat('cv36-languages-v1','You speak English · French · and a little Lithuanian'),
   'cv36:7':homeWeekendBeat('cv36-people-learn-v1','You like dealing with people · and want to learn Lithuanian better'),
   'cv36:9':homeWeekendBeat('cv36-shifts-start-v1','It suits you · ask when you can start'),
   'cv36:11':homeWeekendBeat('cv36-great-thanks-v1','Great · thank her for the interview')
  };
 }
}

/* (3.208) cv37 renting a flat: picture-led replies. Each caption names every part the reply needs; the English sentence
   stays behind help. The dog and the visit are practice details, not the learner's own. */
function flatApply(by){
 install(by?.cv37,'You phone Aldona about a flat to rent. The dog and the visit time are practice details.','cv37-calling-flat-free-v1',[
  ['Say why you are calling','cv37:1'],['Ask the rent','cv37:3'],['Ask about a dog','cv37:5'],['Arrange a visit','cv37:7'],['Say goodbye','cv37:9']
 ],{}, {}, {}, {});
 const c=by?.cv37;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv37:1':homeWeekendBeat('cv37-calling-flat-free-v1','Greet her · you are calling about the flat · ask if it is still free'),
   'cv37:3':homeWeekendBeat('cv37-rent-price-v1','Ask how much the rent is'),
   'cv37:5':homeWeekendBeat('cv37-dog-allowed-v1','Ask if you can live there with a dog'),
   'cv37:7':homeWeekendBeat('cv37-come-tomorrow-v1','Yes · ask if you can come tomorrow after work'),
   'cv37:9':homeWeekendBeat('cv37-great-see-tomorrow-v1','Great · see you tomorrow')
  };
 }
}

/* (3.208) cv38 returning a jacket: picture-led replies. Each caption names every part the reply needs; the English sentence
   stays behind help. The purchase is the scene's, not the learner's. */
function returnApply(by){
 install(by?.cv38,'You bought a jacket online, but it is wrong. You take it back to the shop; Jonas works there.','cv38-return-jacket-v1',[
  ['Say why you came','cv38:1'],['Say what is wrong','cv38:3'],['Show the receipt','cv38:5'],['Ask for another','cv38:7'],['Try it on','cv38:9']
 ],{}, {}, {}, {});
 const c=by?.cv38;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv38:1':homeWeekendBeat('cv38-return-jacket-v1','Greet him · you would like to return this jacket'),
   'cv38:3':homeWeekendBeat('cv38-too-big-colour-v1','It is too big · and the wrong colour'),
   'cv38:5':homeWeekendBeat('cv38-here-receipt-v1','Yes · here is the receipt'),
   'cv38:7':homeWeekendBeat('cv38-blue-smaller-v1','Ask for the same one · only blue · and smaller'),
   'cv38:9':homeWeekendBeat('cv38-try-where-v1','Yes, thanks · ask where you can try it on')
  };
 }
}

/* (3.209) cv39 holiday dreams: picture-led replies. Each caption names every part the reply needs; the English sentence
   stays behind help. Norway is the practice dream trip, not the learner's own plan. */
function dreamsApply(by){
 install(by?.cv39,'Over coffee, your friend Eglė starts dreaming about holidays. In this practice your dream trip is to Norway.','cv39-great-norway-v1',[
  ['Your dream trip','cv39:1'],['Why there','cv39:3'],['Where you would stay','cv39:5'],['Plan together','cv39:7']
 ],{}, {}, {}, {});
 const c=by?.cv39;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv39:1':homeWeekendBeat('cv39-great-norway-v1','That would be great · if you could, you would travel to Norway'),
   'cv39:3':homeWeekendBeat('cv39-mountains-sea-v1','You like mountains · and the sea · and it is very beautiful there'),
   'cv39:5':homeWeekendBeat('cv39-tent-cheaper-v2','You would live in a tent · it would be cheaper'),
   'cv39:7':homeWeekendBeat('cv39-gladly-save-v2','You would gladly go · but you need to start saving')
  };
 }
}

/* (3.209) cv40 the noisy neighbour: picture-led replies. Each caption names every part the reply needs; the English sentence
   stays behind help. The early start and the agreement are practice details. */
function neighbourApply(by){
 install(by?.cv40,'It is eleven at night. Loud music is coming from the flat above. You knock on Darius’s door.','cv40-late-loud-v1',[
  ['Explain the problem','cv40:1'],['Birthday, but…','cv40:3'],['Agree on quiet hours','cv40:5'],['Accept the invitation','cv40:7']
 ],{}, {}, {}, {});
 const c=by?.cv40;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv40:1':homeWeekendBeat('cv40-late-loud-v1','Greet him · apologise, but it is late · and the music is very loud'),
   'cv40:3':homeWeekendBeat('cv40-birthday-early-v1','New phrase: Su gimtadieniu! (Happy birthday!) · but you get up early for work tomorrow'),
   'cv40:5':homeWeekendBeat('cv40-thanks-quiet-ten-v1','Thank him · suggest you agree on quiet from ten on working days'),
   'cv40:7':homeWeekendBeat('cv40-love-come-night-v1','You would love to come · good night')
  };
 }
}

/* (3.209) cv41 childhood memories: picture-led replies. Each caption names every part the reply needs; the English sentence
   stays behind help. The childhood is a practice story, not the learner's own. */
function childhoodApply(by){
 install(by?.cv41,'Your neighbour Birutė, an older lady, asks about your childhood. The memories are a practice story.','cv41-summers-village-v1',[
  ['Summers as a child','cv41:1'],['What you did there','cv41:3'],['Grandma’s baking','cv41:5'],['And now?','cv41:7']
 ],{}, {}, {}, {});
 const c=by?.cv41;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv41:1':homeWeekendBeat('cv41-summers-village-v1','In summer · you and your family used to go to Grandma’s · in the countryside'),
   'cv41:3':homeWeekendBeat('cv41-play-swim-v1','As a child · you used to play outside · and you all used to swim in the lake'),
   'cv41:5':homeWeekendBeat('cv41-granny-baked-v1','Yes · Grandma used to bake cakes'),
   'cv41:7':homeWeekendBeat('cv41-rarely-miss-v1','Unfortunately rarely · but you really miss it')
  };
 }
}

/* (3.210) cv42 passing on a message: picture-led replies. Each caption names every part the reply needs; the English
   sentence stays behind help. The meeting and the report are practice details. */
function messageApply(by){
 install(by?.cv42,'Your colleague Laura asks what your boss said while she was out.','cv42-said-tomorrow-v1',[
  ['What the boss said','cv42:1'],['When and where','cv42:3'],['Anything else?','cv42:5'],['Pass on her answer','cv42:7']
 ],{}, {}, {}, {});
 const c=by?.cv42;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv42:1':homeWeekendBeat('cv42-said-tomorrow-v1','Yes · he said the meeting will be tomorrow'),
   'cv42:3':homeWeekendBeat('cv42-ten-office-v1','At ten o’clock · in his office'),
   'cv42:5':homeWeekendBeat('cv42-asked-report-v1','He asked whether the report is ready yet'),
   'cv42:7':homeWeekendBeat('cv42-sure-tell-v1','Of course · you will tell him she will send it by this evening')
  };
 }
}

/* (3.210) cv43: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The guests are part of the scene. */
function partyApply(by){
 install(by?.cv43,'At a friend’s party, Andrius asks you who the other guests are.','cv43-colleague-v1',[
  ['Who is by the window','cv43:1'],['The singer','cv43:3'],['The host','cv43:5'],['Introduce Andrius','cv43:7']
 ],{}, {}, {}, {});
 const c=by?.cv43;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv43:1':homeWeekendBeat('cv43-colleague-v1','That is your colleague · the one you work with'),
   'cv43:3':homeWeekendBeat('cv43-friend-sister-v1','That is Rūta · your friend’s sister'),
   'cv43:5':homeWeekendBeat('cv43-host-house-v1','That is the host · it is his house'),
   'cv43:7':homeWeekendBeat('cv43-sure-together-v1','Of course · let’s go together')
  };
 }
}

/* (3.210) cv44: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The meal belongs to the scene. */
function soupApply(by){
 install(by?.cv44,'In a restaurant your soup arrives cold. You call the waiter, Petras.','cv44-soup-cold-v1',[
  ['Complain politely','cv44:1'],['Thank and ask','cv44:3'],['Order something else','cv44:5'],['Thank him','cv44:7']
 ],{}, {}, {}, {});
 const c=by?.cv44;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv44:1':homeWeekendBeat('cv44-soup-cold-v1','Excuse me · but the soup is cold'),
   'cv44:3':homeWeekendBeat('cv44-thanks-no-cream-v1','Thank him · ask for it without sour cream'),
   'cv44:5':homeWeekendBeat('cv44-water-lemon-v1','Ask for a glass of water with lemon'),
   'cv44:7':homeWeekendBeat('cv44-very-kind-v1','That is very kind · thank him')
  };
 }
}

/* (3.210) cv45: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The trip belongs to the scene. */
function stationApply(by){
 install(by?.cv45,'At the station ticket office. Irena works at the window.','cv45-ticket-kaunas-v1',[
  ['Buy a ticket','cv45:1'],['When and what kind','cv45:3'],['Ask the time','cv45:5'],['Pay','cv45:7']
 ],{}, {}, {}, {});
 const c=by?.cv45;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv45:1':homeWeekendBeat('cv45-ticket-kaunas-v1','Ask for one ticket to Kaunas'),
   'cv45:3':homeWeekendBeat('cv45-today-return-v1','Today · return'),
   'cv45:5':homeWeekendBeat('cv45-when-train-v1','Ask when the train leaves'),
   'cv45:7':homeWeekendBeat('cv45-ok-card-v1','OK · ask if you can pay by card')
  };
 }
}

/* (3.210) cv46: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The rent and the contract are practice details. */
function rentApply(by){
 install(by?.cv46,'Your landlord Antanas wants to raise the rent. You try to negotiate.','cv46-too-much-agree-v1',[
  ['Push back','cv46:1'],['Make an offer','cv46:3'],['Offer a longer contract','cv46:5'],['Agree','cv46:7']
 ],{}, {}, {}, {});
 const c=by?.cv46;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv46:1':homeWeekendBeat('cv46-too-much-agree-v1','You understand, but it is too much · ask if you could come to an agreement'),
   'cv46:3':homeWeekendBeat('cv46-pay-on-time-v1','You always pay on time · you look after the flat · offer fifty euros more'),
   'cv46:5':homeWeekendBeat('cv46-two-years-v1','Offer to sign the agreement for two years'),
   'cv46:7':homeWeekendBeat('cv46-agreed-email-v1','Agreed · ask him to email the agreement')
  };
 }
}

/* (3.213) cv47: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The bill is a practice detail. */
function billApply(by){
 install(by?.cv47,'Your phone bill is far too high. You call customer service; Laura answers.','cv47-bill-error-v1',[
  ['Explain the problem','cv47:1'],['The wrong charge','cv47:3'],['Ask for a refund','cv47:5'],['Ask for confirmation','cv47:7']
 ],{}, {}, {}, {});
 const c=by?.cv47;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv47:1':homeWeekendBeat('cv47-bill-error-v1','Greet her · you got a bill · and there is a mistake in it'),
   'cv47:3':homeWeekendBeat('cv47-not-abroad-v1','You were charged for calls abroad · but you did not call abroad'),
   'cv47:5':homeWeekendBeat('cv47-keep-refund-v1','No, you always keep the phone with you · ask for a refund'),
   'cv47:7':homeWeekendBeat('cv47-thanks-email-v1','Thank her · ask for an email confirmation')
  };
 }
}

/* (3.213) cv48: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The opinion is a practice role. */
function newsApply(by){
 install(by?.cv48,'Over coffee, your friend Vytautas brings up a news story about banning cars from the old town. Your opinion here is a practice role.','cv48-heard-disagree-v1',[
  ['Disagree politely','cv48:1'],['Give an example','cv48:3'],['Add a condition','cv48:5'],['End on good terms','cv48:7']
 ],{}, {}, {}, {});
 const c=by?.cv48;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv48:1':homeWeekendBeat('cv48-heard-disagree-v1','You heard · but you disagree · you think it is a good idea'),
   'cv48:3':homeWeekendBeat('cv48-more-people-v1','In other countries · when cars were banned · more people came'),
   'cv48:5':homeWeekendBeat('cv48-buses-permits-v1','True · so more buses are needed · and permits for people with disabilities'),
   'cv48:7':homeWeekendBeat('cv48-sometimes-right-v1','Thank him · sometimes he is right too')
  };
 }
}

/* (3.213) cv49: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The career story is a practice role. */
function leaderApply(by){
 install(by?.cv49,'A job interview for a team leader position. Irena from HR asks you hard questions.','cv49-patience-listen-v1',[
  ['Your strength','cv49:1'],['Your weakness','cv49:3'],['Why this job','cv49:5'],['In five years','cv49:7']
 ],{}, {}, {}, {});
 const c=by?.cv49;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv49:1':homeWeekendBeat('cv49-patience-listen-v1','Your strength is patience · you can listen · and resolve conflicts calmly'),
   'cv49:3':homeWeekendBeat('cv49-delegate-v1','Sometimes you try too hard to do everything yourself · but you are learning to delegate'),
   'cv49:5':homeWeekendBeat('cv49-lead-team-v1','You want more responsibility · and the chance to lead a team'),
   'cv49:7':homeWeekendBeat('cv49-dept-learn-v1','You hope to run a department · and keep learning')
  };
 }
}

/* (3.213) cv50: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The pain belongs to the scene, not the learner. */
function backApply(by){
 install(by?.cv50,'Your back has hurt for a week. Dr Mindaugas asks for details.','cv50-back-week-v1',[
  ['Describe the pain','cv50:1'],['What happened','cv50:3'],['Where it hurts','cv50:5'],['Ask about work','cv50:7']
 ],{}, {}, {}, {});
 const c=by?.cv50;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv50:1':homeWeekendBeat('cv50-back-week-v1','Your back has hurt for a week · especially in the morning when you get up'),
   'cv50:3':homeWeekendBeat('cv50-furniture-v1','Last week you carried furniture · when you were moving'),
   'cv50:5':homeWeekendBeat('cv50-lower-here-v1','No · it only hurts lower down, here'),
   'cv50:7':homeWeekendBeat('cv50-work-computer-v1','Ask if you can work · you work at a computer')
  };
 }
}

/* (3.214) cv51: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The preferences are a practice role. */
function holidayApply(by){
 install(by?.cv51,'Your partner Agnė wants a beach holiday; you prefer the mountains. The preferences are a practice role.','cv51-beach-mountains-v1',[
  ['Say what you prefer','cv51:1'],['Suggest both','cv51:3'],['Give an example','cv51:5'],['Agree and plan','cv51:7']
 ],{}, {}, {}, {});
 const c=by?.cv51;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv51:1':homeWeekendBeat('cv51-beach-mountains-v1','Greece is beautiful · but beaches bore you · you would like the mountains'),
   'cv51:3':homeWeekendBeat('cv51-both-v1','What if you two found a place · with both the sea and the mountains?'),
   'cv51:5':homeWeekendBeat('cv51-croatia-day-v1','For example, Croatia · in the morning you two would walk in the mountains · after lunch you would lie by the sea'),
   'cv51:7':homeWeekendBeat('cv51-deal-hotel-v1','Deal · you will look for a hotel this evening')
  };
 }
}

/* (3.214) cv52: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The workload is a practice detail. */
function helpApply(by){
 install(by?.cv52,'You are overloaded at work and ask your colleague Petras for help.','cv52-too-much-v1',[
  ['Explain the problem','cv52:1'],['Ask for help','cv52:3'],['Agree on timing','cv52:5']
 ],{}, {}, {}, {});
 const c=by?.cv52;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv52:1':homeWeekendBeat('cv52-too-much-v1','You have too much work · the report must be ready by Friday'),
   'cv52:3':homeWeekendBeat('cv52-check-tables-v1','That would be great · ask him to check the figures in the tables'),
   'cv52:5':homeWeekendBeat('cv52-tomorrow-help-v1','Tomorrow is fine · next time you will help him')
  };
 }
}

/* (3.214) cv53: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The reason is a practice story. */
function apologyApply(by){
 install(by?.cv53,'You missed your friend Rasa’s birthday party without telling her. You call to apologise. The reason is a practice story.','cv53-sorry-birthday-v1',[
  ['Apologise','cv53:1'],['Explain','cv53:3'],['Reassure','cv53:5'],['Make it up','cv53:7']
 ],{}, {}, {}, {});
 const c=by?.cv53;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv53:1':homeWeekendBeat('cv53-sorry-birthday-v1','Say hi · you are very sorry you did not come to her birthday'),
   'cv53:3':homeWeekendBeat('cv53-right-hospital-v1','She is right · you should have written · your mum fell ill · you were at the hospital all evening'),
   'cv53:5':homeWeekendBeat('cv53-better-never-again-v1','Better now, thanks · it will not happen again'),
   'cv53:7':homeWeekendBeat('cv53-coffee-treat-v1','Thank her · invite her for coffee on Saturday · your treat')
  };
 }
}

/* (3.214) cv54: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The purchase is the scene’s. */
function refundApply(by){
 install(by?.cv54,'Your new headphones broke after a week. You return to the shop; Jurgita is at the counter.','cv54-broken-v1',[
  ['Explain the problem','cv54:1'],['Show the receipt','cv54:3'],['Choose a refund','cv54:5']
 ],{}, {}, {}, {});
 const c=by?.cv54;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv54:1':homeWeekendBeat('cv54-broken-v1','A week ago you bought these headphones · they do not work any more'),
   'cv54:3':homeWeekendBeat('cv54-receipt-refund-v1','Yes, here is the receipt · ask for a refund'),
   'cv54:5':homeWeekendBeat('cv54-money-back-v1','You would like your money back · you did not like these')
  };
 }
}

/* (3.215) cv55: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The garden is a practice detail. */
function treeApply(by){
 install(by?.cv55,'Your neighbour Antanas’s apple tree hangs over your fence and blocks the light.','cv55-talk-tree-v1',[
  ['Raise the topic','cv55:1'],['Explain the problem','cv55:3'],['Offer a compromise','cv55:5'],['Thank him','cv55:7']
 ],{}, {}, {}, {});
 const c=by?.cv55;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv55:1':homeWeekendBeat('cv55-talk-tree-v1','Good evening · you wanted to talk about his apple tree'),
   'cv55:3':homeWeekendBeat('cv55-branches-light-v1','The branches grow into your yard · block the light · your vegetables do not grow'),
   'cv55:5':homeWeekendBeat('cv55-cut-few-v1','You understand · no need to cut it down · maybe you two could just cut off a few branches'),
   'cv55:7':homeWeekendBeat('cv55-thanks-cake-v1','Thank him · you will bake a cake and share it')
  };
 }
}

/* (3.215) cv56: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The job is your friend’s story. */
function adviceApply(by){
 install(by?.cv56,'Your friend Paulius is thinking of quitting his job. He asks your advice.','cv56-other-job-v1',[
  ['Ask first','cv56:1'],['Give advice','cv56:3'],['Suggest a talk','cv56:5'],['Stay in touch','cv56:7']
 ],{}, {}, {}, {});
 const c=by?.cv56;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv56:1':homeWeekendBeat('cv56-other-job-v1','You understand him · ask if he already has another job'),
   'cv56:3':homeWeekendBeat('cv56-first-search-v1','If you were him · you would look for a new job first · and only then leave'),
   'cv56:5':homeWeekendBeat('cv56-talk-boss-v1','Suggest he talks to his boss once more · and says what he does not like'),
   'cv56:7':homeWeekendBeat('cv56-any-time-v1','Any time · ask him to let you know how it went')
  };
 }
}

/* (3.215) cv57: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The salary is a practice role. */
function salaryApply(by){
 install(by?.cv57,'You ask your manager Vytautas for a pay rise after a successful year. The figures are a practice role.','cv57-discuss-pay-v1',[
  ['Open the topic','cv57:1'],['Answer the objection','cv57:3'],['Give evidence','cv57:5'],['Accept on terms','cv57:7'],['Close politely','cv57:9']
 ],{}, {}, {}, {});
 const c=by?.cv57;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv57:1':homeWeekendBeat('cv57-discuss-pay-v1','Yes · you would like to discuss your salary · taking this year’s results into account'),
   'cv57:3':homeWeekendBeat('cv57-grown-v1','You understand the constraints · but your responsibilities have grown a lot over the year'),
   'cv57:5':homeWeekendBeat('cv57-market-v1','Based on market data · similar positions are valued at about fifteen per cent more'),
   'cv57:7':homeWeekendBeat('cv57-compromise-v1','An acceptable compromise · if the agreement is put in writing'),
   'cv57:9':homeWeekendBeat('cv57-appreciate-v1','Thank him for hearing you out · you appreciate his openness')
  };
 }
}

/* (3.215) cv58: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. You play the receptionist. */
function hotelApply(by){
 install(by?.cv58,'You work at a hotel reception. Gražina, a guest, is furious about her room.','cv58-sorry-check-v1',[
  ['Apologise','cv58:1'],['Admit the mistake','cv58:3'],['Offer a solution','cv58:5'],['Add a gesture','cv58:7'],['Close the service','cv58:9']
 ],{}, {}, {}, {});
 const c=by?.cv58;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv58:1':homeWeekendBeat('cv58-sorry-check-v1','You are very sorry for the inconvenience · ask to let you check her booking'),
   'cv58:3':homeWeekendBeat('cv58-right-sea-v1','She is completely right · the booking clearly says sea view · it is your mistake'),
   'cv58:5':homeWeekendBeat('cv58-suite-v1','Offer to move her straight away to a suite with a balcony · at no extra charge'),
   'cv58:7':homeWeekendBeat('cv58-night-dinner-v2','Also · you will take the price of one night off the bill · and invite her to dinner'),
   'cv58:9':homeWeekendBeat('cv58-glad-v1','You are glad you both found a solution · if she needs anything, she can ask any time')
  };
 }
}

/* (3.216) cv59: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The opinions are a practice role. */
function aiApply(by){
 install(by?.cv59,'Your colleague Karolis thinks artificial intelligence will soon replace your whole team. You disagree, politely.','cv59-not-clear-cut-v1',[
  ['Acknowledge','cv59:1'],['Add a limit','cv59:3'],['Look ahead','cv59:5'],['Suggest a way','cv59:7']
 ],{}, {}, {}, {});
 const c=by?.cv59;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv59:1':homeWeekendBeat('cv59-not-clear-cut-v1','You understand his worry · but you do not think it is all so clear-cut'),
   'cv59:3':homeWeekendBeat('cv59-faster-check-v1','Faster, yes · but not always more accurate · someone has to check the facts and take responsibility'),
   'cv59:5':homeWeekendBeat('cv59-new-tasks-v1','Likely some tasks will change · but new ones will appear · ones we cannot even imagine today'),
   'cv59:7':homeWeekendBeat('cv59-work-with-v1','You think it is worth learning to work with it · instead of trying to compete with it')
  };
 }
}

/* (3.216) cv60: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. Gentle cues only: no hospital or funeral images. */
function condolenceApply(by){
 install(by?.cv60,'Your friend Inga’s father has just died. You call her. The loss is a practice story.','cv60-sympathy-v1',[
  ['Offer sympathy','cv60:1'],['Remember him','cv60:3'],['Comfort her','cv60:5'],['Offer help','cv60:7']
 ],{}, {}, {}, {});
 const c=by?.cv60;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv60:1':homeWeekendBeat('cv60-sympathy-v1','Your deepest sympathy · you cannot even imagine how hard it is for her now'),
   'cv60:3':homeWeekendBeat('cv60-warm-welcome-v1','You remember how warmly he always welcomed all of you · he was an extraordinary person'),
   'cv60:5':homeWeekendBeat('cv60-cry-ok-v1','No need to apologise · she can cry as much as she needs · you are in no hurry'),
   'cv60:7':homeWeekendBeat('cv60-help-v1','Let me help · you can take care of the flowers · or come early and stay with her mum')
  };
 }
}

/* (3.216) cv61: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The career story is a practice role. */
function hardInterviewApply(by){
 install(by?.cv61,'Laima, a director, interviews you for a senior job and asks difficult questions. The answers are a practice role.','cv61-caring-v1',[
  ['Explain a gap','cv61:1'],['Name a weakness','cv61:3'],['Say why you move','cv61:5'],['Say your goal','cv61:7']
 ],{}, {}, {}, {});
 const c=by?.cv61;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv61:1':homeWeekendBeat('cv61-caring-v1','At that time you were caring for your sick father · hard, but it taught you patience and organisation'),
   'cv61:3':homeWeekendBeat('cv61-delegate-v1','Sometimes you take on too much yourself · instead of delegating to others · lately you are consciously learning to'),
   'cv61:5':homeWeekendBeat('cv61-grow-v1','You achieved everything you could there · you are looking for a place where you can keep developing and take on more responsibility'),
   'cv61:7':homeWeekendBeat('cv61-lead-team-v1','You hope to lead a team · and help the company expand into new markets')
  };
 }
}

/* (3.216) cv62: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The park is a practice scene. */
function parkApply(by){
 install(by?.cv62,'You want your sceptical neighbour Kazimieras to help clean up the park by the river.','cv62-no-funds-v1',[
  ['Give the reason','cv62:1'],['Reassure him','cv62:3'],['Offer him a role','cv62:5'],['Build on his story','cv62:7']
 ],{}, {}, {}, {});
 const c=by?.cv62;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv62:1':homeWeekendBeat('cv62-no-funds-v1','You understand his view · but the council has given this park no money for three years'),
   'cv62:3':homeWeekendBeat('cv62-initiative-v1','Of course nobody blames him · if you all do not take the initiative yourselves · nothing will change'),
   'cv62:5':homeWeekendBeat('cv62-advise-v1','He would not need to lift anything · he knows better than anyone how the park used to look · he could advise you'),
   'cv62:7':homeWeekendBeat('cv62-replant-v1','That is exactly the kind of story you need · maybe the two of you could replant those lindens together')
  };
 }
}

/* (3.218) cv63: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The quarrel is a practice story. */
function amendsApply(by){
 install(by?.cv63,'Your friend Simona is hurt that you forgot her birthday dinner. You make amends.','cv63-no-excuse-v1',[
  ['Admit it','cv63:1'],['Accept her anger','cv63:3'],['Explain','cv63:5'],['Make it up','cv63:7']
 ],{}, {}, {}, {});
 const c=by?.cv63;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv63:1':homeWeekendBeat('cv63-no-excuse-v1','You have no excuse · you completely forgot · you are very ashamed of it'),
   'cv63:3':homeWeekendBeat('cv63-right-angry-v1','You understand why she felt that way · she has every right to be angry · but you care about her a lot'),
   'cv63:5':homeWeekendBeat('cv63-too-much-work-v1','Lately so much work that you forgot even the most important things · not an excuse, just an explanation'),
   'cv63:7':homeWeekendBeat('cv63-saturday-dinner-v1','Let you make it up to her · on Saturday you invite her to dinner · at the restaurant she has long wanted to try')
  };
 }
}

/* (3.218) cv64: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The company is a practice role. */
function spokespersonApply(by){
 install(by?.cv64,'You are a company spokesperson. A journalist asks a hostile question about job cuts.','cv64-context-v1',[
  ['Accept the question','cv64:1'],['Say what you offer','cv64:3'],['Explain the numbers','cv64:5'],['Be honest','cv64:7']
 ],{}, {}, {}, {});
 const c=by?.cv64;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv64:1':homeWeekendBeat('cv64-context-v1','You understand why it looks that way · it is a legitimate question · ask to explain the context'),
   'cv64:3':homeWeekendBeat('cv64-retraining-v1','You completely agree · that is why every employee is offered retraining · and severance pay above what the law requires'),
   'cv64:5':homeWeekendBeat('cv64-orders-fell-v1','The profit was a one-off · orders fell by almost a third this year · you do not want to wait until twice as many must go'),
   'cv64:7':homeWeekendBeat('cv64-first-to-know-v1','You cannot promise what you do not know · and do not want to mislead · you can promise the employees themselves will be the first to learn of changes')
  };
 }
}

/* (3.218) cv65: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The contract is a practice detail. */
function contractorApply(by){
 install(by?.cv65,'Your builder is two months late with your house renovation and now asks for more money.','cv65-contract-deadline-v1',[
  ['Point to the contract','cv65:1'],['Answer his reason','cv65:3'],['Offer a compromise','cv65:5'],['Set the terms','cv65:7']
 ],{}, {}, {}, {});
 const c=by?.cv65;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv65:1':homeWeekendBeat('cv65-contract-deadline-v1','You understand prices are rising · but the contract clearly states the final sum · and a deadline that passed two months ago'),
   'cv65:3':homeWeekendBeat('cv65-your-risk-v1','Perhaps · but the price risk was his when he signed · besides, the delay cost you two extra months of rent'),
   'cv65:5':homeWeekendBeat('cv65-half-invoices-v1','You propose a compromise · you cover half of the proven rise in material costs if he gives invoices · and he finishes within three weeks'),
   'cv65:7':homeWeekendBeat('cv65-penalty-v1','Then for each day of delay you will deduct the penalty in the contract · that is fair to both sides')
  };
 }
}

/* (3.218) cv66: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The party is a practice scene. */
function midnightApply(by){
 install(by?.cv66,'It is midnight. Your angry neighbour knocks: your party is too loud. Calm things down.','cv66-music-off-v1',[
  ['Admit and act','cv66:1'],['Offer a way','cv66:3'],['Promise and invite','cv66:5']
 ],{}, {}, {}, {});
 const c=by?.cv66;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv66:1':homeWeekendBeat('cv66-music-off-v1','He is completely right, and you are very sorry · you really did not notice how the time went · you will switch the music off right away'),
   'cv66:3':homeWeekendBeat('cv66-text-me-v1','You understand his anger, it is inexcusable · could you give him your phone number · so next time he could just text you'),
   'cv66:5':homeWeekendBeat('cv66-ten-cake-v1','You promise quiet after ten in the evening from now on · tomorrow evening he should drop in · you would like to apologise properly, with a cake')
  };
 }
}

/* (3.218) cv67: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The company is a practice role. */
function badNewsApply(by){
 install(by?.cv67,'You are a manager. You must tell your long-serving colleague Jonas that his post is being abolished.','cv67-post-gone-v1',[
  ['Say it plainly','cv67:1'],['Say why','cv67:3'],['Give the options','cv67:5'],['Leave the door open','cv67:7']
 ],{}, {}, {}, {});
 const c=by?.cv67;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv67:1':homeWeekendBeat('cv67-post-gone-v1','Yes, Jonas · you do not want to beat about the bush · after the reorganisation his post will be abolished'),
   'cv67:3':homeWeekendBeat('cv67-department-moves-v1','No, and you want him to hear it clearly: it is not an assessment of his work · the decision is because the whole department is moving to another city'),
   'cv67:5':homeWeekendBeat('cv67-options-v1','He has several options · move with the department · take severance pay · or you will personally recommend him to other companies'),
   'cv67:7':homeWeekendBeat('cv67-door-open-v1','Of course, he can take his time · if he wants to talk again, your door is always open · you are truly very sorry, Jonas')
  };
 }
}

/* (3.218) cv68: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The report is a practice scene. */
function ethicsApply(by){
 install(by?.cv68,'Your boss asks you to change figures in a report to a funder. Refuse firmly but tactfully.','cv68-no-fake-v1',[
  ['Refuse politely','cv68:1'],['Name the risk','cv68:3'],['Offer another way','cv68:5'],['Offer help','cv68:7']
 ],{}, {}, {}, {});
 const c=by?.cv68;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv68:1':homeWeekendBeat('cv68-no-fake-v1','You understand how much this funding means to you all · but you cannot write down figures that do not match reality'),
   'cv68:3':homeWeekendBeat('cv68-reputation-v1','Perhaps they will not check · but if they did · you would risk not only the funding but the whole organisation’s reputation'),
   'cv68:5':homeWeekendBeat('cv68-honest-three-hundred-v1','No · you suggest honestly showing the results for the three hundred participants · and explaining how you will reach more next year'),
   'cv68:7':homeWeekendBeat('cv68-eye-plan-v1','Then at least you will be able to look them in the eye · and you would gladly help prepare a strong plan so it does not happen')
  };
 }
}

/* (3.218) cv69: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The family story is a practice role. */
function bakerApply(by){
 install(by?.cv69,'At a family dinner your uncle mocks your decision to leave law and become a baker. Answer with wit, not anger.','cv69-clients-v1',[
  ['Joke back','cv69:1'],['Turn it round','cv69:3'],['Remember Grandad','cv69:5']
 ],{}, {}, {}, {});
 const c=by?.cv69;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv69:1':homeWeekendBeat('cv69-clients-v1','Not yet, Uncle · unlike in court, your clients always leave satisfied · and even ask for an extra helping'),
   'cv69:3':homeWeekendBeat('cv69-four-am-v1','You used to earn more, but sleep less · now you get up at four in the morning · but at least you know why you get up'),
   'cv69:5':homeWeekendBeat('cv69-bees-v1','People asked the same about Grandad when he left the factory and started keeping bees · his honey, as Uncle will remember, still stands in his cupboard')
  };
 }
}

/* (3.218) cv70: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The family quarrel is a practice story. */
function neutralApply(by){
 install(by?.cv70,'Your partner’s mother wants you to take her side in a quarrel with her daughter, your partner. Stay kind but neutral.','cv70-both-dear-v1',[
  ['Stay neutral','cv70:1'],['Offer to listen','cv70:3'],['Suggest a place','cv70:5']
 ],{}, {}, {}, {});
 const c=by?.cv70;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv70:1':homeWeekendBeat('cv70-both-dear-v1','You can see she is very hurt, and that is understandable · but you would not want to take either side · both are very dear to you'),
   'cv70:3':homeWeekendBeat('cv70-talk-open-v1','You can talk to her and ask what stops her from coming · but you think the most important thing is that the two of them talk openly themselves'),
   'cv70:5':homeWeekendBeat('cv70-neutral-cafe-v1','What if they tried meeting somewhere neutral, say a café, where both would feel calmer · you could help organise it')
  };
 }
}

/* (3.219) cv8: picture-led replies and picture choices. Each caption names every part the reply needs; the English sentence
   stays behind help. */
function checkinApply(by){
 install(by?.cv8,'You arrive at your hotel in Klaipėda. Darius is at reception. The booking is a practice detail.','cv8-reservation-v1',[
  ['Check in','cv8:1'],['Say how long','cv8:5'],['Ask about breakfast','cv8:9'],['Ask for the Wi-Fi','cv8:11'],['Report a problem','cv8:16']
 ],{}, {}, {}, {'cv8:5':{prompt:'Choose how many nights.',options:[
  homeWeekendChoice('cv8-two-nights-v1','Yes mark and two moons','Yes · for two nights'),
  homeWeekendChoice('cv8-one-night-v1','No mark and one moon','No · for one night')
 ]},
 'cv8:16':{prompt:'Choose the problem in your room.',options:[
  homeWeekendChoice('cv8-shower-broken-v1','A crossed-out shower','The shower · say it does not work'),
  homeWeekendChoice('cv8-noisy-v1','Night, a bed and loud sound','Say it is noisy')
 ]}});
 const c=by?.cv8;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv8:1':homeWeekendBeat('cv8-reservation-v1','Greet him · say you have a reservation'),
   'cv8:3':homeWeekendBeat('personal-name','Tell him your name'),
   'cv8:5o0':homeWeekendBeat('cv8-two-nights-v1','Yes · for two nights'),
   'cv8:5o1':homeWeekendBeat('cv8-one-night-v1','No · for one night'),
   'cv8:7':homeWeekendBeat('cv8-passport-v1','Hand over your passport · say here you go'),
   'cv8:9':homeWeekendBeat('cv8-breakfast-v1','Breakfast · ask if it is included'),
   'cv8:11':homeWeekendBeat('cv8-wifi-v1','Wi-Fi · ask what the password is'),
   'cv8:13':homeWeekendBeat('cv33-thanks-much-v1','Great · thank him very much'),
   'cv8:16o0':homeWeekendBeat('cv8-shower-broken-v1','The shower · say it does not work'),
   'cv8:16o1':homeWeekendBeat('cv8-noisy-v1','Say it is noisy'),
   'cv8:17':homeWeekendBeat('cv33-thanks-much-v1','Thank him')
  };
 }
}

/* (3.219) cv9: picture-led replies and picture choices. Each caption names every part the reply needs; the English sentence
   stays behind help. */
function pharmacyApply(by){
 install(by?.cv9,'You wake up with a headache and walk into a pharmacy. Jurgita is at the counter. The illness is a practice story.','cv9-sick-v1',[
  ['Say what is wrong','cv9:1'],['Say where it hurts','cv9:3'],['Answer about a fever','cv9:5'],['Check the dose','cv9:7'],['Pay','cv9:11']
 ],{}, {}, {}, {'cv9:5':{prompt:'Choose how to answer Jurgita.',options:[
  homeWeekendChoice('cv9-fever-unknown-v1','A shrug beside a thermometer','A fever? · you do not know'),
  homeWeekendChoice('cv9-fever-yes-v1','Yes mark and a high thermometer','A fever? · yes, you have one')
 ]}});
 const c=by?.cv9;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv9:1':homeWeekendBeat('cv9-sick-v1','Greet her · say you are sick'),
   'cv9:3':homeWeekendBeat('cv9-headache-v1','What hurts · your head'),
   'cv9:5o0':homeWeekendBeat('cv9-fever-unknown-v1','A fever? · you do not know'),
   'cv9:5o1':homeWeekendBeat('cv9-fever-yes-v1','A fever? · yes, you have one'),
   'cv9:7':homeWeekendBeat('cv9-repeat-v1','Ask if she can repeat that'),
   'cv9:9':homeWeekendBeat('cv9-got-it-price-v1','You got it · ask how much it costs'),
   'cv9:11':homeWeekendBeat('card-question-v1','Ask if you can pay by card'),
   'cv9:13':homeWeekendBeat('cv31-thanks-bye-v1','Thank her very much · say goodbye')
  };
 }
}

/* (3.219) cv10: picture-led replies and picture choices. Each caption names every part the reply needs; the English sentence
   stays behind help. */
function friendsDinnerApply(by){
 install(by?.cv10,'Rūta invites you to dinner at her flat. Jonas is there too. Use everything you know.','cv10-gift-v1',[
  ['Arrive with a gift','cv10:1'],['Chat with Jonas','cv10:4'],['Answer about food','cv10:8'],['Talk about the city','cv10:11'],['Share your plan','cv10:13'],['Say goodbye','cv10:18']
 ],{}, {}, {}, {'cv10:8':{prompt:'Choose what to tell Rūta.',options:[
  homeWeekendChoice('cv10-hungry-v1','Yes mark, a face and cutlery','Hungry? · yes, you are'),
  homeWeekendChoice('cv10-no-meat-v1','An apology and crossed-out meat','Say sorry · you do not eat meat')
 ]}});
 const c=by?.cv10;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv10:1':homeWeekendBeat('cv10-gift-v1','Good evening · here is a gift for her'),
   'cv10:4':homeWeekendBeat('cv10-great-ask-back-v1','Say you feel great, thanks · ask how he is'),
   'cv10:6':homeWeekendBeat('cv10-me-too-v1','Tired · you are too'),
   'cv10:8o0':homeWeekendBeat('cv10-hungry-v1','Hungry? · yes, you are'),
   'cv10:8o1':homeWeekendBeat('cv10-no-meat-v1','Say sorry · you do not eat meat'),
   'cv10:9':homeWeekendBeat('cv10-tasty-v1','Thank her · it is very tasty'),
   'cv10:11':homeWeekendBeat('cv10-vilnius-beautiful-v1','Yes, a lot · Vilnius is very beautiful'),
   'cv10:13':homeWeekendBeat('cv10-kaunas-tomorrow-v1','Tomorrow · you are going to Kaunas'),
   'cv10:16':homeWeekendBeat('cv10-cheers-v1','Raise your glass · say cheers'),
   'cv10:18':homeWeekendBeat('cv31-thanks-bye-v1','Thank them very much · say see you later')
  };
 }
}

/* (3.219) cv15: picture-led replies and picture choices. Each caption names every part the reply needs; the English sentence
   stays behind help. */
function debateApply(by){
 install(by?.cv15,'Dinner with Rūta and Jonas again. This time they want your opinions. The opinions are a practice role.','cv15-disagree-vilnius-v1',[
  ['Give your opinion','cv15:2'],['Say what you prefer','cv15:4'],['Say you do not mind','cv15:6'],['Share your plan','cv15:8'],['Accept and leave','cv15:10']
 ],{}, {}, {}, {'cv15:2':{prompt:'Choose your side in the debate.',options:[
  homeWeekendChoice('cv15-disagree-vilnius-v1','No mark and Vilnius with a star','You disagree · Vilnius is very beautiful'),
  homeWeekendChoice('cv15-agree-v1','Two people and a check mark','You agree with him')
 ]}});
 const c=by?.cv15;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv15:2o0':homeWeekendBeat('cv15-disagree-vilnius-v1','You disagree · Vilnius is very beautiful'),
   'cv15:2o0-1':homeWeekendBeat('cv15-like-old-town-v1','Say why · because you like the old town'),
   'cv15:2o1':homeWeekendBeat('cv15-agree-v1','You agree with him'),
   'cv15:4':homeWeekendBeat('cv15-prefer-coffee-v1','Coffee or tea · you prefer coffee'),
   'cv15:6':homeWeekendBeat('cv15-same-to-me-v1','Either is fine · say you do not mind'),
   'cv15:8':homeWeekendBeat('cv15-work-then-home-v1','Tomorrow you will work · but in the evening you will be at home'),
   'cv15:10':homeWeekendBeat('cv15-how-nice-v1','How nice · thank her'),
   'cv15:12':homeWeekendBeat('cv15-me-too-bye-v1','You too · say see you')
  };
 }
}

/* Image-first conversation cues for the Lithuanian lake and late-arrival scenes. */
function lakeLateApply(by){
 install(by?.cv29,'Jonas is planning a trip to the lake. The meeting plan, drink and joining family member are practice details.','lake-rain-decline-v1',[
  ['Respond to the weather','cv29:1'],['Choose a drink','cv29:5'],['React to the water','cv29:7'],['Include Jonas’s sister','cv29:9'],['Agree on the meeting and close','cv29:11']
 ],{
  'cv29:0':homeWeekendBeat('lake-rain-decline-v1','Rainy lake plan · respond to the weather'),
  'cv29:2':homeWeekendBeat('accept-not-eaten-v1','Accept the change · explain you have not eaten'),
  'cv29:4':homeWeekendBeat(['coffee-cup-v1','tea-cake-v1'],'Choose a drink'),
  'cv29:6':homeWeekendBeat('cold-water-going-v1','Cold water · decide whether to go'),
  'cv29:8':homeWeekendBeat('sister-joins-agree-v1','Jonas’s sister wants to join · respond'),
  'cv29:10':homeWeekendBeat('station-two-deal-bye-v1','Meeting by the station · respond')
 },{}, {}, {'cv29:5':{prompt:'Choose a drink.',options:[
  homeWeekendChoice('coffee-cup-v1','Coffee','Ask for coffee','70 70 380 380'),
  homeWeekendChoice('tea-cake-v1','Tea and cake','Ask for tea and cake','0 0 512 512')
 ]}});
 const lake=by?.cv29;if(lake?.__dialogueContext){
  lake.live.retainRoleCue=true;lake.live.minCueSize=112;
  lake.live.replyBeats={
   'cv29:1':homeWeekendBeat('lake-rain-decline-v1','Say you’re not going, because it’s raining'),
   'cv29:3':homeWeekendBeat('accept-not-eaten-v1','Say OK, but you haven’t eaten yet'),
   'cv29:5o0':homeWeekendBeat('coffee-cup-v1','Ask for coffee'),
   'cv29:5o1':homeWeekendBeat('tea-cake-v1','Ask for tea and cake'),
   'cv29:7':homeWeekendBeat('cold-water-going-v1','Say that though it’s cold, you’re going'),
   'cv29:9':homeWeekendBeat('sister-joins-agree-v1','Say you think that’s good'),
   'cv29:11':homeWeekendBeat('station-two-deal-bye-v1','Agree, and say bye')
  };
 }

 install(by?.cv30,'You arrive late to meet Rūta. These explanations, breakfast answers and apology are fictional practice choices.','late-apology-clock-v1',[
  ['Apologise','cv30:1'],['Explain what happened','cv30:3'],['Answer about the morning','cv30:5'],['Answer about food','cv30:8'],['Close politely','cv30:10']
 ],{
  'cv30:0':homeWeekendBeat('late-apology-clock-v1','Meeting time · apologise for arriving late'),
  'cv30:2':homeWeekendBeat(['reason-forgot-v1','reason-restaurant-location-v1'],'Choose a reason'),
  'cv30:3o0-0':homeWeekendBeat('deny-repair-location-v1','Correct the misunderstanding · explain the location problem'),
  'cv30:3o1-0':homeWeekendBeat('missed-message-v1','Rūta sent a message · respond about seeing it'),
  'cv30:4':homeWeekendBeat('morning-sleep-v1','Answer about the morning'),
  'cv30:6':homeWeekendBeat(['ate-already-v1','not-eaten-yet-v1'],'Choose an answer about food'),
  'cv30:7':homeWeekendBeat(['ate-already-v1','not-eaten-yet-v1'],'Choose an answer about food'),
  'cv30:9':homeWeekendBeat('next-time-apology-v1','Agree about next time · apologise again')
 },{}, {}, {
  'cv30:3':{prompt:'Choose what happened.',options:[
   homeWeekendChoice('reason-forgot-v1','Forgot','Say you forgot','0 0 512 512'),
   homeWeekendChoice('reason-restaurant-location-v1','Could not find it','Say you didn’t know where the restaurant was','0 0 512 512')
  ]},
  'cv30:8':{prompt:'Choose a practice answer about food.',options:[
   homeWeekendChoice('ate-already-v1','Already ate','Say yes, you’ve already eaten','80 70 370 370'),
   homeWeekendChoice('not-eaten-yet-v1','Not eaten yet','Say no, you haven’t eaten yet','0 0 512 512')
  ]}
 });
 const late=by?.cv30;if(late?.__dialogueContext){
  late.live.retainRoleCue=true;late.live.minCueSize=112;
  late.live.replyBeats={
   'cv30:1':homeWeekendBeat('late-apology-clock-v1','Say sorry, you’re late'),
   'cv30:3o0':homeWeekendBeat('reason-forgot-v1','Say you forgot'),
   'cv30:3o0-1':homeWeekendBeat('deny-repair-location-v1','Say no, no, you didn’t know where the restaurant was'),
   'cv30:3o1':homeWeekendBeat('reason-restaurant-location-v1','Say you didn’t know where the restaurant was'),
   'cv30:3o1-1':homeWeekendBeat('missed-message-v1','Say you didn’t see it'),
   'cv30:5':homeWeekendBeat('morning-sleep-v1','Admit you were sleeping'),
   'cv30:8o0':homeWeekendBeat('ate-already-v1','Say yes, you’ve already eaten'),
   'cv30:8o1':homeWeekendBeat('not-eaten-yet-v1','Say no, you haven’t eaten yet'),
   'cv30:10':homeWeekendBeat('next-time-apology-v1','Agree about next time, and apologise again')
  };
 }
}

globalThis.WordamiDialogueCues=Object.freeze({apply,profile,image,files,register});
if(typeof LANG!=='undefined'&&LANG.code==='lt'&&typeof CONV_BY!=='undefined')apply(CONV_BY);
})();

/* (3.201) Reviewed natural alternatives for single Lithuanian reply lines (added to what the line accepts; never removes
   anything). Each keeps the line's meaning and yes/no; found by the independent 3.201 review of refused natural answers. */
globalThis.WordamiExtraReplies=Object.freeze({
 'cv7:3o0':['Labai patinka!','Taip, labai patinka!'],
 'cv7:3o1':['Nepatinka.','Ne, nepatinka.'],
 'cv9:5o1':['Turiu.','Taip, turiu.'],
 'cv13:7':['Ne, autobusu.','Autobusu.'],
 'cv25:10o2':['Neturiu.'],
 'cv26:1':['Taip, laisva.','Laisva.','Prašau.'],
 'cv27:8o1':['Nenoriu. Aš noriu kavos.','Ne, aš noriu kavos.','Ne, kavos.'],
 'cv31:8':['Dar nemačiau.','Ne, dar nemačiau.','Dar ne.','Ne, dar nemačiau jūros.','Dar nemačiau jūros.'],
 'cv33:7':['Ne, nereikia.','Nereikia.','Ne, viskas gerai.','Ne, nereikia. Aš gerai.','Ne, ačiū. Aš gerai.'],
 /* (3.203) from the 3.202 review: natural short answers that keep every part the reply asks for. Left out on purpose:
    "Žinoma!" alone (cv13:9o0 asks for "it will be fun"), "Taip, turiu." alone (cv38:5 asks for "here's the receipt"),
    "Ne, negaliu." alone (cv28:1o1 asks for "I have to work") */
 'cv6:5o0':['Gal septintą?','Septintą.','Septintą valandą.'],
 'cv6:5o1':['Gal aštuntą?','Aštuntą.','Aštuntą valandą.'],
 'cv8:5o1':['Ne, vienai.','Vienai nakčiai.'],
 'cv22:7o1':['Noriu.','Taip, noriu.','Taip, noriu kavos.'],
 'cv30:3o0-1':['Aš nežinojau, kur yra restoranas.'],
 'cv13:9o0':['Taip, žinoma! Bus smagu!','Žinoma, bus smagu!','Bus smagu!'],
 'cv17:3':['Taip, truputį.','Truputį kalbu.','Taip, truputį kalbu.','Taip, kalbu truputį.'],
 'cv22:7o0':['Nenoriu. Aš noriu arbatos.','Ne, aš noriu arbatos.','Ne, arbatos.'],
 'cv34:13':['Taip, ateisiu.','Ateisiu.','Taip, aš ateisiu.','Puiki idėja! Ateisiu.'],
 'cv35:3':['Nuo vakar. Taip, turiu.','Nuo vakar. Turiu.','Nuo vakar. Turiu temperatūrą.'],
 'cv38:5':['Taip, turiu. Štai kvitas.','Turiu. Štai kvitas.'],
 /* (3.204) from the 3.203 review */
 'cv14:7':['Taip, restorane.','Restorane.'],
 'cv19:12o0':['Taip, kalbu. Aš mokausi lietuvių kalbos.','Taip, kalbu. Mokausi lietuvių kalbos.'],
 'cv37:7':['Taip, norėčiau. Ar galiu ateiti rytoj po darbo?','Norėčiau. Ar galiu ateiti rytoj po darbo?','Taip. Ar galiu ateiti rytoj po darbo?','Taip! Ar galiu ateiti rytoj po darbo?'],
 /* (3.206) from the 3.205 review: fair complete answers on the new picture-led lines */
 'cv31:2':['Kiek laiko važiuoti?'],
 'cv32:3':['Taip, kosėju. Man sloga.','Taip, aš kosėju. Man sloga.'],
 'cv32:7':['Ar reikia vaistų?','Ar man reikia vaistų?'],
 'cv32:9':['Ar galiu eiti prie jūros?'],
 'cv33:1':['Laba diena. Mane apvogė!'],
 'cv33:3':['Mieste, vakar.','Vakar mieste.'],
 'cv33:5':['Mano pinigai ir pasas.','Pasas ir pinigai.','Pinigai ir pasas.','Mano pasas ir mano pinigai.'],
 'cv33:9':['Atsiprašau, kur yra ambasada?'],
 'cv33:11':['Ačiū labai!','Labai jums ačiū!'],
 /* (3.207) from the 3.206 review */
 'cv32:5o0':['Taip, svaigsta galva.'],
 'cv34:1':['Taip, aš irgi mokausi.','Taip, irgi mokausi.','Aš irgi mokausi.','Taip, aš irgi mokausi lietuvių kalbos.','Taip, irgi mokausi lietuvių kalbos.'],
 'cv34:3':['Ačiū! Rimtai?'],
 'cv34:5':['Aš esu iš Amerikos. Iš kur tu esi?','Esu iš Amerikos. Iš kur tu esi?'],
 'cv34:7':['Kiek laiko tu čia gyveni?','Kiek laiko čia gyveni?'],
 'cv34:11':['Rimtai? Papasakok daugiau.'],
 'cv34:14':['Koks tavo telefono numeris?'],
 /* (3.208) from the 3.207 review */
 'cv3:3o0':['Aš norėčiau be dujų.','Be dujų, prašau.'],
 'cv8:5o0':['Taip.'],
 'cv8:16o1':['Kambarys triukšmingas.'],
 'cv21:18':['Taip.'],
 'cv35:1':['Laba diena! Man skauda gerklę ir galvą.','Laba diena. Man skauda gerklę ir galvą.'],
 'cv35:9':['Supratau. Labai ačiū!','Supratau. Ačiū, daktare.'],
 'cv36:5':['Kalbu angliškai, prancūziškai ir truputį lietuviškai.'],
 'cv36:9':['Taip, man tinka. Kada galiu pradėti?'],
 'cv36:11':['Puiku! Labai ačiū už pokalbį.'],
 /* (3.209) from the 3.208 review */
 'cv36:1':['Laba diena. Aš iš Airijos. Gyvenu Lietuvoje dvejus metus.','Laba diena. Aš esu iš Airijos. Lietuvoje gyvenu dvejus metus.'],
 'cv36:3':['Taip, turiu. Dirbau registratūroje.'],
 'cv37:1':['Laba diena, skambinu dėl buto. Ar butas dar laisvas?'],
 'cv37:5':['Ar galiu gyventi su šunimi?'],
 'cv38:3':['Spalva ne ta, ir ji per didelė.'],
 'cv38:7':['Ar turite tokią pačią, tik mažesnę ir mėlyną?'],
 'cv38:9':['Taip, ačiū. Kur galima pasimatuoti?'],
 /* (3.210) from the 3.209 review */
 'cv37:3':['O kiek kainuoja nuoma?'],
 'cv39:3':['Man patinka jūra ir kalnai. Ir ten labai gražu.'],
 'cv40:1':['Labas vakaras. Atsiprašau, jau vėlu ir muzika labai garsi.','Labas vakaras. Atsiprašau, bet jau vėlu ir muzika labai garsi.'],
 'cv40:5':['Ačiū. Gal darbo dienomis tyla nuo dešimtos?'],
 'cv41:3':['Vaikystėje žaisdavome lauke ir maudydavomės ežere.'],
 'cv41:5':['Taip, ji kepdavo pyragus.'],
 'cv42:3':['Dešimtą, jo kabinete.','Dešimtą valandą jo kabinete.'],
 'cv43:5':['Tai šeimininkas. Čia jo namas.'],
 'cv43:7':['Žinoma! Eikime kartu.'],
 'cv44:3':['Ačiū. Prašau be grietinės.'],
 'cv46:1':['Suprantu, bet man tai per daug. Ar galėtume susitarti?','Suprantu, bet tai per daug. Ar galėtume susitarti?'],
 /* (3.211) from the 3.210 review: answers built from the captions */
 'cv43:3':['Tai Rūta, mano draugo sesuo.','Tai Rūta. Ji mano draugo sesuo.','Tai Rūta. Ji yra mano draugės sesuo.'],
 'cv44:5':['Stiklinę vandens su citrina, prašau.','Stiklinę vandens su citrina.'],
 'cv45:1':['Vieną bilietą į Kauną, prašau.'],
 'cv45:7':['Gerai. Galiu mokėti kortele?'],
 'cv46:3':['Visada moku laiku ir rūpinuosi butu. Siūlau penkiasdešimt eurų daugiau.'],
 'cv46:5':['Galiu pasirašyti sutartį dvejiems metams.'],
 'cv46:7':['Sutarta. Atsiųskite sutartį elektroniniu paštu.'],
 'cv23:1':['Laba diena! Vienas bilietas į Kauną, prašau.','Vienas bilietas į Kauną, prašau.'],
 'cv31:4':['Ačiū! Kur yra autobusų stotis?','Ačiū! O kur autobusų stotis?'],
 'cv31:10':['Man patinka jūra ir miškas!','Man labai patinka miškas ir jūra!'],
 'cv31:12o0':['Ne, jis lengvas.','Ne, ačiū. Šis lagaminas lengvas.'],
 'cv68:5':['Siūlau sąžiningai parodyti trijų šimtų dalyvių rezultatus ir paaiškinti, kaip kitais metais pasieksime daugiau.']
});
