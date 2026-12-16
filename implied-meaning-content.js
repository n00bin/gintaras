/* Same utterance, contrasting situations. No changes to published course text or outcomes. */
(()=>{'use strict';if(LANG.code!=='lt')return;
const groups=[
 {id:'solution',cardId:'u221a-1:1',literal:'The speaker admires an inventive solution.',ironic:'The speaker criticises a familiar idea as unoriginal.',
  scenes:{literal:[{kind:'ideas',repeated:false,caption:'Two earlier methods failed. A colleague invents a different method, and it solves the problem.'},{kind:'ideas',repeated:false,caption:'A team has been stuck for days. Someone proposes an approach none of them had considered, and it works.'}],
   ironic:[{kind:'ideas',repeated:true,caption:'Two identical attempts have failed. A colleague presents exactly the same method again as a new idea.'},{kind:'ideas',repeated:true,caption:'Everyone has already tried this familiar method. Someone announces it again as a completely original solution.'}]},
  why:{literal:'The new approach really is different and useful. The positive words fit genuine admiration here.',ironic:'Calling a repeated, familiar idea original conflicts with what happened. In this scene the positive wording conveys criticism.'}},
 {id:'certificate',cardId:'u221a-1:2',literal:'The additional certificate is welcome and useful.',ironic:'The speaker is frustrated by an unnecessary extra certificate.',
  scenes:{literal:[{kind:'papers',duplicate:false,caption:'Several different documents are needed. The final missing certificate arrives, so the application can now be completed.'},{kind:'papers',duplicate:false,caption:'The applicant already has several qualifications. This additional certificate is the one an employer specifically requested.'}],
   ironic:[{kind:'papers',duplicate:true,caption:'The office has already accepted this certificate twice. It now requests another identical copy without explaining why.'},{kind:'papers',duplicate:true,caption:'A person has supplied the complete set of documents. Another counter asks for the same certificate all over again.'}]},
  why:{literal:'This additional document meets a real outstanding need, so the positive wording can be sincere.',ironic:'The extra document adds pointless work rather than solving a need. The praise is ironic in this scene.'}},
 {id:'wait',cardId:'u221a-2:4',literal:'The speaker decides to order lunch during a genuinely short wait.',ironic:'The speaker expects the promised short wait to take much longer.',
  scenes:{literal:[{kind:'clock',minutes:5,caption:'At a takeaway counter, lunch can be ready in five minutes. The hungry customer has enough time and decides to order.'},{kind:'clock',minutes:5,caption:'A cafe is reliably serving quick lunches. The speaker has time for its five-minute takeaway service and has not eaten.'}],
   ironic:[{kind:'clock',minutes:45,caption:'The queue has not moved for forty-five minutes. Staff keep promising that the wait will be only five more minutes.'},{kind:'clock',minutes:35,caption:'A repair has already taken thirty-five minutes. After several missed promises, the worker again says it needs just five minutes.'}]},
  why:{literal:'The situation supports the short time estimate and a practical decision to buy lunch. The words need not be ironic.',ironic:'Repeated delays make the new five-minute promise doubtful. Ordering a meal suggests the speaker expects another long wait.'}}
];
globalThis.WordamiImpliedMeaningContent=Object.freeze({version:2,language:'lt',groups,contrast:{directCardId:'u22a-1:0',positiveCardId:'u22a-1:1',directMeaning:'The speaker directly says they dislike the situation.',directWhy:'The negative evaluation is stated directly. These words do not use positive praise to imply dissatisfaction.'},
 unknown:{caption:'You see only this sentence. There is no information about what happened before it or how it was said.',why:'Without the situation or tone, more than one interpretation is possible. Positive words alone do not establish irony.'}});
})();
/* Spanish and French: the same practice with lines of their own irony units. A card is named by its text; if one is missing, nothing shows. */
(()=>{'use strict';if(!['es','fr'].includes(LANG.code)||typeof ITEMS==='undefined')return;
const good=caption=>({kind:'mood',good:true,caption}),bad=caption=>({kind:'mood',good:false,caption}),clock=(minutes,caption)=>({kind:'clock',minutes,caption});
const own={es:{unit:'u322',direct:'¡Qué lástima!',positive:'¡Qué bueno!',groups:[
 {id:'punctual',text:'¡Qué puntualidad!',literal:'The speaker is impressed that someone is exactly on time.',ironic:'The speaker praises the timing but means the opposite: someone is very late.',
  scenes:{literal:[clock(0,'The plumber said ten o’clock. At ten exactly, the doorbell rings.'),clock(0,'In heavy rain and traffic, the whole team still arrives at the minute agreed.')],ironic:[clock(50,'The meeting was at ten. Someone walks in at ten to eleven with a coffee in hand.'),clock(40,'Dinner was at eight. The last guest arrives forty minutes later and says nothing about it.')]},
  why:{literal:'They really did arrive on time, so the praise can be sincere.',ironic:'Nobody praises a delay like this. The words say the opposite of what happened.'}},
 {id:'luck',text:'Vaya, qué suerte la mía.',literal:'The speaker really feels lucky.',neutral:'Well, what luck I have!',ironic:'The speaker says “lucky” but means the opposite.',
  scenes:{literal:[good('You find the last free table, next to the window, just before the rain starts.'),good('The ticket you bought for a friend’s raffle wins the first prize.')],ironic:[bad('You step off the bus into a deep puddle, and the bus leaves with your umbrella.'),bad('You queue for an hour, and the window closes just when your turn comes.')]},
  why:{literal:'Something good and unlikely happened, so the words can mean just what they say.',ironic:'What happened is bad, so the cheerful words are a wry complaint.'}},
 {id:'thanks',text:'Gracias, eres un sol.',literal:'The speaker is really grateful.',ironic:'The speaker says thank you but means the opposite.',
  scenes:{literal:[good('You are ill in bed. A neighbour brings you hot soup.'),good('A colleague stays late to help you finish.')],ironic:[bad('Your brother eats the lunch you made for work and leaves you the empty box.'),bad('Your flatmate uses all the hot water just before your shower.')]},
  why:{literal:'Someone really helped, so the thanks can be sincere.',ironic:'Nobody helped here, so the thanks mean the opposite.'}}]},
fr:{unit:'u312',direct:"ce n'est pas terrible",positive:"C'est super",groups:[
 {id:'thanks',text:'Merci de votre aide',literal:'The speaker is thanking people for real help.',ironic:'The speaker says thank you but means the opposite.',
  scenes:{literal:[good('Two neighbours carry your sofa up to the third floor.'),good('A passer-by helps you push the car.')],ironic:[bad('You carry ten boxes upstairs while your colleagues watch from the sofa.'),bad('You clear up alone after the party. The others are on their phones.')]},
  why:{literal:'They really did help, so the thanks can be sincere.',ironic:'Nobody helped, so the thanks mean the opposite.'}},
 {id:'clever',text:"c'est malin !",literal:'The speaker admires a clever idea.',neutral:'That’s clever!',ironic:'The speaker says “clever” but means the opposite.',
  scenes:{literal:[good('The jar won’t open. Someone puts a rubber band round the lid, and it turns at once.'),good('To find the car again, your friend takes a photo of the space number.')],ironic:[bad('Your friend shakes the bottle for fun, then opens it over your clean shirt.'),bad('To win a bet, someone throws the house keys up and they land on the roof.')]},
  why:{literal:'The idea works and is useful, so the praise can be sincere.',ironic:'The result is a mess, so the praise means the opposite.'}},
 {id:'great',text:"C'est génial !",literal:'The speaker is really delighted.',ironic:'The speaker says “great” but means the opposite.',
  scenes:{literal:[clock(0,'The train was announced late, but it comes in on time and you catch your connection.'),good('You are told that the flat with the balcony is yours from next month.')],ironic:[clock(55,'The train is fifty-five minutes late, and the waiting room is locked.'),bad('It is the first day of the holiday. The tent has a hole in it and it starts to pour.')]},
  why:{literal:'The news is good, so the delight can be real.',ironic:'Nothing about this is great. The tone and the situation turn the words round.'}}]}}[LANG.code];
const card=text=>ITEMS.find(i=>(i.lt0||i.lt)===text)?.id,groups=own.groups.map(({text,...g})=>({...g,cardId:card(text)})),directCardId=card(own.direct),positiveCardId=card(own.positive);
if(!directCardId||!positiveCardId||groups.some(g=>!g.cardId))return;
globalThis.WordamiImpliedMeaningContent=Object.freeze({version:2,language:LANG.code,unit:own.unit,groups,contrast:{directCardId,positiveCardId,directMeaning:'The speaker says directly that it isn’t good.',directWhy:'The negative opinion is stated directly. These words don’t use praise to hint at it.'},
 unknown:{caption:'You see only this sentence. There is no information about what happened before it or how it was said.',why:'Without the situation or tone, more than one interpretation is possible. Positive words alone do not establish irony.'}});
})();
