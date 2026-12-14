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
 const luggage=by?.cv24;if(luggage?.__dialogueContext)luggage.live.replyBeats={'cv24:6':essential('luggage-offer-small-v1','Offered bag: left. Your practice bag: right.')};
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
