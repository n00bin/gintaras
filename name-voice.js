/* (3.228) The voices say your name. The course recordings leave a name out ("Mano vardas."), because they are made once for
   everyone. If you say yes in About me, the lines with your name are recorded with it, in the same voices: the server puts the
   name into the course's own sentence and has Google read it. A recording belongs to the sentence, not to a person, so everyone
   called Greg shares one and it is made only once. It is then kept on this device, so it also plays offline.
   Until a line is there (or if you say no), the recording without the name plays, as before. */
(()=>{'use strict';
const LINES={"lt":{"u1c-2:3":["Mano vardas {nom}.",["ona","leonas","orus","despina"]],"u1d-1:0":["Aš esu {nom}.",["ona","leonas","orus","despina"]],"cv1:5":["Mano vardas {nom}.",["orus","despina"]],"cv1:6":["Malonu susipažinti, {voc}!",["kore"]],"cv1:22":["Ačiū! Viso gero, {voc}!",["kore"]],"cv16:0":["Labas, {voc}! Kaip sekasi?",["kore"]],"cv16:24":["Iki, {voc}! Sėkmės!",["kore"]],"cv17:0":["Labas! Aš esu Laura. Tu esi {nom}?",["laomedeia"]],"cv17:1":["Taip, aš esu {nom}.",["orus","despina"]],"cv18:9":["Labas, {voc}!",["puck"]],"cv2:1":["Labas! Mano vardas {nom}.",["orus","despina"]],"cv22:0":["Laba diena, {voc}! Prašau, prašau!",["kore"]],"cv22:13":["{voc}, ar tu valgai mėsą?",["alnilam"]],"cv22:24":["Ačiū, {voc}! Labai malonu.",["kore"]],"cv22:26":["Iki pasimatymo, {voc}! Sėkmės!",["alnilam"]],"cv24:12":["Mano vardas {nom}.",["orus","despina"]],"cv28:11":["Labai ačiū, {voc}!",["puck"]],"cv8:3":["Mano vardas {nom}.",["orus","despina"]],"cv8:4":["Taip, {voc}. Dviem naktims?",["charon"]],"cv10:3":["Sveikas, {voc}! Kaip sekasi?",["puck"],"Sveika, {voc}! Kaip sekasi?"],"cv10:10":["{voc}, ar tau patinka Vilnius?",["puck"]],"cv15:1":["Tikrai? Kaip tu manai, {voc}?",["kore"]],"cv15:2o0-2":["Aš sutinku su {ins}!",["kore"]],"cv15:2o1-0":["Ačiū, {voc}!",["puck"]],"me1:name":["Mano vardas {nom}.",["ona","leonas","orus","despina"]]},"es":{"u1c-2:4":["Me llamo {nom}.",["ona","leonas","orus","despina"]],"cv1:5":["Me llamo {nom}.",["orus","despina"]],"cv1:6":["¡Mucho gusto, {nom}!",["kore"]],"cv1:22":["¡Gracias! ¡Adiós, {nom}!",["kore"]],"cv16:0":["¡Hola, {nom}! ¿Qué onda?",["kore"]],"me1:name":["Me llamo {nom}.",["ona","leonas","orus","despina"]]},"fr":{"u1c-2:4":["Je m'appelle {nom}.",["ona","leonas","orus","despina"]],"cv1:5":["Je m'appelle {nom}.",["orus","despina"]],"cv1:6":["Enchantée, {nom}\u202f!",["kore"]],"cv1:20":["Je dois partir. Bonne journée, {nom}\u202f!",["kore"]],"cv16:0":["Salut, {nom}\u202f! Ça va\u202f?",["kore"]],"cv4:1":["Oui, bonsoir\u202f! Je m'appelle {nom}.",["orus","despina"]],"cv11:3":["Je m'appelle {nom}.",["orus","despina"]],"cv13:10":["Toi aussi. À bientôt, {nom}\u202f!",["kore"]],"cv24:1":["Et moi, pour la montagne. {nom}, c'est toi qui décides\u202f!",["charon"]],"cv24:4o1-0":["Tu as raison, {nom}. Et au camping, ce n'est pas cher.",["charon"]],"cv56:13":["Moi\u202f! Et portons un toast. {nom}, à toi.",["kore"]],"cv56:16":["À ton français, {nom}. Il est à toi, maintenant.",["kore"]],"me1:name":["Je m'appelle {nom}.",["ona","leonas","orus","despina"]]}};//lines
const CACHE='wordami-name-voice-v1',ready=new Map(),lengths=new Map(),asked=new Map();let running=0,job=0;
const cfg=()=>window.GINTARAS_CONFIG||{};
const base=()=>window.WORDAMI_NAME_VOICE_URL||cfg().NAME_VOICE_URL||'';
/* Latin letters only: the voices read Lithuanian, Spanish and French */
const okName=n=>/^[\p{Script=Latin}][\p{Script=Latin}' -]{0,23}$/u.test(n||'');
const on=()=>!!(typeof S!=='undefined'&&S.me&&S.me.sayName===true&&okName(S.me.name)&&base());
function text(id){const L=(LINES[LANG.code]||{})[id];if(!L||!S.me?.name)return null;const g=S.me.g==='f'?'f':'m',f=nameForms(S.me.name,g),t=g==='f'&&L[2]||L[0],kind=(t.match(/\{(nom|voc|ins)\}/)||[])[1];
 const form=kind==='nom'?f.lt||f.nom:kind==='voc'?f.voc:f.ins;return okName(form)?{sentence:t,form,voices:L[1]}:null;}
const voiceFor=(id,voice)=>{const v=(LINES[LANG.code]||{})[id]?.[1]||[];return v.includes(voice)?voice:v.length===1?v[0]:null;};
async function path(voice,t){const d=new Uint8Array(await crypto.subtle.digest('SHA-256',new TextEncoder().encode([LANG.code,voice,t.sentence,t.form].join('|'))));
 return LANG.code+'/'+voice+'/'+[...d].slice(0,16).map(x=>x.toString(16).padStart(2,'0')).join('')+'.mp3';}
const key=(id,voice)=>{const t=text(id),v=t&&voiceFor(id,voice);return v?LANG.code+'|'+v+'|'+t.sentence+'|'+t.form:null;};
/* the clip for a line if it is on this device already */
function clip(id,voice){if(!on())return null;const k=key(id,voice);return k&&ready.get(k)||null;}
const has=(id,voice)=>!!clip(id,voice);
async function keep(k,blob){if(!blob||blob.size<400)return false;const url=URL.createObjectURL(blob),sec=await new Promise(done=>{const a=document.createElement('audio');a.preload='metadata';a.onloadedmetadata=()=>done(a.duration);a.onerror=()=>done(0);setTimeout(()=>done(0),4000);a.src=url;});
 if(!(sec>.3&&sec<20)){URL.revokeObjectURL(url);return false;}lengths.set(k,sec);ready.set(k,url);return true;}
const length=(id,voice)=>has(id,voice)?lengths.get(key(id,voice)):0;
/* from this device, else the shared store, else asks the server to make it (once for everyone) */
async function get(id,voice){if(!on())return false;const t=text(id),v=t&&voiceFor(id,voice);if(!v)return false;const k=key(id,voice);if(ready.has(k))return true;if(asked.has(k))return asked.get(k);
 const go=(async()=>{try{const p=await path(v,t),home=new URL('name-voice/'+p,location.origin+location.pathname).href,store='caches'in window?await caches.open(CACHE).catch(()=>null):null;
   const own=store&&await store.match(home);if(own)return keep(k,await own.blob());
   if(navigator.onLine===false)return false;
   let r=await fetch(base()+'/storage/v1/object/public/name-voice/'+p).catch(()=>null);
   if(!r||!r.ok){r=await fetch(base()+'/functions/v1/wordami-name-voice',{method:'POST',headers:{'content-type':'application/json',apikey:cfg().SUPABASE_ANON_KEY||''},body:JSON.stringify({lang:LANG.code,line:id,g:S.me.g==='f'?'f':'m',voice:v,form:t.form})}).catch(()=>null);}
   if(!r||!r.ok)return false;const b=await r.blob();if(!/audio/.test(b.type||r.headers.get('content-type')||''))return false;
   if(store)await store.put(home,new Response(b,{headers:{'content-type':'audio/mpeg'}})).catch(()=>{});
   return keep(k,b);}catch(e){return false;}})();
 asked.set(k,go);const ok=await go;asked.delete(k);return ok;}
/* quietly fetches your lines in this language, the ones you meet first first; two at a time */
async function prepare(){if(!on())return 0;const my=++job,all=[],me=myVoice();for(const id of Object.keys(LINES[LANG.code]||{})){const vs=LINES[LANG.code][id][1],want=vs.length===1?vs:/^cv/.test(id)?[me]:[S.voice||'ona'];want.forEach(v=>all.push([id,v]));}
 const first=x=>x[0][0]==='u'?0:1;all.sort((a,b)=>first(a)-first(b));let n=0,fail=0;running++;
 const run=async()=>{while(all.length&&my===job&&fail<3){const [id,v]=all.shift();if(await get(id,v))n++;else fail++;}};await Promise.all([run(),run()]);running--;return n;}
/* No, or another name: forget what was saved on this device */
async function clear(){job++;ready.forEach(u=>URL.revokeObjectURL(u));ready.clear();try{await caches.delete(CACHE);}catch(e){}}
const start=()=>{if(on())setTimeout(prepare,2500);};if(window.gintarasReady)start();else window.addEventListener('gintaras:ready',start);
window.addEventListener('online',start);
window.WordamiNameVoice=Object.freeze({LINES,on,okName,text,clip,has,length,get,prepare,clear,available:()=>!!base(),busy:()=>running>0});
})();
