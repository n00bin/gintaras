/* Concrete feedback on familiar A1 message patterns, without claiming broad grammar assessment. */
(()=>{
'use strict';
const core=window.WordamiActivities,ui=window.WordamiPracticeUI;if(!core||!ui)return;
/* Each language: the taught phrases, the four details to recognise, and slips worth a note. */
const own={
 lt:{name:'Mano vardas Tomas',phrases:['Labas','Aš gyvenu Vilniuje','Aš gyvenu Londone','Ar nori eiti kartu?','Septintą valandą','Aštuntą valandą'],help:['Aš gyvenu Vilniuje','Ar nori eiti kartu?','Septintą valandą'],
  tests:[/^mano\s+vardas\s+NAME$/iu,/^(?:aš\s+)?gyvenu\s+[\p{L}\p{M}]/iu,/^ar nori eiti kartu$/,/^(?:septinta|astunta) valanda$/],
  slips:[[/\baš\s+gyvena\b/iu,'When saying where you live, use “Aš gyvenu”, not “Aš gyvena”.'],[/\bgyvenu\s+Vilnius\b/iu,'For “I live in Vilnius”, the learned city form is “Vilniuje”: “Aš gyvenu Vilniuje”.'],[/\bgyvenu\s+Londonas\b/iu,'For “I live in London”, use the learned form “Londone”.']]},
 es:{name:'Me llamo Tomás',phrases:['Hola','Vivo en México','¿Vamos al cine?','A las seis','a las ocho'],help:['Vivo en México','¿Vamos al cine?','A las seis'],split:/[.!?;,\n]+|\s+(?:y|pero)\s+/u,
  tests:[/^(?:hola\s+|buen[oa]s\s+(?:d[ií]as|tardes|noches)\s+)?(?:yo\s+)?(?:me\s+llamo|mi\s+nombre\s+es|soy)\s+(?!(?:es|de|del|la|el|una?|estudiante)(?![\p{L}\p{M}]))NAME$/iu,
   /^(?:hola\s+)?(?:yo\s+)?(?:ahora\s+)?vivo\s+(?:aqu[ií]\s+)?(?:en|cerca\s+de|cerca\s+del|con)\s*[\p{L}\p{M}]/iu,
   /^(?:manana |hoy )?(?:vamos (?:al?|juntos|juntas) |(?:quieres|quiere|te gustaria|puedes) (?:ir|venir|comer|cenar|desayunar|tomar|salir)\b|vienes |te invito |tomamos un|por que no (?:vamos|tomamos|comemos) )/,
   /\ba (?:la (?:una|1)|las (?:dos|tres|cuatro|cinco|seis|siete|ocho|nueve|diez|once|doce|\d{1,4}))\b|\ba mediodia\b/],
  slips:[[/\byo\s+vive\b/iu,'When saying where you live, use “vivo”, not “vive”.'],[/\bvivo\s+a\s+(?!(?:una?|dos|tres|cuatro|cinco|diez|\d+|media|unos|unas|la\s+vuelta)(?![\p{L}]))/iu,'To say where you live, use en: “Vivo en México”.'],[/\bmi\s+llamo\b/iu,'The learned pattern is “Me llamo”, not “Mi llamo”.'],[/\bme\s+llamo\s+es\b/iu,'Me llamo already means “my name is”: no es.'],[/\b[Vv]amos\s+a\s+el\s/u,'A and el join into al: “al cine”.']]},
 fr:{name:"Je m'appelle Thomas",phrases:['Bonjour',"J'habite à Paris",'On va au cinéma ?','Rendez-vous à six heures','À huit heures'],help:["J'habite à Paris",'On va au cinéma ?','Rendez-vous à six heures'],split:/[.!?;,\n]+|\s+(?:et|mais)\s+(?!une |demie|quart)/u,
  tests:[/^(?:(?:bonjour|bonsoir|salut|coucou)\s+)?(?:(?:moi\s+)?je\s+m['’]appelle|(?:moi\s+)?c['’]est|mon\s+(?:pré)?nom\s+est|je\s+suis)\s+(?!(?:est|de|du|des|un|une|étudiante?)(?![\p{L}\p{M}]))NAME$/iu,
   /^(?:[Mm]oi\s+|[Mm]aintenant\s+)?(?:[Jj]['’]habite|[Jj]e\s+vis)\s+(?:ici|à|en|au|aux|dans|près|chez|avec|une?|[A-ZÉ])/u,
   /^(?:demain )?(?:on va (?:au|aux|a la|a l|chez|ensemble|manger|boire|prendre|diner)|on (?:y va|prend) |on peut (?:aller|se )|(?:est-ce que )?tu (?:veux|voudrais|peux) (?:aller|venir|diner|manger|prendre|boire|sortir)\b|veux-tu |vous voulez |(?:est-ce que )?tu viens |ca te dit\b|je t['’]?invite |allons )/,
   /\b(?:a|vers) (?:(?:une|deux|trois|quatre|cinq|six|sept|huit|neuf|dix|onze|douze|treize|quatorze|quinze|seize|dix-sept|dix-huit|dix-neuf|vingt(?: et une|-et-une|-deux|-trois)?|\d{1,2}) ?h(?:eures?)?\b|\d{1,2} ?h ?\d\d\b|\d{3,4}\b|midi\b)/],
  slips:[[/\bje\s+habite\b/iu,'Before a vowel sound, je becomes j’: “J’habite”.'],[/\bj['’]habite\s+(?:en|au)\s+(?:Paris|Londres|Lyon|Lille)\b/iu,'Before a town, use à: “J’habite à Paris”.'],[/\bj['’]habite\s+(?:à|au)\s+(?:France|Angleterre|Écosse|Irlande|Espagne)(?![\p{L}])/iu,'With these countries, use en: “J’habite en France”.'],[/\bje\s+appelle\b|\bje\s+suis\s+appelle\b/iu,'The learned pattern is “Je m’appelle”.'],[/\bm['’]appelle\s+est\b/iu,'Je m’appelle already means “my name is”: no est.'],[/(?:^|\s)[àÀ]\s+le\s/u,'À and le join into au: “au cinéma”.']]}
}[LANG.code];if(!own)return;
const named=new RegExp(own.tests[0].source.replace('NAME',"[\\p{L}\\p{M}][\\p{L}\\p{M} '\\u2019-]*"),'iu');
const name=ITEMS.find(i=>(i.lt0||i.lt)===own.name);if(!name)return;
const phrases=[name.lt,...own.phrases];
const id='a1.original-message',key='wordami.a1-message.v1.'+LANG.code;
core.define({id,version:1,objectiveId:'a1.written-personal-message',title:'Write your own short message',requiredPhrases:phrases,tasks:[{id:'message',skill:'writing',method:'guided_composition'}]});
const {node:n,button:b,dialog}=ui;let state={draft:'',stage:'draft',attemptId:null},timer=null,active=false,dirty=false,conflict=false,lastRaw=null;
try{lastRaw=localStorage.getItem(key);const s=JSON.parse(lastRaw);if(s&&typeof s.draft==='string'&&['draft','feedback','saved','review'].includes(s.stage))state={...state,...s};}catch(e){}
function save(){clearTimeout(timer);if(!dirty)return true;try{if(conflict||localStorage.getItem(key)!==lastRaw){conflict=true;if(active)ui.status('A newer draft is saved in another tab. Export this version before reloading.');return false;}const raw=JSON.stringify(state);localStorage.setItem(key,raw);lastRaw=raw;dirty=false;return true;}catch(e){if(active)ui.status('Your draft could not be saved on this device. Export it before leaving.');return false;}}
ui.registerMediaStop(()=>{save();active=false;});
window.addEventListener('pagehide',save);
function analyse(text){const flat=text.normalize('NFC'),clauses=flat.replace(/[¿¡]/g,'').split(own.split||/[.!?\n]+/).map(x=>x.trim()).filter(Boolean),simplified=clauses.map(c=>strip(c).toLowerCase().replace(/’/g,"'").replace(/\s+/g,' '));
 const warnings=[];
 for(const [slip,note] of own.slips)if(slip.test(flat))warnings.push(note);
 const checks=[
  {label:'Introduce yourself with a name',found:clauses.some(c=>named.test(c)),help:name.lt},
  {label:'Say where you live',found:clauses.some(c=>own.tests[1].test(c)),help:own.help[0]},
  {label:'Invite the reader to go together',found:simplified.some(c=>own.tests[2].test(c)),help:own.help[1]},
  {label:'Give a meeting time',found:simplified.some(c=>own.tests[3].test(c)),help:own.help[2]}
 ];return {checks,warnings,ready:checks.every(c=>c.found)&&!warnings.length};}
function start(){if(!core.requirements(id).ready){draw();return;}state.attemptId=core.begin(id,state.attemptId);dirty=true;save();draw();}
function draw(){ui.show('Write your own short message',()=>{active=true;if(ui.locked(id))return;if(!state.attemptId){dialog.append(n('p','Write to someone you have just met. Introduce yourself, say where you live, invite them to go somewhere and give a time. Use your own name or invented details.'),n('p','The draft stays on this device. The coach checks familiar patterns and requested information; it cannot assess every valid way to write.','a1-small'),b('Start your message',start,'a1-primary'));return;}
 dialog.append(n('p','Write a friendly message in '+LANG.en+'. Include your name, where you live, an invitation and a meeting time. You can combine these in your own short message.'),n('p','Use real or invented details. Your draft is saved on this device only.','a1-small'));
 const form=n('form'),field=n('textarea');field.maxLength=2500;field.spellcheck=true;field.lang=LANG.code;field.setAttribute('aria-label','Your '+LANG.en+' message');field.value=state.draft;field.oninput=()=>{state.draft=field.value;state.stage='draft';dirty=true;clearTimeout(timer);timer=setTimeout(()=>{if(save()&&active)ui.status('Draft saved on this device.');},250);};const check=n('button','Check my message','a1-primary');check.type='submit';form.append(field,check);form.onsubmit=e=>{e.preventDefault();state.draft=field.value;if(core.attempt(state.attemptId)?.completedAt)state.attemptId=core.begin(id);state.stage='feedback';dirty=true;save();draw();};dialog.append(form);
 if(['feedback','saved','review'].includes(state.stage)){const result=analyse(state.draft);dialog.append(n('h3','Message feedback'));for(const c of result.checks)dialog.append(n('p',(c.found?'Found: ':'Not recognised yet: ')+c.label));for(const warning of result.warnings)dialog.append(n('p',warning,'a1-panel'));const help=n('details');help.append(n('summary','Revisit the learned patterns'));for(const c of result.checks)help.append(n('p',c.help));dialog.append(help,n('p','“Not recognised” can also mean you used another valid construction. Unfamiliar phrasing needs review; it is not automatically a language error.','a1-small'));
 if(result.ready){dialog.append(n('p','All four requested details were recognised, with no flagged issue in the familiar patterns. This does not confirm every part of the grammar.'),b('Save this guided message',()=>{if(!core.requirements(id).ready){draw();return;}state.stage='saved';dirty=true;if(!save())return;core.record(state.attemptId,'message',{type:'answer',correct:true,assisted:true});core.finish(state.attemptId);ui.status('Guided message saved. No CEFR level was assigned.');},'a1-primary'));}
 else dialog.append(b('Save for later review',()=>{state.stage='review';dirty=true;if(save())ui.status('Draft saved for review. No successful task result was recorded.');}));
 }
 dialog.append(b('Export this draft',()=>{save();const url=URL.createObjectURL(new Blob([state.draft],{type:'text/plain;charset=utf-8'})),link=n('a');link.href=url;link.download='wordami-'+LANG.code+'-short-message.txt';link.click();setTimeout(()=>URL.revokeObjectURL(url),1000);}),b('Back to practice',ui.hub));if(conflict)ui.status('A newer draft is saved in another tab. Export this version before reloading.');ui.announce();});}
ui.registerTopic({title:'Write your own short message',activityId:id,route:'#a1-message',progress:()=>state.stage==='saved'?'Guided message saved':state.draft?'Continue your message':'Ready to write',open:draw});
if(location.hash==='#a1-message')draw();window.addEventListener('hashchange',()=>{if(location.hash==='#a1-message')draw();});
window.WordamiA1MessageCoach=Object.freeze({analyse});
})();
