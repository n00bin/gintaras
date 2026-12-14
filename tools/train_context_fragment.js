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
