/* First-person stairwell story. Published conversation lines and save keys stay intact. */
(()=>{
'use strict';
const names=['arrival','chat','spill','sorry','thanks','goodnight'];
const panel=name=>'lt-stairs-'+name+'-v1';
const files=()=>names.map(name=>'pics/art-v2/'+panel(name)+'.webp');
function apply(conversations){
 const c=conversations?.cv0;if(!c||c.__stairwellStory)return;
 const replies=['cv0:1','cv0:3','cv0:6','cv0:9','cv0:11'];
 c.live={pics:[panel('arrival')],open:'Evening on the stairs. Your neighbour comes home with her shopping.',
  goals:[['Greet your neighbour','cv0:1'],['Answer her question','cv0:3'],['Respond to the accident','cv0:6'],['Answer her thanks','cv0:9'],['Say goodbye','cv0:11']],
  say:Object.fromEntries(replies.map(id=>[id,'What do you say?'])),
  beats:{
   'cv0:0':[[panel('arrival')],'Danutė has just reached the landing.'],
   'cv0:2':[[panel('chat')],'She pauses beside her shopping.'],
   'cv0:5':[[panel('sorry')],'She looks at the torn bag, then at you.'],
   'cv0:8':[[panel('thanks')],'The apples are back in the bag.'],
   'cv0:10':[[panel('goodnight')],'She reaches her doorway.']
  }};
 const narratives=c.lines.filter(line=>line.kind==='t');
 if(narratives[0])narratives[0].pics=[panel('spill')];
 if(narratives[1])narratives[1].pics=[panel('thanks')];
 c.__stairwellStory=true;
}
globalThis.WordamiStairwellStory=Object.freeze({apply,files});
if(typeof LANG!=='undefined'&&LANG.code==='lt'&&typeof CONV_BY!=='undefined')apply(CONV_BY);
})();
