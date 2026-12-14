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
