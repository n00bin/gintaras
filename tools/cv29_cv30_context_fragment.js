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
  homeWeekendChoice('coffee-cup-v1','Coffee','Coffee, please','70 70 380 380'),
  homeWeekendChoice('tea-cake-v1','Tea and cake','Tea and cake','0 0 512 512')
 ]}});
 const lake=by?.cv29;if(lake?.__dialogueContext){
  lake.live.retainRoleCue=true;lake.live.minCueSize=112;
  lake.live.replyBeats={
   'cv29:1':homeWeekendBeat('lake-rain-decline-v1','Rainy lake plan · respond to the weather'),
   'cv29:3':homeWeekendBeat('accept-not-eaten-v1','Accept the change · explain you have not eaten'),
   'cv29:5o0':homeWeekendBeat('coffee-cup-v1','Coffee choice'),
   'cv29:5o1':homeWeekendBeat('tea-cake-v1','Tea and cake choice'),
   'cv29:7':homeWeekendBeat('cold-water-going-v1','Cold water · decide whether to go'),
   'cv29:9':homeWeekendBeat('sister-joins-agree-v1','Jonas’s sister wants to join · respond'),
   'cv29:11':homeWeekendBeat('station-two-deal-bye-v1','Meeting by the station · close the conversation')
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
   homeWeekendChoice('reason-forgot-v1','Forgot','Forgot','0 0 512 512'),
   homeWeekendChoice('reason-restaurant-location-v1','Could not find it','You did not know where the restaurant was','0 0 512 512')
  ]},
  'cv30:8':{prompt:'Choose a practice answer about food.',options:[
   homeWeekendChoice('ate-already-v1','Already ate','You have already eaten','80 70 370 370'),
   homeWeekendChoice('not-eaten-yet-v1','Not eaten yet','You have not eaten yet','0 0 512 512')
  ]}
 });
 const late=by?.cv30;if(late?.__dialogueContext){
  late.live.retainRoleCue=true;late.live.minCueSize=112;
  late.live.replyBeats={
   'cv30:1':homeWeekendBeat('late-apology-clock-v1','Meeting time · apologise for arriving late'),
   'cv30:3o0':homeWeekendBeat('reason-forgot-v1','Forgot'),
   'cv30:3o0-1':homeWeekendBeat('deny-repair-location-v1','Correct the misunderstanding · explain the location problem'),
   'cv30:3o1':homeWeekendBeat('reason-restaurant-location-v1','Restaurant location · explain the problem'),
   'cv30:3o1-1':homeWeekendBeat('missed-message-v1','Rūta sent a message · say you did not see it'),
   'cv30:5':homeWeekendBeat('morning-sleep-v1','Answer about the morning'),
   'cv30:8o0':homeWeekendBeat('ate-already-v1','Already eaten'),
   'cv30:8o1':homeWeekendBeat('not-eaten-yet-v1','Not eaten yet'),
   'cv30:10':homeWeekendBeat('next-time-apology-v1','Agree about next time · apologise again')
  };
 }
}
