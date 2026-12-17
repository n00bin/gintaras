/* One course path: ordinary teaching units and required all-skills units through C2. */
(()=>{
'use strict';
const studio=window.WordamiSkillsStudio,content=window.WordamiSkillsContent;
if(!COURSE_V2||!studio||!content)return;
const units=content.units||content.levels,rows=new Map(),originalSteps=[...STEPS];
const french=LANG.code==='fr';
/* (3.234) A language whose units follow the ten steps of docs/COURSE-RULES.md: each workshop follows the unit by which its words have been
   taught, at its own level (tools/place_workshops.py works these out). */
const placedAfter={"es": {"A1": "u31", "A1-shopping": "u28", "A1-home": "u904", "A1-travel": "u903", "A1-capstone": "u36", "A2": "u905", "A2-services": "u906", "A2-work": "u907", "A2-meals": "u908", "A2-capstone": "u96", "B1": "u909", "B1-housing": "u910", "B1-appointments": "u911", "B1-community": "u912", "B1-capstone": "u148", "B2-workplace": "u913", "B2-media": "u914", "B2": "u915", "B2-mobility": "u916", "B2-capstone": "u231", "C1": "u917", "C1-academic": "u918", "C1-culture": "u284", "C2": "u323", "C1-professional": "u301", "C1-capstone": "u319", "C2-science": "u344", "C2-literature": "u365", "C2-register": "u386", "C2-capstone": "u406"}, "fr": {"A1": "u19", "A1-shopping": "u904", "A1-home": "u903", "A1-travel": "u902", "A1-capstone": "u36", "A2": "u50", "A2-services": "u905", "A2-meals": "u906", "B1": "u95", "A2-work": "u907", "A2-capstone": "u79", "B1-appointments": "u120", "B1-housing": "u108", "B1-community": "u132", "B1-capstone": "u136", "B2-media": "u908", "C1": "u910", "B2-mobility": "u909", "B2-workplace": "u193", "C1-culture": "u911", "C1-professional": "u289", "B2": "u188", "B2-capstone": "u181", "C1-academic": "u278", "C1-capstone": "u252", "C2": "u333", "C2-science": "u912", "C2-literature": "u341", "C2-register": "u382", "C2-capstone": "u395"}, "lt": {"A1-travel": "u19", "A1": "u244", "A1-home": "u246", "A1-shopping": "u5", "A1-capstone": "u18", "A2": "u39", "A2-services": "u47", "A2-work": "u903", "A2-meals": "u904", "A2-capstone": "u59", "B1": "u905", "B1-appointments": "u76", "B1-housing": "u82", "B1-community": "u88", "B1-capstone": "u95", "B2": "u105", "B2-media": "u123", "B2-mobility": "u132", "B2-workplace": "u906", "B2-capstone": "u141", "C1": "u150", "C1-academic": "u159", "C1-culture": "u168", "C1-professional": "u907", "C1-capstone": "u186", "C2": "u231", "C2-science": "u191", "C2-literature": "u202", "C2-register": "u212", "C2-capstone": "u222"}}[LANG.code];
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
 /* (3.235) Units added to the course behind where you already are: offered under "Earlier on the path", never put in your way. (Regrouped
    units are not new: they hold lessons that were always there.) */
 {const groups=typeof RESHAPE==='undefined'?{}:RESHAPE;let far=-1;order.forEach((id,k)=>{if(UNIT_BY[id]&&previous.includes(id)&&UNIT_BY[id].lessons.some(l=>!l.speak&&crowns(l.id)>0))far=k;});
  const behind=order.slice(0,Math.max(0,far)).filter(id=>UNIT_BY[id]&&!UNIT_BY[id].retire&&!previous.includes(id)&&!groups[id]&&!UNIT_BY[id].lessons.some(l=>crowns(l.id)>0));
  const all=[...new Set((S.courseBehind||[]).filter(id=>known.has(id)).concat(behind))];if(all.length)S.courseBehind=all;else delete S.courseBehind;}
 S.coursePathSignature=signature;S.coursePathOrder=order;return true;
}
/* (3.238) A unit made of lessons you did long ago (One to ten, and help) has a new "Speak it": someone who has already done those
   lessons, and lessons after them, isn't sent back for it. It stays open on the Learn page. */
function settleRegrouped(){if(typeof RESHAPE==='undefined')return false;let changed=false;
 Object.keys(RESHAPE).forEach(id=>{const u=UNIT_BY[id],at=order.indexOf(id);if(!u||at<0)return;const own=u.lessons.filter(l=>!l.speak),speak=u.lessons.find(l=>l.speak);
  if(!speak||crowns(speak.id)>0||!own.length||own.some(l=>l.id.startsWith(id)||!(crowns(l.id)>0)))return;
  if(order.slice(at+1).some(x=>UNIT_BY[x]&&UNIT_BY[x].lessons.some(l=>!l.speak&&crowns(l.id)>0))){S.lessons[speak.id]=1;changed=true;}});
 return changed;}
if(migrate()|settleRegrouped())save();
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
