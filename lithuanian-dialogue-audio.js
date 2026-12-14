/* Finite paired incoming text/audio. Original packs, named speakers and progress stay intact. */
(()=>{'use strict';
const patches=Object.freeze([{"owner":"cv3","sourceId":"cv3:9","speaker":"Eglė","voice":"aoede","gender":"f","original":"Ar jūs alergiškas?","text":"Ar jūs alergiška?","id":"cue3:9","unit":"cue3","file":"cue-audio/lt-egle-allergy-female-v1.mp3","duration":1.368},{"owner":"cv27","sourceId":"cv27:13","speaker":"Laura","voice":"laomedeia","gender":"f","original":"Gerai. Tu pavargęs?","text":"Gerai. Tu pavargusi?","id":"cue27:13","unit":"cue27","file":"cue-audio/lt-laura-tired-female-v1.mp3","duration":2.088},{"owner":"cv31","sourceId":"cv31:5","speaker":"Danutė","voice":"pulcherrima","gender":"f","original":"Ten, tiesiai, paskui dešinėn. Jūs turistas?","text":"Ten, tiesiai, paskui dešinėn. Jūs turistė?","id":"cue31:5","unit":"cue31","file":"cue-audio/lt-address-cv31-5-f-v1.mp3","duration":4.344},{"owner":"cv41","sourceId":"cv41:0","speaker":"Birutė","voice":"vindemiatrix","gender":"f","original":"Papasakok, kaip tu leisdavai vasaras, kai buvai mažas?","text":"Papasakok, kaip tu leisdavai vasaras, kai buvai maža?","id":"cue41:0","unit":"cue41","file":"cue-audio/lt-address-cv41-0-f-v1.mp3","duration":4.128},{"owner":"cv42","sourceId":"cv42:8","speaker":"Laura","voice":"laomedeia","gender":"f","original":"Ačiū, tu geriausias kolega!","text":"Ačiū, tu geriausia kolegė!","id":"cue42:8","unit":"cue42","file":"cue-audio/lt-address-cv42-8-f-v1.mp3","duration":2.184},{"owner":"cv46","sourceId":"cv46:4","speaker":"Antanas","voice":"schedar","gender":"m","original":"Hmm. Jūs tikrai gera nuomininkė. Bet mano išlaidos irgi išaugo.","text":"Hmm. Jūs tikrai geras nuomininkas. Bet mano išlaidos irgi išaugo.","id":"cue46:4","unit":"cue46","file":"cue-audio/lt-address-cv46-4-m-v1.mp3","duration":7.128},{"owner":"cv52","sourceId":"cv52:0","speaker":"Petras","voice":"algenib","gender":"m","original":"Atrodai pavargusi. Kas nutiko?","text":"Atrodai pavargęs. Kas nutiko?","id":"cue52:0","unit":"cue52","file":"cue-audio/lt-address-cv52-0-m-v1.mp3","duration":3.936},{"owner":"cv56","sourceId":"cv56:4","speaker":"Paulius","voice":"achird","gender":"m","original":"Gal tu ir teisi. Bet kartais jaučiuosi taip blogai.","text":"Gal tu ir teisus. Bet kartais jaučiuosi taip blogai.","id":"cue56:4","unit":"cue56","file":"cue-audio/lt-address-cv56-4-m-v1.mp3","duration":4.968},{"owner":"cv59","sourceId":"cv59:6","speaker":"Karolis","voice":"leonas","gender":"f","original":"Tu optimistas. O ką siūlai daryti?","text":"Tu optimistė. O ką siūlai daryti?","id":"cue59:6","unit":"cue59","file":"cue-audio/lt-address-cv59-6-f-v1.mp3","duration":3.816},{"owner":"cv68","sourceId":"cv68:2","speaker":"Vadovė","voice":"ona","gender":"f","original":"Nebūk naivus. Visi taip daro. Niekas netikrins.","text":"Nebūk naivi. Visi taip daro. Niekas netikrins.","id":"cue68:2","unit":"cue68","file":"cue-audio/lt-address-cv68-2-f-v1.mp3","duration":5.208},{"owner":"cv69","sourceId":"cv69:0","speaker":"Dėdė Romas","voice":"leonas","gender":"f","original":"Na, kaip sekasi mūsų teisininkui, kuris dabar kepa bandeles? Ar teismas jau nuteisė tave už blogą duoną?","text":"Na, kaip sekasi mūsų teisininkei, kuri dabar kepa bandeles? Ar teismas jau nuteisė tave už blogą duoną?","id":"cue69:0","unit":"cue69","file":"cue-audio/lt-address-cv69-0-f-v1.mp3","duration":6.816}].map(Object.freeze));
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
