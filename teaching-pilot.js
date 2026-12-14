/* Additive teaching pilot. Never calls grade(), save(), core.record() or path gates. */
(()=>{
'use strict';
const content=window.WordamiTeachingPilotContent,ui=window.WordamiPracticeUI;
if(!content||!ui||Object.values(content.cards).some(id=>!BYID[id]))return;
const {node:n,button:b,dialog}=ui,key='wordami.teaching-pilot.v1.'+LANG.code;
const times=content.times,card=kind=>BYID[content.cards[kind]],DAY=86400000;
let data={version:1,visits:[]},visit=null,serial=0,cancelPlayback=null,stream=null,recorder=null,recordTimer=null,recordURL=null,ownPlayer=null,active=false;
try{const saved=JSON.parse(localStorage.getItem(key));if(saved?.version===1&&Array.isArray(saved.visits))data.visits=saved.visits.filter(v=>v&&typeof v.id==='string'&&Number.isInteger(v.variant)&&v.variant>=0&&v.variant<3&&Number.isInteger(v.step)&&v.step>=0&&v.step<=7&&v.results&&typeof v.results==='object'&&['learn','revisit'].includes(v.mode)).slice(-12);}catch(e){}
function persist(){try{localStorage.setItem(key,JSON.stringify(data));}catch(e){feedback('This visit cannot be saved on this device. You can still practise.');}}
function result(){const phase=content.phases[visit.step][0];return visit.results[phase]||(visit.results[phase]={tries:0,hint:0,heard:false,done:false});}
function feedbackRegion(anchor){let out=dialog.querySelector('[data-tp-feedback]');if(out)return out;out=n('p',null,'tp-feedback');out.dataset.tpFeedback='';out.setAttribute('role','status');out.setAttribute('aria-live','polite');out.hidden=true;if(anchor)anchor.after(out);else dialog.append(out);return out;}
function feedback(text,reveal=true){const out=feedbackRegion();out.textContent=text;out.hidden=!text;if(text&&reveal)out.scrollIntoView({block:'nearest'});}
function plan(make){const r=result();if(!Array.isArray(r.plan)){r.plan=make();r.cursor=0;persist();}return r.plan;}
function trial(){const r=result(),index=r.cursor||0;r.trials=r.trials||{};return r.trials[index]||(r.trials[index]={tries:0,correct:false});}
function checkTrial(ok,skill,message,method){const r=result(),entry=trial();entry.tries++;entry.correct=ok;r.tries++;persist();if(!ok){feedback(message);return;}if((r.cursor||0)<r.plan.length-1){r.cursor=(r.cursor||0)+1;persist();draw();return;}complete(skill,{method,samples:r.plan.length,independent:r.hint===0&&r.plan.every((_,i)=>r.trials[i]?.correct&&r.trials[i].tries===1)});}
function target(offset=0){return times[(visit.variant+offset)%3];}
function image(name,alt='',size=112){const img=n('img');img.src='pics/art-v2/'+name+'.webp';img.alt=alt;img.width=size;img.height=size;img.addEventListener('error',()=>{img.hidden=true;const fallback=n('span',alt||'Picture unavailable','tp-image-fallback');img.after(fallback);},{once:true});return img;}
function cleanup(){serial++;if(cancelPlayback)cancelPlayback();clearTimeout(recordTimer);if(recorder&&recorder.state!=='inactive')recorder.stop();recorder=null;if(stream)stream.getTracks().forEach(t=>t.stop());stream=null;if(ownPlayer)ownPlayer.pause();ownPlayer=null;if(recordURL)URL.revokeObjectURL(recordURL);recordURL=null;}
ui.registerMediaStop(()=>{cleanup();active=false;dialog.removeAttribute('data-teaching-pilot');dialog.removeAttribute('data-tp-phase');});
dialog.addEventListener('close',()=>{cleanup();active=false;});
function play(item,voice='ona'){
 if(cancelPlayback)cancelPlayback();stopAllAudio();
 const id=item.au||item.id,unit=unitOf(id),seg=SMAP[voice]?.[unit]?.[id];
 if(!seg)return Promise.reject(Error('missing recording'));
 return new Promise((resolve,reject)=>{
  const player=new Audio(audioUrl(voice,unit));let settled=false,started=false;
  const finish=error=>{if(settled)return;settled=true;clearTimeout(timeout);player.pause();player.removeAttribute('src');player.load();if(cancelPlayback===cancel)cancelPlayback=null;error?reject(error):resolve();};
  const cancel=()=>finish(Error('cancelled'));cancelPlayback=cancel;
  const timeout=setTimeout(()=>finish(Error('timeout')),30000);
  player.addEventListener('loadedmetadata',()=>{if(settled)return;player.currentTime=seg[0];started=true;player.play().catch(()=>finish(Error('playback blocked')));},{once:true});
  player.addEventListener('timeupdate',()=>{if(started&&player.currentTime>=seg[0]+seg[1]-.035)finish();});
  player.addEventListener('ended',()=>finish(player.currentTime>=seg[0]+seg[1]-.1?null:Error('recording ended early')));
  player.addEventListener('error',()=>finish(Error('recording unavailable')));player.load();
 });
}
function listenButton(item,after,label='Listen',voice='ona'){
 const token=serial,button=b(label,async()=>{button.disabled=true;feedback('Playing…',false);try{await play(item,voice);if(token!==serial||!dialog.open)return;feedback('',false);after?.();}catch(e){if(token===serial&&e.message!=='cancelled')feedback('Audio could not play. Check your connection or device sound and try again. This listening step stays unfinished.');}finally{if(button.isConnected)button.disabled=false;}});
 button.dataset.tpPlay='';return button;
}
function scene(time,place=0,partner=0,leaving=false){
 const box=n('figure',null,'tp-scene');box.append(image(content.places[place].picture,content.places[place].description),image(time.picture,time.description),image(content.partners[partner],'The person you meet',88));
 if(leaving){const exit=n('div',null,'tp-departure');exit.setAttribute('role','img');exit.setAttribute('aria-label','The person is leaving through the door.');exit.append(image('es-door-v3','A doorway',64),n('span','→'));box.append(exit);}
 box.append(n('figcaption',content.places[place].description));dialog.append(box);return box;
}
function pictureCue(kind){
 const cue=n('div',null,'tp-picture-cue');cue.setAttribute('role','group');cue.setAttribute('aria-label','Picture cue');
 if(kind==='sequence'){cue.append(image('hello','First: someone arrives and greets you',88),n('span','→'),image('semantic-bye','Then: someone leaves and waves goodbye',88));}
 else{const time=times.find(t=>t.id===kind);cue.append(image(time?.picture||(kind==='bye'?'semantic-bye':'hello'),time?.description||(kind==='bye'?'Someone is leaving and waving goodbye':'Someone waves hello'),112));}
 return cue;
}
function showHint(item,box,options={}){
 const r=result(),out=n('div',null,'tp-help');out.hidden=true;
 const kind=options.cue||Object.keys(content.cards).find(k=>content.cards[k]===item.id)||'hello';
 const scoped=options.scope!==undefined;if(scoped)r.turnHints=r.turnHints||{};
 let level=scoped?(r.turnHints[options.scope]||0):r.hint;
 function render(){out.replaceChildren();out.hidden=level===0;out.removeAttribute('lang');hint.disabled=false;
  hint.textContent=['Need help?','Show a starting word','Explain in English','Show a full example','Example shown'][level];
  if(level===1){box?.classList.add('tp-emphasis');out.append(pictureCue(kind));}
  else if(level===2){out.textContent=item.lt.split(' ')[0]+' …';out.lang=LANG.code;}
  else if(level===3)out.textContent=item.en;
  else if(level===4){out.textContent=item.lt;out.lang=LANG.code;hint.disabled=true;}
 }
 const hint=b('Need help?',()=>{level=Math.min(4,level+1);r.hint=Math.max(r.hint,level);if(scoped)r.turnHints[options.scope]=level;persist();render();out.scrollIntoView({block:'nearest'});});render();dialog.append(hint,out);
}
function next(){visit.step=visit.mode==='revisit'&&visit.step===2?6:visit.step+1;persist();draw();}
function complete(skill,extra={}){if(result().done)return;Object.assign(result(),{done:true,skill,...extra});persist();dialog.querySelectorAll('[data-tp-answer]').forEach(x=>x.disabled=true);const proceed=b('Continue',next,'a1-primary');proceed.dataset.tpNext='';dialog.append(proceed);feedback('That fits.');proceed.focus();}
function answer(ok,skill,message){const r=result();if(r.done)return;r.tries++;persist();if(ok)complete(skill,{independent:r.tries===1&&r.hint===0});else feedback(message||'Look at the scene again. You can use help whenever you need it.');}
function choices(expected,skill,requiresAudio=false){
 const row=n('div',null,'tp-choices'),ordered=shuffle([...times]);
 for(const time of ordered){const choice=b('',()=>{if(requiresAudio&&!result().heard)return;answer(time.id===expected.id,skill);});choice.dataset.tpAnswer=time.id;choice.setAttribute('aria-label',time.description);choice.append(image(time.picture,time.description,96));choice.disabled=requiresAudio&&!result().heard;row.append(choice);}dialog.append(row);
}
function replyField(expected,skill,requiresAudio=false,options={}){
 const form=n('form'),field=n('input');field.type='text';field.maxLength=140;field.autocomplete='off';field.spellcheck=false;field.lang=LANG.code;field.setAttribute('aria-label','Your reply in '+LANG.en);
 const check=n('button','Check reply','a1-primary');check.type='submit';check.dataset.tpAnswer='reply';check.disabled=requiresAudio&&!result().heard;
 form.append(field,check);form.onsubmit=e=>{e.preventDefault();if(requiresAudio&&!result().heard||!field.value.trim())return;
  const accepted=expected.id==='bye'?[card('bye'),...(content.farewellAlternatives||[]).map(id=>BYID[id]).filter(Boolean)]:[card(expected.id),card('hello')];const ok=accepted.some(item=>judgeAll(field.value,answersFor(item),item.en).ok);
  if(options.submit)options.submit(ok);else answer(ok,skill,expected.id==='bye'?'The person is leaving. Look at their action and try a farewell.':'That does not fit this greeting yet. Check the scene, or use help.');};
 dialog.append(form);feedbackRegion(form);dialog.append(ui.letters(field));return field;
}
function observe(){
 dialog.append(n('p','Meet the greetings. Look at each scene and listen. You can replay before moving on.'));
 const r=result();r.models=r.models||[];
 const kinds=['hello',...times.map(t=>t.id),'bye'],ready=()=>kinds.every(k=>r.models.includes(k));
 const grid=n('div',null,'tp-models'),continueButton=b('Try understanding them',()=>{if(ready()){complete('learning',{independent:false});dialog.querySelector('[data-tp-next]').click();}},'a1-primary');continueButton.dataset.tpObserveNext='';continueButton.disabled=!ready();
 for(const kind of kinds){
  const item=card(kind),tile=n('section',null,'a1-panel'),time=times.find(t=>t.id===kind);
  tile.append(image(time?.picture||(kind==='bye'?'semantic-bye':'hello'),time?.description||(kind==='bye'?'A person leaves and waves goodbye':'A person waving hello'),96));
  const words=n('p',item.lt,'tp-target');words.lang=LANG.code;tile.append(words);
  const playButton=listenButton(item,()=>{if(!r.models.includes(kind))r.models.push(kind);persist();playButton.textContent='Listen again';continueButton.disabled=!ready();},'Listen');playButton.dataset.tpModel=kind;tile.append(playButton);
  const meaning=n('details'),summary=n('summary','English help');meaning.append(summary,n('p',item.en));tile.append(meaning);grid.append(tile);
 }dialog.append(grid,continueButton,n('p','A greeting starts the meeting. A farewell ends it. Time-specific greetings fit the light shown in the scenes.','a1-small'));
}
function listenForMeaning(){
 const r=result(),items=plan(()=>shuffle([...shuffle(times.map(t=>t.id)).slice(0,2),'bye']).map(kind=>({kind,voice:Math.random()<.5?'ona':'leonas'}))),index=r.cursor||0,item=items[index];r.heard=false;
 dialog.append(n('p','Listen, then choose the picture that matches the message.'),n('p',(index+1)+' of '+items.length+' recordings','a1-small'));
 dialog.append(listenButton(card(item.kind),()=>{r.heard=true;trial().audioCompleted=true;persist();dialog.querySelectorAll('[data-tp-answer]').forEach(x=>x.disabled=false);},'Listen to the message',item.voice));
 const row=n('div',null,'tp-choices');
 for(const kind of shuffle([...content.listeningKinds])){const button=b('',()=>{if(!r.heard||r.done)return;checkTrial(kind===item.kind,'listening','Listen again and compare the meaning with the pictures. You can ask for a picture cue.','audio-to-picture');});button.dataset.tpAnswer=kind;button.disabled=true;const time=times.find(t=>t.id===kind),description=time?.description||'Someone is leaving and waving goodbye';button.setAttribute('aria-label',description);button.append(image(time?.picture||'semantic-bye',description,88));row.append(button);}
 dialog.append(row);feedbackRegion(row);showHint(card(item.kind),null,{scope:'listen-'+index});
}
function readExchange(){
 const r=result(),items=plan(()=>shuffle([target(1).id,'bye']).map(kind=>({kind,other:shuffle(content.listeningKinds.filter(k=>k!==kind))[0],person:Math.random()<.5?0:1}))),index=r.cursor||0,item=items[index];
 dialog.append(n('p','Read both messages. Which person wrote the message that matches this picture?'),n('p',(index+1)+' of '+items.length+' message pairs','a1-small'));
 const cue=pictureCue(item.kind);dialog.append(cue);
 const messages=n('div',null,'tp-written-messages');
 for(const person of shuffle([0,1])){const message=n('section',null,'a1-panel');message.append(image(content.partners[person],'',48),n('strong',content.partnerNames[person]));const words=n('p',card(person===item.person?item.kind:item.other).lt,'tp-target');words.lang=LANG.code;message.append(words);messages.append(message);}dialog.append(messages);
 const row=n('div',null,'tp-words');for(const person of shuffle([0,1])){const button=b(content.partnerNames[person],()=>{if(r.done)return;checkTrial(person===item.person,'reading','Compare each written message with the picture, then choose its author.','written-message-to-person');});button.dataset.tpPerson=String(person);button.dataset.tpAnswer='person';row.append(button);}dialog.append(row);feedbackRegion(row);showHint(card(item.kind),cue,{scope:'read-'+index});
}
function conversation(){
 const r=result(),turn=r.turn||0,time=target(),partner=visit.variant%2,expected=turn?{id:'bye'}:time,item=card(expected.id),box=scene(time,0,partner,turn===1);
 r.heard=false;r.turnResults=r.turnResults||{};
 dialog.append(n('p','Listen and respond to this person.'),n('p',(turn+1)+' of 2 turns','a1-small'));
 dialog.append(listenButton(item,()=>{r.heard=true;persist();dialog.querySelectorAll('[data-tp-answer]').forEach(x=>x.disabled=false);},turn?'Hear their next turn':'Hear the person',partner?'leonas':'ona'));
 replyField(expected,'interaction',true,{submit(ok){
  const response=r.turnResults[turn]||(r.turnResults[turn]={tries:0,correct:false});response.tries++;r.tries++;response.correct=ok;persist();
  if(!ok){feedback(turn?'The meeting is ending. Look at the doorway cue and try a farewell.':'Check the scene and respond to the greeting.');return;}
  if(turn===0){r.turn=1;persist();draw();return;}
  complete('interaction',{method:'supported-scene-exchange',independent:r.hint===0&&[0,1].every(k=>r.turnResults[k]?.correct&&r.turnResults[k].tries===1)});
 }});showHint(item,box,{scope:turn});
}
function changedMessage(){
 const r=result(),items=plan(()=>{const greeting=shuffle(times.map(t=>t.id))[0],extra=Math.random()<.5?'bye':shuffle(times.map(t=>t.id))[0];return shuffle([greeting,'bye',extra]).map(kind=>({kind,person:Math.random()<.5?0:1}));}),index=r.cursor||0,item=items[index];r.heard=false;
 // Neutral scene: it does not reveal whether the next message greets or leaves.
 const box=n('figure',null,'tp-scene');box.append(image('station','At a station'),image(content.partners[item.person],'The person speaking',88),n('figcaption','At a station'));dialog.append(box,n('p','Listen to this person, then write an appropriate reply.'),n('p',(index+1)+' of '+items.length+' short encounters','a1-small'));
 dialog.append(listenButton(card(item.kind),()=>{r.heard=true;trial().audioCompleted=true;persist();dialog.querySelectorAll('[data-tp-answer]').forEach(x=>x.disabled=false);},'Hear the person',item.person?'leonas':'ona'));
 replyField({id:item.kind},'writing',true,{submit(ok){checkTrial(ok,'writing','Replay the message and decide how to respond. A greeting and a farewell do different jobs.','heard-message-to-written-reply');}});showHint(card(item.kind),box,{scope:'transfer-'+index});
}
function build(){
 const time=target(2),item=card(time.id),box=scene(time,0,0);dialog.append(n('p','Put together a greeting for this scene.'));
 const selected=[],line=n('p',null,'tp-target'),wordRow=n('div',null,'tp-words'),check=b('Check greeting',()=>answer(norm(selected.join(' '))===norm(item.lt),'guided writing'));
 check.dataset.tpAnswer='build';check.disabled=true;line.lang=LANG.code;
 const words=[...new Set(times.flatMap(t=>card(t.id).lt.split(' ')))];
 for(const word of shuffle(words)){const token=b(word,()=>{selected.push(word);line.textContent=selected.join(' ');check.disabled=false;});token.dataset.tpWord=word;token.lang=LANG.code;wordRow.append(token);}
 dialog.append(line,wordRow,b('Start the sentence again',()=>{selected.length=0;line.textContent='';check.disabled=true;}),check);showHint(item,box);
}
function speaking(){
 const time=target(1),item=card(time.id),box=scene(time,2,1),r=result();
 // Recordings are memory-only. A resumed visit needs a fresh recording and replay.
 r.recorded=false;r.replayed=false;r.compared=false;
 dialog.append(n('p','Say a reply for this scene. Record it, listen to yourself, then compare with an example.'),n('p','Your recording stays in this tab and is discarded when you leave this step.','a1-small'));
 const stopTracks=()=>{if(stream)stream.getTracks().forEach(t=>t.stop());stream=null;};
 const done=b('I listened and compared',()=>{if(!r.recorded||!r.replayed||!r.compared)return;complete('speaking',{independent:false,method:'self-comparison',recorded:true});},'a1-primary');done.disabled=true;done.dataset.tpCompare='';
 const replay=b('Play my recording',async()=>{if(!recordURL)return;replay.disabled=true;ownPlayer=new Audio(recordURL);ownPlayer.onended=()=>{r.replayed=true;done.disabled=!r.compared;replay.disabled=false;};ownPlayer.onerror=()=>{replay.disabled=false;feedback('Your recording could not play. Please record again.');};try{await ownPlayer.play();}catch(e){replay.disabled=false;feedback('Your recording could not play. Please try again.');}});replay.hidden=true;
 const model=listenButton(item,()=>{r.compared=true;done.disabled=!(r.recorded&&r.replayed);},'Hear an example',S.me?.g==='f'?'ona':'leonas');
 const record=b('Record my greeting',async()=>{
  if(recorder?.state==='recording'){recorder.stop();return;}
  if(!navigator.mediaDevices?.getUserMedia||!window.MediaRecorder){feedback('Recording is unavailable here. Practise aloud, then continue without a recorded result.');return;}
  record.disabled=true;const token=serial;
  try{const requested=await navigator.mediaDevices.getUserMedia({audio:true});if(token!==serial||!dialog.open){requested.getTracks().forEach(t=>t.stop());return;}stream=requested;
   if(ownPlayer)ownPlayer.pause();if(recordURL)URL.revokeObjectURL(recordURL);recordURL=null;r.recorded=false;r.replayed=false;r.compared=false;done.disabled=true;replay.hidden=true;const chunks=[];
   const current=new MediaRecorder(stream);recorder=current;current.ondataavailable=e=>{if(e.data.size)chunks.push(e.data);};current.onerror=()=>{stopTracks();record.textContent='Record my greeting';model.disabled=false;feedback('Recording failed. Please try again or continue without recording.');};
   current.onstop=()=>{clearTimeout(recordTimer);stopTracks();if(token!==serial||!dialog.open)return;record.textContent='Record again';model.disabled=false;if(!chunks.length){feedback('No recording was captured. Please try again.');return;}recordURL=URL.createObjectURL(new Blob(chunks,{type:current.mimeType||'audio/webm'}));r.recorded=true;replay.hidden=false;feedback('Listen to your recording, then hear an example.');};
   current.start();record.textContent='Stop recording';model.disabled=true;recordTimer=setTimeout(()=>{if(current.state==='recording')current.stop();},15000);feedback('Recording… tap Stop when you finish.');
  }catch(e){stopTracks();feedback('The microphone could not open. You can practise aloud and continue without a recorded result.');}finally{if(record.isConnected)record.disabled=false;}
 });record.dataset.tpRecord='';
 dialog.append(record,replay,model,done,b('Continue without recording',()=>{Object.assign(r,{done:false,skill:'speaking',method:'not-recorded',independent:false});next();}));feedbackRegion(record);showHint(item,box);
}
function draw(){
 ui.show(content.title,()=>{
  dialog.dataset.teachingPilot='';
  if(!visit){overview();return;}if(visit.step===7){summary();return;}
  const [phase,title]=content.phases[visit.step],progress=n('progress');progress.max=7;progress.value=visit.step;progress.setAttribute('aria-label',visit.step+' of 7 learning stages complete');
  dialog.append(progress,n('p',title,'tp-phase'));dialog.dataset.tpPhase=phase;
  if(result().done){dialog.append(n('p','This step is saved.'),b('Continue',next,'a1-primary'));return;}
  if(phase==='observe')observe();
  else if(phase==='listen')listenForMeaning();
  else if(phase==='read')readExchange();
  else if(phase==='build')build();
  else if(phase==='interact')conversation();
  else if(phase==='speak')speaking();
  else changedMessage();
 });active=true;feedbackRegion();
}
function begin(mode='learn'){
 const previous=data.visits.at(-1),variant=previous?(previous.variant+1)%3:Math.floor(Math.random()*3);
 visit={id:crypto.randomUUID(),contentVersion:content.version,mode,variant,step:mode==='revisit'?1:0,startedAt:Date.now(),results:{}};data.visits.push(visit);data.visits=data.visits.slice(-12);persist();draw();
}
function overview(){
 dialog.removeAttribute('data-tp-phase');dialog.append(image('semantic-how-are-you','Two people talking',144),n('p',content.goal),n('p','Listen and read, build a reply, then use it in a conversation and a changed scene. English help is available when you need it.'));
 const previous=data.visits.at(-1),currentVersion=previous?.contentVersion===content.version;if(previous&&previous.step<7&&currentVersion)dialog.append(b('Continue my visit',()=>{visit=previous;draw();},'a1-primary'));
 if(previous&&!currentVersion)dialog.append(n('p','Your earlier pilot visit is kept. Start the updated visit to practise the new exchange.','a1-small'));
 dialog.append(b(previous?'Start with changed scenes':'Start learning',()=>begin(),'a1-primary'),n('p','This optional pilot is an extra learning visit. Your course lessons and scheduled reviews continue as usual.','a1-small'));
 if(currentVersion&&previous?.completedAt&&Date.now()>=previous.revisitAt)dialog.append(b('Try a later recall check',()=>begin('revisit')));
}
function summary(){
 dialog.dataset.tpPhase='summary';if(!visit.completedAt){visit.completedAt=Date.now();visit.revisitAt=visit.completedAt+DAY;persist();}
 dialog.append(n('h3','Your first meeting · practised'));
 const list=n('ul');for(const name of ['listen','read','build','interact','speak','transfer']){
  const r=visit.results[name];if(!r)continue;const label={listen:'Listening',read:'Reading',build:'Guided writing',interact:'Interaction',speak:'Speaking',transfer:'Writing in a changed scene'}[name];
  const evidence=name==='speak'?(r.done?'Recorded and compared by you':'Not recorded'):r.done?(r.independent?'Correct first time without help':'Practised with support or retries'):'Not completed';list.append(n('li',label+' · '+evidence+(r.samples?' · '+r.samples+' short tasks':'')));
 }dialog.append(list,n('p','These results describe this visit. They do not establish a CEFR level or assess pronunciation.','a1-small'),n('p','Outside the app: greet someone today and listen to how they answer. If it feels comfortable, try again with another person.'),n('p',Date.now()>=visit.revisitAt?'Your later recall check is ready.':'Come back tomorrow for a later recall check with changed scenes.'));
 if(Date.now()>=visit.revisitAt)dialog.append(b('Try the later recall check',()=>begin('revisit'),'a1-primary'));
 dialog.append(b('Practise with changed scenes',()=>begin()),b('Continue my course',()=>{cleanup();dialog.close();startNext(nextLesson());},'a1-primary'));
}
function open(){history.replaceState(null,'','#teaching-pilot');ui.setReturn(null);visit=null;draw();}
const style=n('style');style.textContent=`
.tp-entry{padding:16px;margin:12px 0;border:2px solid var(--line);border-radius:18px;background:var(--pine-soft)}.tp-entry button{min-height:44px}.tp-entry p{font-size:14px}
#a1-practice .tp-scene{margin:16px 0;padding:16px;display:flex;align-items:center;justify-content:center;flex-wrap:wrap;gap:8px;background:var(--pine-soft);border-radius:18px}#a1-practice .tp-scene img{width:28%;max-width:112px;height:112px;object-fit:contain}#a1-practice .tp-scene figcaption{width:100%;text-align:center;font-size:14px}
#a1-practice .tp-choices,#a1-practice .tp-models{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:16px 0}#a1-practice .tp-models{grid-template-columns:repeat(2,minmax(0,1fr))}#a1-practice .tp-models .a1-panel{margin:0;padding:12px;text-align:center;min-width:0}#a1-practice .tp-models img{max-width:100%}#a1-practice .tp-choices button{padding:8px;min-width:0}#a1-practice .tp-choices img{width:100%;height:auto;max-width:96px}#a1-practice .tp-target{font-size:24px;font-weight:700;min-height:36px;overflow-wrap:anywhere}#a1-practice .tp-phase{font-weight:700;color:var(--pine)}#a1-practice .tp-words{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0}#a1-practice .tp-help{padding:12px;background:var(--pine-soft);border-radius:12px}#a1-practice .tp-emphasis{outline:3px solid var(--amber)}#a1-practice .tp-image-fallback{font-size:13px}#a1-practice .tp-models summary{font-size:13px}#a1-practice .tp-models button{padding:8px;font-size:14px}
#a1-practice .tp-picture-cue{display:flex;align-items:center;justify-content:center;gap:12px;padding:12px;border-radius:14px;background:var(--pine-soft)}#a1-practice .tp-picture-cue img{max-width:40%;object-fit:contain}#a1-practice .tp-picture-cue span,#a1-practice .tp-departure span{font-size:32px}#a1-practice .tp-departure{display:flex;align-items:center;justify-content:center;width:100%;gap:14px}#a1-practice .tp-message-order{min-height:74px;padding:12px 12px 12px 36px;border:1px solid var(--line);border-radius:14px;font-size:22px}
#a1-practice .tp-feedback:not([hidden]){padding:10px 12px;margin:10px 0;background:var(--pine-soft);border:1px solid var(--line);border-radius:12px;font-weight:700;scroll-margin:12px}#a1-practice .tp-written-messages{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}#a1-practice .tp-written-messages .a1-panel{padding:12px;margin:12px 0;min-width:0}#a1-practice .tp-written-messages img{display:block;margin-bottom:8px}#a1-practice .tp-written-messages .tp-target{font-size:21px}
`;document.head.append(style);
window.WordamiTeachingPilot=Object.freeze({open,mount(unit,element,unlocked){if(unit.id!==content.unit||!unlocked||element.querySelector('.tp-entry'))return;const box=n('section',null,'tp-entry');box.append(n('strong','Learn through a first meeting'),n('p','A short teaching pilot: pictures, listening, reading, speaking and a new situation.'),b('Try the teaching pilot',open,'btn ghost'));const lessons=element.querySelector('.lessons');if(lessons)lessons.before(box);else element.append(box);}});
ui.registerTopic({title:'Learn through a first meeting · pilot',route:'#teaching-pilot',open});
window.addEventListener('hashchange',()=>{if(location.hash==='#teaching-pilot')open();else if(active){cleanup();dialog.close();}});
renderTree();if(location.hash==='#teaching-pilot')open();
})();
