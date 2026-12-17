/* One course path: ordinary teaching units and required all-skills units through C2. */
(()=>{
'use strict';
const studio=window.WordamiSkillsStudio,content=window.WordamiSkillsContent;
if(!COURSE_V2||!studio||!content)return;
const units=content.units||content.levels,rows=new Map(),originalSteps=[...STEPS];
const french=LANG.code==='fr';
/* (3.234) A language whose units follow the ten steps of docs/COURSE-RULES.md: each workshop follows the unit by which its words have been
   taught, at its own level (tools/place_workshops.py works these out). */
const placedAfter={"es": {"A1": "u31", "A1-shopping": "u28", "A1-home": "u59", "A1-travel": "u69", "A1-capstone": "u69", "A2": "u89", "A2-services": "u97", "A2-work": "u142", "A2-meals": "u148", "A2-capstone": "u148", "B1": "u157", "B1-appointments": "u209", "B1-community": "u228", "B1-housing": "u157", "B1-capstone": "u228", "B2": "u314", "B2-workplace": "u250", "B2-media": "u307", "B2-mobility": "u326", "B2-capstone": "u326", "C1": "u326", "C1-academic": "u326", "C1-culture": "u326", "C1-professional": "u345", "C1-capstone": "u345", "C2": "u336", "C2-science": "u354", "C2-literature": "u371", "C2-register": "u389", "C2-capstone": "u406"}}[LANG.code];
const anchors=french?['u397','u26','u39','u28','u48','u80','u74','u69']:LANG.code==='lt'?['u244','u245','u246','u247','u34','u17','u17','u18']:['u25','u16','u30','u30','u33','u13','u13','u36'];
const wanted=Object.fromEntries(['A1','A1-shopping','A1-home','A1-travel','A2','A2-services','A2-work','A2-meals'].map((id,i)=>[id,anchors[i]]));
wanted['A1-capstone']=anchors[3];wanted['A2-capstone']=anchors[7];if(french)Object.assign(wanted,{'A1-capstone':'u42','A2-capstone':'u79'});
const bandAnchors=french?{B1:'u136',B2:'u181',C1:'u252',C2:'u395'}:LANG.code==='lt'?{B1:'u95',B2:'u141',C1:'u186',C2:'u222'}:{};
const last=[...PATH].reverse().find(id=>typeof id==='string'&&UNIT_BY[id]&&!UNIT_BY[id].retire);
const groups=new Map();let position=-1;
for(const [index,unit] of units.entries()){
 let anchor=placedAfter?.[unit.id]||wanted[unit.id]||bandAnchors[unit.band||unit.id]||last,at=PATH.indexOf(anchor);if(at<0)throw Error('Missing course anchor '+anchor);
 if(!placedAfter){if(at<position){anchor=PATH[position];at=position;}position=at;}
 const id='course.'+unit.id;rows.set(id,{id,unitId:unit.id,title:unit.theme,band:unit.band||unit.id,anchor});
 if(!groups.has(anchor))groups.set(anchor,[]);groups.get(anchor).push(id);
}
for(const [anchor,ids] of [...groups].reverse()){
 const additions=[];let band=null;
 for(const id of ids){const row=rows.get(id);if(!placedAfter&&['B1','B2','C1','C2'].includes(row.band)&&row.band!==band){additions.push({part:row.band+' · Use the language',sub:'Units for reading, listening, speaking, conversation, explaining and writing'});band=row.band;}additions.push(id);}
 PATH.splice(PATH.indexOf(anchor)+1,0,...additions);
}
const order=PATH.filter(id=>typeof id==='string'&&(UNIT_BY[id]||CONV_BY[id]||rows.has(id))),signature=JSON.stringify(order);
/* Runs on your own progress at the start, and on a copy from the account before the two are put together (modern): both then
   count places on the same path. Returns whether anything changed. */
function migrate(){if(S.coursePathSignature===signature)return false;S.items=S.items||{};S.lessons=S.lessons||{};
 const previous=Array.isArray(S.coursePathOrder)?S.coursePathOrder:originalSteps,index=S.placedTo||0,skip=S.placedSkip||[];
 // Preserve only access that the prior order actually allowed. Access is not completion or earned credit.
 const oldPlaced=id=>{const k=previous.indexOf(id);return k>=0&&index>k||skip.includes(id);},oldDone=id=>{
  const row=rows.get(id);if(oldPlaced(id))return true;if(row)return studio.progress(row.unitId)?.complete===true;
  const unit=UNIT_BY[id],conversation=CONV_BY[id];if(!unit&&!conversation)return false;
  const skills=!unit||!window.WordamiUnitSkills||WordamiUnitSkills.done(id);
  /* a lesson that came in from another unit was not part of it then */return conversation?convDone(id):skills&&unit.lessons.every(l=>l.speak||crowns(l.id)>=1||typeof RESHAPE!=='undefined'&&!!RESHAPE[id]&&!l.id.startsWith(id))&&finOk(unit);
 };
 const oldStarted=id=>{const row=rows.get(id);return row?studio.started(row.unitId):CONV_BY[id]?!!(S.convs||{})[id]:!!UNIT_BY[id]?.lessons.some(l=>crowns(l.id)>0);};
 const oldAccess=id=>{
  const conversation=CONV_BY[id];if(conversation?.after){const lesson=LESSON_BY[conversation.after];return !lesson||crowns(lesson.id)>=1||!!(S.convs||{})[id]||oldPlaced(lesson.unit.id);}
  const k=previous.indexOf(id);return k===0||k>0&&(oldDone(previous[k-1])||oldStarted(id));
 };
 const known=new Set(order),retained=(S.coursePathAccess||[]).filter(id=>known.has(id));
 for(const id of previous)if(known.has(id)&&oldAccess(id))retained.push(id);
 S.coursePathAccess=[...new Set(retained)];
 /* Where the placement check put you, on the new order: what you skipped stays skipped wherever it sits now (placedSkip), and you start
    at the first step you have not skipped. A unit new to the course is skipped when it sits before your old start; a unit made by
    regrouping older lessons is skipped only when every lesson in it was. */
 if(index>0||skip.length){const zone=new Set(previous.filter(oldPlaced)),start=previous[index],at=start&&known.has(start)?order.indexOf(start):index>=previous.length?order.length:index,regrouped=typeof RESHAPE==='undefined'?{}:RESHAPE;
  for(const [k,id] of order.entries())if(!previous.includes(id)&&!zone.has(id)&&(UNIT_BY[id]&&regrouped[id]?UNIT_BY[id].lessons.every(l=>l.speak||crowns(l.id)>=1):k<at))zone.add(id);
  let k=0;while(k<order.length&&zone.has(order[k]))k++;S.placedTo=k;S.placedSkip=order.slice(k).filter(id=>zone.has(id));if(!S.placedSkip.length)delete S.placedSkip;}
 S.coursePathSignature=signature;S.coursePathOrder=order;return true;
}
if(migrate())save();
STEPS.splice(0,STEPS.length,...order);
function modern(copy){if(!copy||typeof copy!=='object'||copy.coursePathSignature===signature)return copy;const mine=S;S=copy;try{migrate();}finally{S=mine;}return copy;}
/* A learner who finished an A1 skill unit before its get-ready unit existed isn't sent back: the unit counts as done
   and its cards simply come round in review. */
if(LANG.code==='lt'){let credited=false;for(const [prep,unitId] of [['u244','A1'],['u245','A1-shopping'],['u246','A1-home'],['u247','A1-travel']]){
 const u=UNIT_BY[prep];if(!u||studio.progress(unitId)?.complete!==true||u.lessons.every(l=>(S.lessons[l.id]||0)>=1))continue;creditUnit(prep,{});credited=true;}
 if(credited)save();}
function status(id){const row=rows.get(id);return row?studio.progress(row.unitId):null;}
function renderUnit(id,parent){
 const row=rows.get(id),done=status(id)?.complete===true,open=studio.isOpen(row.unitId),section=document.createElement('section');
 section.id='unit-'+id.replaceAll('.','-');section.className='unit'+(open?'':' locked')+(done?' done':'');section.dataset.curriculumUnit=row.unitId;section.dataset.required='true';
 const head=document.createElement('div');head.className='unit-head';const text=document.createElement('div'),label=document.createElement('span');label.className='eyebrow';label.textContent=row.band+' · Put it to use';
 const title=document.createElement('h2');title.textContent=row.title;const description=document.createElement('span');description.className='sub';description.textContent=done?'Everything in this unit is done':status(id)?.speakingLater?'Done, with speaking saved for later':open?placed(id)?'You skipped past this one. Open it any time.':'New words, then reading, listening, speaking and writing. The next unit is open either way.':'Finish the unit before this one to open it';text.append(label,title,description);head.append(text);section.append(head);
 const button=document.createElement('button');button.type='button';button.className='lesson-row'+(done?' did':'');button.textContent=done?'Review this unit':status(id)?.speakingLater?'Do the speaking':open?'Open this unit':'Finish the unit before this one';button.disabled=!open;button.onclick=()=>studio.openUnit(row.unitId);section.append(button);parent.append(section);
}
window.WordamiCoursePath=Object.freeze({modern,speakingLater:id=>status(id)?.speakingLater===true,isUnit:id=>rows.has(id),done:id=>status(id)?.complete===true,started:id=>{const row=rows.get(id);return !!row&&studio.started(row.unitId);},title:id=>rows.get(id)?.title,canEnter:unitId=>stepUnlocked('course.'+unitId),renderUnit,units:()=>[...rows.values()].map(row=>({...row}))});
function refreshPath(){renderTree();renderBite();renderCatchUp();}
window.addEventListener('wordami:curriculum-progress',refreshPath);
window.addEventListener('wordami:practice-extensions-ready',refreshPath);
window.addEventListener('wordami:practice',()=>{renderBite();renderCatchUp();});
placeRepair();
refreshPath();
})();
