/* Authored changed-context grammar practice. Existing course text and signatures stay separate. */
(()=>{
'use strict';if(LANG.code!=='lt')return;
const cue=(kind,extra={})=>({kind,...extra});
const interpret=(id,cardId,scene)=>({id,cardId,scene});
const write=(id,group,prompt,scene,accept,why)=>({id,group,prompt,scene,accept,why});
const call=(person,action='come')=>cue('call',{person,action});
const missing=object=>cue('missing',{object});
const place=where=>cue('place',{where});
const move=(direction,vehicle=false)=>cue('move',{direction,vehicle});
const building=(object,finished)=>cue('building',{object,finished});
const units=[
 {id:'u60',version:1,title:'Call someone, explain what is missing and say where',rule:'The ending changes with the job a word does. Use the calling form for the person you address, a missing-thing pattern, and the learned location forms.',models:['u60a-1:0','u60a-1:1','u60a-1:3','u60b-1:0','u60b-1:1','u60b-1:2','u60c-1:0','u60c-1:2'],
  interpret:[interpret('jonas','u60a-1:0',call('Jonas')),interpret('petras','u60a-1:1',call('Petras','hear')),interpret('time','u60b-1:0',missing('time')),interpret('money','u60b-1:1',missing('money'))],
  produce:[
   write('call-petras','call','Call the person over.',call('Petras'),['Petrai, ateik čia!','Petrai, ateik!'],'Call Petras with Petrai. Use the come-here pattern from the Jonas example.'),
   write('call-dad','call','Call this family member over.',call('tėtis'),['Tėti, ateik čia!','Tėti, ateik!'],'Tėti is the calling form for Dad. The rest of the come-here pattern stays the same.'),
   write('look-jonas','call','Get the person to look.',call('Jonas','look'),['Jonai, žiūrėk!'],'Use Jonai when addressing Jonas, with the look pattern learned with Tėti.'),
   write('no-money','missing','Tell someone what is unavailable.',missing('money'),['Nėra pinigų.','Neturiu pinigų.'],'Pinigų is the learned money form in the absence pattern.'),
   write('no-tea','missing','Tell someone what is unavailable.',missing('tea'),['Nėra arbatos.','Neturiu arbatos.'],'Use the learned arbatos form with the absence pattern; do not copy the whole cup-of-tea phrase.'),
   write('no-time','missing','Explain what you do not have.',missing('time'),['Neturiu laiko.','Nėra laiko.'],'Combine Neturiu with the learned laiko form.'),
   write('play-city','place','Tell someone where the children are playing.',place('city'),['Vaikai žaidžia mieste.'],'Mieste is the learned city location form. Keep the children-playing meaning.'),
   write('play-big-yard','place','Tell someone where the children are playing.',place('big-yard'),['Vaikai žaidžia dideliame kieme.'],'Keep dideliame next to kieme; both are learned location forms.'),
   write('live-city','place','Say where you live.',place('live-city'),['Gyvenu mieste.','Aš gyvenu mieste.'],'Use the city location form mieste with the learned first-person Gyvenu pattern.')
  ],spoken:[{cardId:'u60a-1:0',scene:call('Jonas'),prompt:'Call Jonas over.'},{cardId:'u60a-1:1',scene:call('Petras','hear'),prompt:'Address Petras and check whether he hears you.'},{cardId:'u60a-1:3',scene:call('tėtis','look'),prompt:'Ask Dad to look.'}]},
 {id:'u63',version:1,title:'Use prefixes to describe a changed route',rule:'Watch where the route starts and ends. Keep going in, going out and going past distinct; a car uses the learned driving form.',models:['u63a-1:0','u63a-1:1','u63a-1:3','u63b-1:0','u63b-1:1','u63b-1:3','u3c-1:0'],
  interpret:[interpret('walk-in','u63a-1:0',move('in')),interpret('walk-out','u63a-1:1',move('out')),interpret('drive-in','u63b-1:0',move('in',true)),interpret('drive-past','u63b-1:3',move('past',true))],
  produce:[
   write('want-in','walk','Say which movement you want to make.',move('in'),['Noriu įeiti.','Aš noriu įeiti.'],'Combine the familiar Noriu pattern with įeiti for going in.'),
   write('want-out','walk','Say which movement you want to make.',move('out'),['Noriu išeiti.','Aš noriu išeiti.'],'Use išeiti when the route goes out of the building.'),
   write('want-past','walk','Say which movement you want to make.',move('past'),['Noriu praeiti.','Aš noriu praeiti.'],'Use praeiti for going past, without entering.'),
   write('drive-in','drive','Say what you want to do with the car.',move('in',true),['Noriu įvažiuoti.','Aš noriu įvažiuoti.'],'The car goes in: use įvažiuoti.'),
   write('drive-away','drive','Say what you want to do with the car.',move('out',true),['Noriu išvažiuoti.','Aš noriu išvažiuoti.'],'The route leaves the building: use išvažiuoti.'),
   write('drive-past','drive','Say what you want to do with the car.',move('past',true),['Noriu pravažiuoti.','Aš noriu pravažiuoti.'],'Use the driving-past form pravažiuoti.'),
   write('name-in','movement','Name the movement shown.',move('in'),['įeiti'],'The arrow ends inside the building.'),
   write('name-out','movement','Name the movement shown.',move('out'),['išeiti'],'The arrow starts inside and ends outside.'),
   write('name-past','movement','Name the movement shown.',move('past'),['praeiti'],'The route goes past the building without entering.')
  ],spoken:[{cardId:'u63b-1:0',scene:move('in',true),prompt:'Name the car movement.'},{cardId:'u63a-1:1',scene:move('out'),prompt:'Name the walking movement.'},{cardId:'u63b-1:3',scene:move('past',true),prompt:'Name the car movement.'}]},
 {id:'u96',version:1,title:'Describe a result or work still in progress',rule:'Keep work in progress distinct from a finished result. Reuse the learned forms with a different compatible building noun.',models:['u96a-1:0','u96a-1:1','u96a-1:2','u96a-1:3','u96b-1:3','u96b-1:4'],
  interpret:[interpret('house-progress','u96a-1:2',building('house',false)),interpret('bridge-finished','u96a-1:3',building('bridge',true)),interpret('book-progress','u96a-1:0',building('book',false)),interpret('book-finished','u96a-1:1',building('book',true))],
  produce:[
   write('house-finished','result','Describe the building and its state.',building('house',true),['pastatytas namas'],'Use the learned finished-building form pastatytas with namas.'),
   write('bridge-finished','result','Describe the building and its state.',building('bridge',true),['pastatytas tiltas'],'Keep the completed result: pastatytas tiltas.'),
   write('bridge-progress','progress','Describe the building and its state.',building('bridge',false),['statomas tiltas'],'Reuse statomas with the compatible masculine noun tiltas. It is still being built.'),
   write('house-progress','progress','Describe the building and its state.',building('house',false),['statomas namas'],'Statomas describes work still in progress.'),
   write('book-done','reading','Describe the book and its state.',building('book',true),['perskaityta knyga'],'Perskaityta agrees with knyga and describes a finished reading result.'),
   write('book-progress','reading','Describe the book and its state.',building('book',false),['skaitoma knyga'],'Skaitoma agrees with knyga and describes reading in progress.')
  ],spoken:[{cardId:'u96a-1:2',scene:building('house',false),prompt:'Describe the house and its state.'},{cardId:'u96a-1:3',scene:building('bridge',true),prompt:'Describe the bridge and its state.'},{cardId:'u96a-1:1',scene:building('book',true),prompt:'Describe the book and its state.'}]}
];
window.WordamiPatternApplicationContent=Object.freeze({version:1,language:LANG.code,units,scope:'Extra controlled practice; no new CEFR award, course gate or word-review schedule.',languageReview:'pending'});
})();
