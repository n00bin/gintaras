/* Corrected holiday-plan scene cues: named Jonas stays fixed; all art is actor-neutral. */
function homeHolidayApply(by){
 install(by?.cv13,'Jonas asks about your summer holiday plans.','holiday-seaside-v1',[
  ['Summer holiday','cv13:1'],['Visit friends','cv13:3'],['Stay length','cv13:5'],['Travel choice','cv13:7'],['Jonas’s invitation','cv13:9'],['Tomorrow','cv13:11'],['Close the conversation','cv13:13']
 ],{}, {}, {}, {'cv13:9':{prompt:'Choose how to respond to Jonas.',options:[
  homeWeekendChoice('invite-yes-fun-v1','Smiling pair and check mark','Accept Jonas joining the plan','0 0 512 512'),
  homeWeekendChoice('invite-think-v1','Thought bubble and calendar','Think before deciding','0 0 512 512')
 ]}});
 const holiday=by?.cv13;if(holiday?.__dialogueContext){
  holiday.live.retainRoleCue=true;holiday.live.minCueSize=112;
  holiday.live.replyBeats={
   'cv13:1':homeWeekendBeat('holiday-seaside-v1','Summer · seaside holiday'),
   'cv13:3':homeWeekendBeat('visit-friends-v1','Plan to visit friends'),
   'cv13:5':homeWeekendBeat('one-week-v1','Stay for one week'),
   'cv13:7':homeWeekendBeat('no-train-choose-bus-v1','No train · bus instead'),
   'cv13:9o0':homeWeekendBeat('invite-yes-fun-v1','Accept Jonas joining · positive response'),
   'cv13:9o1':homeWeekendBeat('invite-think-v1','Keep the invitation open · think first'),
   'cv13:11':homeWeekendBeat('tomorrow-work-v1','Tomorrow · work'),
   'cv13:13':homeWeekendBeat('good-luck-bye-v1','Wish Jonas good luck · say goodbye')
  };
 }
}
