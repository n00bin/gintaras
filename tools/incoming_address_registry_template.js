/* Finite paired incoming text/audio. Original packs, named speakers and progress stay intact. */
(()=>{'use strict';
const patches=Object.freeze(__PATCHES__.map(Object.freeze));
const originals=new WeakMap();
function profile(by,g){const gender=g==='f'?'f':'m';
 for(const p of patches){const c=by?.[p.owner],line=c?.all.find(l=>l.id===p.sourceId);if(!line)continue;
  const who=c.cast[line.who],voice=who&&(CAST_GV[who.name]||who.voice);
  if(!who||who.name!==p.speaker||voice!==p.voice)throw Error('Paired incoming recording does not match its named speaker.');
  if(!originals.has(line)){if(line.lt!==p.original)throw Error('Paired incoming text no longer matches its reviewed source.');originals.set(line,{lt:line.lt,au:line.au,ht:line.ht});}
  const old=originals.get(line);
  if(gender===p.gender){line.lt=p.text;line.au=p.id;line.ht=p.text;}
  else{line.lt=old.lt;line.au=old.au;line.ht=old.ht;}
 }
}
function url(voice,unit){return patches.find(p=>p.voice===voice&&p.unit===unit)?.file||null;}
const files=()=>[...new Set(patches.map(p=>p.file))];
globalThis.WordamiDialogueAudio=Object.freeze({profile,url,files});
if(typeof LANG!=='undefined'&&LANG.code==='lt'){
 const used=new Set();
 for(const p of patches){const key=p.voice+'|'+p.unit;
  if(used.has(key)||!SMAP[p.voice]||SMAP[p.voice][p.unit])throw Error('Paired incoming audio unit conflicts with an existing recording.');
  used.add(key);SMAP[p.voice][p.unit]={[p.id]:[0,p.duration]};
 }
}
})();
