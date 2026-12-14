/* First-person Rūta river story: stable published dialogue and branches remain intact. */
(()=>{
'use strict';
const names=['arrival','chat','invitation','clarify','walk','river','goodbye'];
const panel=name=>'lt-river-'+name+'-v1';
const files=()=>names.map(name=>'pics/art-v2/'+panel(name)+'.webp');
function moodFace(kind){
 const mouths={good:'M27 42 Q40 60 53 42',okay:'M30 46 Q40 53 50 46',mixed:'M30 48 H50'};
 return '<svg viewBox="0 0 80 80" aria-hidden="true" focusable="false"><circle cx="40" cy="40" r="34" fill="#ffb900" stroke="#14264e" stroke-width="3"/><circle cx="28" cy="32" r="3" fill="#14264e"/><circle cx="52" cy="32" r="3" fill="#14264e"/><path d="'+mouths[kind]+'" fill="none" stroke="#14264e" stroke-width="4" stroke-linecap="round"/></svg>';
}
function apply(conversations){
 const c=conversations?.cv16;if(!c||c.__riverStory)return;
 const replies=c.all.filter(line=>line.kind==='m').map(line=>line.id);
 const beat=(name,caption)=>[[panel(name)],caption];
 c.live={pics:[panel('arrival')],open:'The next day, beside the river. Rūta recognises you.',
  goals:[['Meet Rūta again','cv16:3'],['Repair a misunderstanding','cv16:11'],['Join the walk','cv16:13'],['Learn a word from the scene','cv16:19'],['Close the conversation','cv16:25']],
  say:Object.fromEntries(replies.map(id=>[id,'What do you say?'])),
  /* These authored alternatives meet the turn's intent; the longer model is one example. */
  acceptedReplies:{'cv16:3':['Aš mokausi.'],'cv16:7':['Aš nelabai suprantu.'],'cv16:13':['Taip, gerai.'],'cv16:19':['Ačiū!'],'cv16:21':['Ačiū!'],'cv16:25':['Iki!']},
  replyMeanings:{'cv16:3':"I'm learning.",'cv16:7':"I don't quite understand.",'cv16:13':'Yes, OK.','cv16:19':'Thank you!','cv16:21':'Thank you!','cv16:25':'Bye!'},
  choiceVisuals:{'cv16:1':{prompt:'How do you feel? Answer and ask back.',options:[{label:'Feeling good',html:moodFace('good')},{label:'Feeling okay',html:moodFace('okay')},{label:'Feeling so-so',html:moodFace('mixed')}]}},
  beats:{
   'cv16:0':beat('arrival','Rūta has just reached the bench.'),
   'cv16:1o0-0':beat('chat','She settles beside the bench.'),
   'cv16:1o1-0':beat('chat','She settles beside the bench.'),
   'cv16:1o2-0':beat('chat','She settles beside the bench.'),
   'cv16:2':beat('chat','The open book rests beside you.'),
   'cv16:4':beat('chat','She looks at the book, then at you.'),
   'cv16:6':beat('invitation','She gestures along the path.'),
   'cv16:8':beat('clarify','She pauses and turns back to you.'),
   'cv16:10':beat('clarify','She repeats the phrase.'),
   'cv16:12':beat('walk','She takes a few steps.'),
   'cv16:16':beat('river','She points to the water.'),
   'cv16:18':beat('river','She points to the same place.'),
   'cv16:20':beat('river','She smiles at you.'),
   'cv16:22':beat('river','You pause beside the water.'),
   'cv16:24':beat('goodbye','She turns to leave.')
  }};
 const walk=c.lines.find(line=>line.kind==='t');if(walk)walk.pics=[panel('river')];
 c.__riverStory=true;
}
globalThis.WordamiRiverStory=Object.freeze({apply,files});
if(typeof LANG!=='undefined'&&LANG.code==='lt'&&typeof CONV_BY!=='undefined')apply(CONV_BY);
})();
