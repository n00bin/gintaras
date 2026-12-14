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
  homeWeekendChoice('tea-accept-cold-v6','Tea, please','Tea','120 220 150 145'),homeWeekendChoice('coffee-request-v6','Coffee, please','Coffee','285 230 135 130')
 ]},'cv27:14':{prompt:'Choose how you feel in this practice.',options:[
  homeWeekendChoice('tired-happy-choice-v6','Tired','Tired','70 205 125 125'),homeWeekendChoice('tired-happy-choice-v6','Happy','Happy','315 205 125 125')
 ]}});
 const home=by?.cv27;if(home?.__dialogueContext){
  home.live.retainRoleCue=true;home.live.minCueSize=112;
  home.live.replyBeats={
   'cv27:1':homeWeekendBeat('rain-cold-v6','Weather · rain and cold'),
   'cv27:3':homeWeekendBeat('flat-compliment-v6','Thank Laura · compliment her flat'),
   'cv27:5':homeWeekendBeat('bathroom-question-v6','Bathroom location unknown'),
   'cv27:8o0':homeWeekendBeat('tea-accept-cold-v6','Tea · guest is cold'),
   'cv27:8o1':homeWeekendBeat('coffee-request-v6','Coffee'),
   'cv27:10':homeWeekendBeat('close-window-v6','Agree · request the window closed'),
   'cv27:12':homeWeekendBeat('light-switch-v6','Dark room · light switch'),
   'cv27:14o0':homeWeekendBeat('tired-happy-choice-v6','Tired or happy'),
   'cv27:14o1':homeWeekendBeat('tired-happy-choice-v6','Tired or happy'),
   'cv27:16':homeWeekendBeat('hospitality-close-v6','Close Laura’s visit'),
   'cv27:18':homeWeekendBeat('hospitality-close-v6','Close Laura’s visit')
  };
 }

 install(by?.cv7,'A Friday conversation with Rūta turns to weekend interests and a Saturday concert.','weekend-question-v6',[
  ['Weekend','cv7:1'],['Basketball','cv7:3'],['Free time','cv7:5'],['Music','cv7:9'],['Close','cv7:11']
 ],{}, {}, {}, {'cv7:3':{prompt:'Basketball',options:[
  homeWeekendChoice('basketball-like-v6','Like basketball','Basketball preference','100 180 285 190'),homeWeekendChoice('basketball-dislike-v6','Dislike basketball','Basketball preference','100 180 285 190')
 ]},'cv7:5':{prompt:'Choose an activity.',options:[
  homeWeekendChoice('hobby-options-v6','Read','Read','35 210 135 120'),homeWeekendChoice('hobby-options-v6','Travel','Travel','180 205 145 130'),homeWeekendChoice('hobby-options-v6','Cook','Cook','325 220 155 140')
 ]}});
 const weekend=by?.cv7;if(weekend?.__dialogueContext){
  weekend.live.retainRoleCue=true;weekend.live.minCueSize=112;
  weekend.live.replyBeats={
   'cv7:1':homeWeekendBeat('weekend-question-v6','Weekend plans'),
   'cv7:3o0':homeWeekendBeat('basketball-like-v6','Basketball preference'),
   'cv7:3o1':homeWeekendBeat('basketball-dislike-v6','Basketball preference'),
   'cv7:5o0':homeWeekendBeat('hobby-options-v6','Weekend activity'),
   'cv7:5o1':homeWeekendBeat('hobby-options-v6','Weekend activity'),
   'cv7:5o2':homeWeekendBeat('hobby-options-v6','Weekend activity'),
   'cv7:7':homeWeekendBeat('music-listen-v6','Music · listening'),
   'cv7:9':homeWeekendBeat('music-like-v6','Music · reaction'),
   'cv7:11':homeWeekendBeat('weekend-question-v6','Thank Rūta · say goodbye')
  };
 }

 install(by?.cv6,'Rūta invites you to a Saturday cinema plan. The café is the meeting point.','cinema-invite-v6',[
  ['Weekend','cv6:1'],['Invitation','cv6:3'],['Choose a time','cv6:5'],['Meeting point','cv6:6'],['Saturday','cv6:11']
 ],{}, {}, {}, {'cv6:5':{prompt:'Choose a time to suggest.',options:[
  homeWeekendChoice('time-offer-v6','Seven','7:00','90 190 165 170'),homeWeekendChoice('time-offer-v6','Eight','8:00','282 190 165 170')
 ]}});
 const cinemaPlan=by?.cv6;if(cinemaPlan?.__dialogueContext){
  cinemaPlan.live.retainRoleCue=true;cinemaPlan.live.minCueSize=112;
  cinemaPlan.live.replyBeats={
   'cv6:1':homeWeekendBeat('weekend-question-v6','Weekend plans'),
   'cv6:3':homeWeekendBeat('cinema-invite-v6','Saturday · cinema invitation'),
   'cv6:5o0':homeWeekendBeat('time-offer-v6','Meeting time proposal'),
   'cv6:5o1':homeWeekendBeat('time-offer-v6','Meeting time proposal'),
   'cv6:5o1-1':homeWeekendBeat('cinema-invite-v6','Meeting time · respond'),
   'cv6:6':homeWeekendBeat('cafe-meeting-v6','Meeting point · cinema destination'),
   'cv6:8':homeWeekendBeat('cinema-goodbye-v6','Saturday cinema plan'),
   'cv6:11':homeWeekendBeat('saturday-late-message-v6','Apologise · running late · 6:55 p.m.')
  };
  cinemaPlan.live.storyReplyBeats={'cv6:5o1-1':homeWeekendBeat(['counter-time-v6','accept-seven-v6'],'Counterproposal · respond')};
 }
}
