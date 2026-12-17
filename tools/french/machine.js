/* Wordami language file: French (France). BUILT by tools/french/build_fr.py from tools/french/*.txt and machine.js: change those, not this.
   Same shape as lang/es.js. French from France, fr-FR voices: vous to strangers, tu to friends, on for "we" in everyday speech. */
const LANG={code:'fr',en:'French',own:'Français',speech:'fr-FR',tts:'fr-FR',letters:'éèêëàâçîïôùûœ',audio:'audio/fr/',
  hello:'Bonjour !',praise:['Très bien !','Bravo !','Parfait !'],top:'Magnifique !',decoys:'aeiolnrstudmcpbéèà',freeOrder:false,
  /* excusez moi, j ai, soeur: right words, only the joining differs */
  fold:s=>String(s).replace(/œ/g,'oe').replace(/æ/g,'ae').replace(/-/g,' ').replace(/(^| )(j|l|d|n|m|t|s|c|qu) (?=[aeiouyh])/g,'$1$2'),foldNote:'Look at how French joins it: <b>j\'ai</b>, <b>excusez-moi</b>, and <b>œ</b> for oe.',
  bareLeft:['et','ou','que','qui','de','à','en','avec','mais','oui','non','où','quand','comment','combien']};
const ltName=n=>String(n||'');
const LEVELS=[[0,'Touriste','Tourist'],[150,'Voyageur','Traveller'],[400,'Connaissance','Acquaintance'],[800,'Ami','Friend'],[1500,'Parisien','Parisian'],[3000,'Français de cœur','French at heart']];
/* ===================== COURSE CONTENT ===================== */
/* item: [fr, en, note?, altFr?] */
const COURSE=/*{COURSE}*/[];
/* (3.235) the beginner part follows the ten steps of docs/COURSE-RULES.md, the same in every language; tools/check_course_rules.py checks them */
const PATH=/*{PATH}*/[];
/* (3.235) Units regrouped for the ten steps. A lesson keeps its id wherever it sits, so nobody's progress or recordings change.
   'u29b:1' is the first five words of u29b, 'u29b:2' the next five: they are the lessons u29b-1 and u29b-2, as before. */
const RESHAPE={
 u901:{speak:"Count out loud on your fingers, starting with your thumb, the way French people do. <b>Au secours !</b> is the one phrase to say loudly: oh suh-KOOR.",title:'De un à dix, et au secours',en:'One to ten, and help',tip:"One to ten are worth knowing by heart: you need them from your first day. Some end in a letter you don't say: <b>deux</b>, <b>trois</b>. The last lesson here teaches you to call for help, so you have the words before you ever need them.",lessons:['u3a',['u29b:1','Calling for help']]},
 u3:{speak:"Join the number to <b>euros</b> without a gap. After <b>deux</b> you hear a z: duh-zuh-ROH.",title:'Les prix',en:'Numbers and prices',tip:"Ask any price with <b>C'est combien ?</b> The answer is a number. Eleven to sixteen each have their own form; after that, French simply adds.",lessons:['u3b','u3c']},
 u29:{speak:"Say <b>J'ai mal</b> and point to where it hurts. Every doctor and pharmacist will understand.",en:'Health and seeing a doctor',lessons:['u29a',['u29b:2','Telling a doctor']]},
};
(()=>{const L={},U={};COURSE.forEach(u=>{U[u.id]=u;u.lessons.forEach(l=>L[l.id]=l);});
  const take=x=>{if(typeof x==='string')return L[x];const [id,n]=x[0].split(':');return {id,title:x[1],items:L[id].items.slice((n-1)*5,n*5),from:n-1};};
  Object.keys(RESHAPE).forEach(id=>{const r=RESHAPE[id];U[id]=Object.assign({},U[id]||{},r,{id,lessons:r.lessons.map(take)});});
  COURSE.length=0;PATH.forEach(p=>{if(typeof p==='string'&&U[p])COURSE.push(U[p]);});})();
/* Small glossary of glue words so phrase cards can show what they are built from. */
const GLUE=/*{GLUE}*/{};
const EMOJI=/*{EMOJI}*/{};
/* A drawing made for the same meaning in another course is the right drawing here too. */
const PICTURE_ASSETS=/*{PICTURES}*/{};
const NO_PIC=new Set(/*{NO_PIC}*/[]);
const PERSONAL_PICTURES={};
function picFor(lt){if(Object.prototype.hasOwnProperty.call(PERSONAL_PICTURES,lt))return PERSONAL_PICTURES[lt];return PICTURE_ASSETS[lt]||EMOJI[lt]||'';}
function picFile(e){if(e.startsWith('art-v2/'))return 'pics/'+e+'.webp';let cps=[...e].map(ch=>ch.codePointAt(0).toString(16));if(!cps.includes('200d'))cps=cps.filter(c=>c!=='fe0f');return 'pics/'+cps.join('-')+'.svg';}
function picHtml(lt,cls){const v=picFor(lt);if(!v)return '';cls=cls||'';
  if(v[0]==='#')return '<span class="pic tile '+cls+'" aria-hidden="true">'+esc(v.slice(1))+'</span>';
  if(v.startsWith('art-v2/'))return '<span class="pic picbox art '+cls+'" aria-hidden="true"><span class="pic-e">'+esc(EMOJI[lt]||'')+'</span><img src="'+picFile(v)+'" alt="" onload="this.parentNode.classList.add(\'ok\')" onerror="this.remove()"></span>';
  return '<img class="pic '+cls+'" src="'+picFile(v)+'" alt="" aria-hidden="true" data-e="'+esc(v)+'" onerror="this.replaceWith(this.dataset.e)">';}
/* Memory hooks: only where the hook is genuinely true or useful. */
const HOOK=/*{HOOK}*/{};

/* Split every lesson into bite-size parts of 5 words, then flatten items with ids and back-references */
const BITE=5;
COURSE.forEach(u=>{const out=[];u.lessons.forEach(l=>{const parts=Math.ceil(l.items.length/BITE);
  for(let p=0;p<parts;p++){out.push({id:l.id+'-'+(p+1+(l.from||0)),title:l.title+(parts>1?' · part '+(p+1):''),items:l.items.slice(p*BITE,(p+1)*BITE)});}});u.lessons=out;});
const ITEMS=[]; const BYID={};
COURSE.forEach(u=>u.lessons.forEach(l=>{l.unit=u;l.items=l.items.map((raw,i)=>{
  const it={id:l.id+':'+i,lt:raw[0],en:raw[1],note:raw[2]||'',alt:raw[3]||[],lesson:l,unit:u};
  ITEMS.push(it);BYID[it.id]=it;return it;});}));
/* One speaking lesson per unit: the unit's phrases (multi-word first), shadowed out loud. */
COURSE.forEach(u=>{const all=u.lessons.flatMap(l=>l.items);const phrases=all.filter(i=>i.lt.split(' ').length>1);const words=all.filter(i=>i.lt.split(' ').length===1);
  const pick=phrases.slice(0,6).concat(words.slice(0,Math.max(0,6-phrases.length)));
  u.lessons.push({id:u.id+'-speak',title:'Speak it',items:pick,unit:u,speak:true});});

/* One tip per lesson, written for that lesson's words. <b> marks French. */
const LESSON_TIPS=/*{LESSON_TIPS}*/{};
const SPEAK_TIPS=/*{SPEAK_TIPS}*/{};
Object.entries(RESHAPE).forEach(([id,r])=>{if(r.speak)SPEAK_TIPS[id]=r.speak;});
/* Sentence patterns: shown on a unit's first lesson as colour-coded slots. Each row is [word, its job]. */
const PATTERNS=/*{PATTERNS}*/{};
/* Fill-the-gap drills: test endings and word order once a unit has taught them. */
const DRILLS=/*{DRILLS}*/[];
const GRAMMAR=/*{GRAMMAR}*/[];
function grammarFor(d){return GRAMMAR.find(g=>g.u===d.u&&((g.ans||[]).includes(norm(d.ans))||(g.frame||[]).some(w=>norm(d.frame).split(' ').includes(w))));}
const MAKE=/*{MAKE}*/[];
const ROLE_CLASS=r=>/^(who)/.test(r)?'r1':/(does|am|is|live|want|like|have|goes|would|please|answer)/.test(r)?'r2':/(what|thing|some of|doing|dictionary|feeling|ask)/.test(r)?'r3':/(where|to me)/.test(r)?'r4':/(when|time|maybe)/.test(r)?'r5':'r6';
function patternHtml(p){return '<div class="intro tipcard pattern"><h3>🧩 '+esc(p.name)+'</h3>'+p.rows.map((row,i)=>'<div class="prow">'+row.map(([w,r])=>'<span class="slot '+ROLE_CLASS(r)+'"><b>'+esc(w)+'</b>'+(i===0?'<small>'+esc(r)+'</small>':'')+'</span>').join('')+'</div>').join('')+(p.note?'<p class="note">'+esc(p.note)+'</p>':'')+'</div>';}

/* ===================== CONVERSATIONS ===================== */
/* Lines: ['p', french, english, castIndex?] the other person; ['m', french, english, hint, [[wrong, its english], ...]] your reply;
   ['t', label] a time-skip; ['c', [[fr, english, hint, [lines that follow], wrongs?], ...]] your choice (every option is right). */
/* Everyone has their own Google voice (fr-FR Chirp 3 HD), recorded by tools/make_voices.py fr into audio/fr/<voice>_<conversation>.mp3. */
const CAST_GV={'Léa':'kore','Hugo':'charon','Madame Morel':'aoede','Madame Vidal':'gacrux','Madame Faure':'sulafat','Madame Lenoir':'vindemiatrix','Karim':'puck','Maman':'pulcherrima','Monsieur Petitjean':'algenib','Docteur Petit':'schedar','Monsieur Roche':'alnilam','Robert':'fenrir','Animatrice':'leda','Docteur Benali':'laomedeia','Madame Ferrand':'erinome','Monsieur Keller':'sadachbia','Docteur Weil':'algenib','Monsieur Haddad':'achird','Madame Klein':'autonoe','Présidente du jury':'callirrhoe','Madame Delorme':'zephyr','Monsieur Brunner':'alnilam','Journaliste':'leda'};
const ME_GV={m:'orus',f:'despina'};
const VOICE_BASE={kore:'ona',charon:'leonas',aoede:'ona',gacrux:'ona',sulafat:'ona',vindemiatrix:'ona',puck:'leonas',pulcherrima:'ona',algenib:'leonas',schedar:'leonas',alnilam:'leonas',fenrir:'leonas',leda:'ona',laomedeia:'ona',erinome:'ona',sadachbia:'leonas',achird:'leonas',autonoe:'ona',callirrhoe:'ona',zephyr:'ona',despina:'ona',orus:'leonas'};
const CAST_LOOK={'Léa':'99.1.3.0.0.0.0.0.0','Hugo':'99.18.4.0.0.0.0.0.0','Madame Morel':'99.9.4.0.0.0.0.0.0','Madame Vidal':'99.15.3.0.0.0.0.0.0','Madame Faure':'99.3.5.0.0.0.0.0.0','Madame Lenoir':'99.17.5.0.0.0.0.0.0','Karim':'99.4.1.0.0.0.0.0.0','Maman':'99.17.2.0.0.0.0.0.0','Monsieur Petitjean':'99.16.3.0.0.0.0.0.0','Docteur Petit':'99.14.4.0.0.0.0.0.0','Monsieur Roche':'99.12.5.0.0.0.0.0.0','Robert':'99.14.1.0.0.0.0.0.0','Animatrice':'99.22.2.0.0.0.0.0.0','Docteur Benali':'99.7.1.0.0.0.0.0.0','Madame Ferrand':'99.9.2.0.0.0.0.0.0','Monsieur Keller':'99.8.2.0.0.0.0.0.0','Docteur Weil':'99.16.1.0.0.0.0.0.0','Monsieur Haddad':'99.10.4.0.0.0.0.0.0','Madame Klein':'99.3.2.0.0.0.0.0.0','Présidente du jury':'99.11.5.0.0.0.0.0.0','Madame Delorme':'99.22.5.0.0.0.0.0.0','Monsieur Brunner':'99.14.5.0.0.0.0.0.0','Journaliste':'99.13.4.0.0.0.0.0.0','Serveur':'99.10.2.0.0.0.0.0.0','Serveuse':'99.5.2.0.0.0.0.0.0','Employé':'99.4.3.0.0.0.0.0.0','Vendeuse':'99.21.1.0.0.0.0.0.0','Réceptionniste':'99.6.4.0.0.0.0.0.0','Pharmacienne':'99.13.1.0.0.0.0.0.0','Vendeur':'99.23.2.0.0.0.0.0.0','Agent':'99.8.4.0.0.0.0.0.0','Service client':'99.12.1.0.0.0.0.0.0','Conseillère':'99.11.2.0.0.0.0.0.0','Policier':'99.23.5.0.0.0.0.0.0','Responsable':'99.5.5.0.0.0.0.0.0','Fournisseur':'99.24.3.0.0.0.0.0.0'};
const LEARNER_PICTURE='art-v2/portrait-learner';
const CAST_PICTURES={};
const CONVS=/*{CONVS}*/[];
/* Natural ways to give each reply: {this|or this|} (an empty one may be left out). Read by esPattern in index.html. */
const REPLY_PATTERNS=/*{REPLY_PATTERNS}*/{};
const CONV_BY={};
/* A choice's options get ids like cv3:4o1 (line 4, option 1); the lines after it cv3:4o1-0, cv3:4o1-1 ... */
function parseConvLine(c,l,id){if(l[0]==='t')return {kind:'t',text:l[1]};
  if(l[0]==='c'){const ln={kind:'c',id,conv:c};
    ln.opts=l[1].map((o,k)=>{const oid=id+'o'+k;const m={kind:'m',id:oid,lt:o[0],en:o[1],hint:o[2],no:o[4]||[],conv:c};BYID[oid]=m;
      return {line:m,then:(o[3]||[]).map((b,j)=>parseConvLine(c,b,oid+'-'+j))};});
    ln.opts.forEach(o=>o.line.others=ln.opts.filter(x=>x!==o).map(x=>[x.line.lt,x.line.en]));return ln;}
  const ln={kind:l[0],id,lt:l[1],en:l[2],conv:c};
  if(l[0]==='p')ln.who=l[3]||0;else{ln.hint=l[3];ln.no=l[4]||[];}
  BYID[id]=ln;return ln;}
CONVS.forEach(c=>{CONV_BY[c.id]=c;c.lines=c.lines.map((l,i)=>parseConvLine(c,l,c.id+':'+i));
  c.all=[];const walk=ls=>ls.forEach(l=>{c.all.push(l);if(l.kind==='c')l.opts.forEach(o=>{c.all.push(o.line);walk(o.then);});});walk(c.lines);
  c.choices=c.all.filter(l=>l.kind==='c').reduce((n,l)=>n+l.opts.length,0);});

/* ===================== PERSONAL LINES ===================== */
/* With About me filled in, the course talks about you: your name where it says Thomas, your country where it says the United
   States, and a woman's words for a woman (enchantée, contente). French names never change. */
const PERS_ME=[['Enchanté','Enchantée'],['enchanté','enchantée'],['Désolé','Désolée'],['désolé','désolée'],['votre voisin du dessous','votre voisine du dessous'],['un locataire sérieux','une locataire sérieuse'],['Je suis très touché','Je suis très touchée'],["si je suis encore fatigué","si je suis encore fatiguée"],["tout de suite adopté","tout de suite adoptée"]].concat(...['Je','je'].map(j=>['content:contente','fatigué:fatiguée','perdu:perdue','marié:mariée','petit:petite','étudiant:étudiante','allé:allée','resté:restée','arrivé:arrivée','rentré:rentrée','né:née','parti:partie','tombé:tombée','essoufflé:essoufflée'].map(x=>x.split(':').map(w=>j+' suis '+w))),["J'étais","j'étais"].map(j=>[j+' fatigué',j+' fatiguée']));
const PERS_THEM=[['Mon pauvre','Ma pauvre'],['Tu es content','Tu es contente'],['Tu es trop gentil','Tu es trop gentille'],['tu es rentré','tu es rentrée'],['un ami de','une amie de'],['Vous êtes dur en','Vous êtes dure en'],['Tu es le premier','Tu es la première'],["d'agitateur","d'agitatrice"],['un adversaire redoutable. Ou un allié','une adversaire redoutable. Ou une alliée'],['Vous êtes arrivé ici','Vous êtes arrivée ici'],["Merci d'être venu","Merci d'être venue"]];
const wordRe=w=>new RegExp('(?<!\\p{L})'+w+'(?!\\p{L})','gu');
function nameForms(n){return {nom:n,voc:n,ins:n};}
const HAS_NAME=/(?<!\p{L})Thomas(?!\p{L})/u;
const PERS={nameLine:n=>"Je m'appelle "+n,fromRe:/des États-Unis/,femDefault:'Emma',baseNames:['thomas','karim','hugo','léa','vidal','haddad'],studentLine:'Je suis étudiant.',
  jobLine:(j,g)=>'Je suis '+(g==='f'?j[3]:j[2])+'.'};
/* o: {name, g:'m'|'f', from:country code, au:true for the recording (which leaves the name out)} */
function persText(t,role,o){
  if(o.name&&o.au)t=t.replace(/,\s*Thomas(?=\s*[.!?])/g,'').replace(/(^|[.!?…]\s+)Thomas,\s*(.)/g,(_,a,c)=>a+c.toUpperCase()).replace(/\s+Thomas(?=\s*[.!?]|$)/g,'');
  else if(o.name)t=t.replace(/\b([Dd])e Thomas/g,(m,d)=>/^[aeiouyàâäéèêëîïôöùûü]/i.test(o.name)?d+'\u2019'+o.name:d+'e '+o.name).replace(/Thomas/g,o.name);
  if(o.g==='f')(role==='me'?PERS_ME:PERS_THEM).forEach(([a,b])=>{t=t.replace(wordRe(a),b);});
  if(o.from&&role==='me'){const c=ME_COUNTRIES.find(x=>x[0]===o.from);if(c)t=t.replace(/des États-Unis/g,c[2]);}
  return t;}
function persEn(t,role,o){if(o.name)t=t.replace(/Thomas/g,o.name);
  if(o.from&&role==='me'){const c=ME_COUNTRIES.find(x=>x[0]===o.from);if(c)t=t.replace(/from the United States\b/g,'from '+c[1]);}return t;}
/* Every course line that can change, with whose words they are: 'me' (yours) or 'them' (someone talking to you). */
function persLines(){const out=[];const test={name:'X',g:'f',from:'gb'};
  ITEMS.forEach(i=>{const lt=i.lt0||i.lt;if(persText(lt,'me',test)!==lt)out.push([i,'me']);});
  CONVS.forEach(c=>c.all.forEach(l=>{if(!l.lt||l.kind==='t')return;const role=l.kind==='p'?'them':'me';const lt=l.lt0||l.lt;
    if(persText(lt,role,test)!==lt||(role==='me'&&lt===PERS.studentLine))out.push([l,role]);}));
  return out;}
let ME_TEXT=null;const meText=t=>{if(!ME_TEXT){ME_TEXT={};ME_BANK.forEach(i=>ME_TEXT[norm(i.lt)]=i.id);}return ME_TEXT[norm(t)];};
/* enchanté and enchantée sound the same, so only contente needs a recording of its own */
const SAME_SOUND=t=>t.replace(/(enchant|fatigu|mari)ée/gi,'$1é').replace(/perdue/g,'perdu');
function persAudio(x,role,o){const lt=x.lt0||x.lt;const text=persText(lt,role,Object.assign({},o,{au:true}));
  if(SAME_SOUND(text)===lt)return {id:x.id,text:lt};if(meText(text))return {id:meText(text),text};
  const fem=o.g==='f'&&SAME_SOUND(persText(lt,role,{g:'f'}))!==lt,from=role==='me'&&o.from&&PERS.fromRe.test(lt)&&o.from!=='us';
  return {id:'me2:'+x.id+'~'+(o.name&&HAS_NAME.test(lt)?'n':'')+(fem?'f':'')+(from?o.from:''),text:SAME_SOUND(text)};}
function persClips(){const out={};const froms=ME_COUNTRIES.map(c=>c[0]);
  persLines().forEach(([x,role])=>['m','f'].forEach(g=>(g==='f'?['X']:['','X']).forEach(name=>(role==='me'&&PERS.fromRe.test(x.lt0||x.lt)?froms:['']).forEach(from=>{
    const a=persAudio(x,role,{name,g,from});if(a.id.startsWith('me2:'))out[a.id]=a.text;}))));
  return Object.entries(out).map(([id,text])=>({id,text}));}

/* "Built from": for a phrase, gloss each word from single-word items or the glue list. */
const WORDS={};ITEMS.forEach(i=>{if(i.lt.replace(/\s*[?!]$/,'').split(' ').length===1)WORDS[norm(i.lt)]=WORDS[norm(i.lt)]||i.en.replace(/\s*\([^)]*\)\s*$/,'');});
Object.assign(WORDS,/*{WORDS}*/{});
/* j'ai, l'hôtel, d'accord: the little word before the apostrophe belongs to the next one, so each shows its own meaning */
const ELIDED={"j'":'I',"l'":'the',"d'":'of, some',"n'":'not',"m'":'me, myself',"t'":'you, yourself',"s'":'oneself; if',"c'":'it',"qu'":'that, what'};
/* What a word means in this very phrase, where its usual meaning is another one (extras.json, SENSE), and a few that depend on the word before. */
const SENSE={};Object.entries(/*{SENSE}*/{}).forEach(([p,m])=>SENSE[norm(p)]=m);
function senseHere(bits,k,phrase){const w=bits[k].toLowerCase().replace(/[.,!?;:…]+$/,''),p=(bits[k-1]||'').toLowerCase(),here=SENSE[phrase]?.[w];if(here)return here;
  if(w==='été'&&/^(ai|as|a|avons|avez|ont|avais|avait|avions|aviez|avaient|aurai|aura|auront|aurais|aurait|auraient|avoir|ayant|ait|aient|déjà|pas|jamais|toujours|bien)$/.test(p))return 'been';
  if(w==='grave')return 'serious';if(w==="s'"&&/^il$/i.test(bits[k+1]||''))return 'if';if(w==='il'&&p==="s'"&&/^vous|te$/i.test(bits[k+1]||''))return 'it';return '';}
function builtFrom(item){const ws=item.lt.split(/\s+/).filter(w=>/\p{L}/u.test(w));const bits=ws.flatMap(w=>{const k=norm(w);if((WORDS[k]||GLUE[k])&&!/^[mtln]'(a|as|es)$/i.test(w))return [w];const m=w.match(/^((?:[jldnmtsc]|qu)')(.+)$/i);return m?[m[1],m[2]]:[w];});if(bits.length<2)return '';
  const phrase=norm(item.lt),parts=bits.map((w,n)=>{const k=norm(w);const g=senseHere(bits,n,phrase)||ELIDED[w.toLowerCase()]||WORDS[k]||GLUE[k];return '<span class="bf"><b>'+esc(w.replace(/[.,!?…]+$/,''))+'</b>'+(g?' <i>'+esc(g)+'</i>':'')+'</span>';});
  return '<div class="built"><span class="eyebrow">Built from</span><div>'+parts.join('')+'</div></div>';}
/* "Sounds like" shown to the learner: lowercase syllables separated by spaces, the last one of the phrase bolder. */
function pronHtml(lt){const raw=pronFor(lt);
  return raw.split(' ').map(w=>'<span class="pw">'+w.split('-').map(s=>/[A-Z]/.test(s)?'<b>'+esc(s.toLowerCase())+'</b>':esc(s.toLowerCase())).join(' ')+'</span>').join(' ');}
function pronText(lt){return pronFor(lt).toLowerCase().replace(/-/g,' ').replace(/ⁿ/g,'');}
/* Exceptions to autoPron, and whole phrases that run together. Hyphens split syllables; CAPS = the syllable that rings. */
const PRON=/*{PRON}*/{};
/* French spelling is regular enough to work the sound out from it. Silent endings, nasal sounds (ⁿ) and the s, x, n that wakes up
   before a vowel (les enfants: lay zahⁿ-FAHⁿ) are done here; PRON holds the odd words. The last syllable of each group rings. */
const LIAISON={les:'z',des:'z',mes:'z',tes:'z',ses:'z',nos:'z',vos:'z',ces:'z',nous:'z',vous:'z',ils:'z',elles:'z',deux:'z',trois:'z',six:'z',dix:'z',aux:'z',chez:'z',un:'n',mon:'n',ton:'n',son:'n',en:'n',on:'n',aucun:'n',est:'t',huit:'t'};
const H_ASPIRE=/^(huit|onze|haut|haricot|héros|hors|honte|hall|hamburger|onzième)/;
const ringLast=t=>/[A-Z]{2}/.test(t)?t:t.replace(/[^\s-]+$/,x=>x.toUpperCase().replace(/ᴺ/g,'ⁿ'));
function pronFor(lt){const own=PRON[String(lt).toLowerCase()];if(own)return ringLast(own);
  const groups=String(lt).split(/(?<=[.!?;:…,])\s+/);
  return groups.map(gr=>{const ws=gr.replace(/[.,!?;:"«»()…]/g,' ').trim().split(/\s+/).filter(Boolean);if(!ws.length)return '';
    const whole=PRON[ws.join(' ').toLowerCase()];if(whole)return ringLast(whole);
    const out=ws.map(w=>{const k=w.toLowerCase();return PRON[k]||k.split('-').map(p=>PRON[p]||autoPron(p)).filter(Boolean).join('-');});
    for(let i=0;i<ws.length-1;i++){const a=ws[i].toLowerCase().replace(/^.*['-]/,''),b=ws[i+1].toLowerCase(),z=LIAISON[a];if(!z||!/^[aàâeéèêëiîïoôuùûyhœ]/.test(b)||H_ASPIRE.test(b))continue;if(a==='est'&&!/^(un|une|à|en|au)$/.test(b))continue;
      if(a==='huit')out[i]=out[i].replace(/t$/i,'');if(/^(six|dix)$/.test(a))out[i]=out[i].replace(/s$/i,'');out[i+1]=(/^[a-z]/i.test(out[i+1])?z:'')+out[i+1];}
    const last=out.length-1,sy=out[last].split('-');sy[sy.length-1]=sy[sy.length-1].toUpperCase().replace(/ᴺ/g,'ⁿ');out[last]=sy.join('-');return out.join(' ');}).filter(Boolean).join(' ');}
function autoPron(word){let w=word.toLowerCase().replace(/['’]/g,'').replace(/œ/g,'œ');if(!w)return '';
  /* étaient sounds like était, and premiers like premier (but not tiers, fiers) */
  w=w.replace(/aient$/,'ait').replace(/^(.{2,}[^aeiouy])iers$/,'$1ier');
  const V='aàâeéèêëiîïoôuùûüyœ';const isV=c=>!!c&&V.includes(c);
  /* endings nobody says */
  let s=w.replace(/(?<=[^cgp])h/g,'').replace(/^h/,'').replace(/(?<=t)h/g,'');
  const mute=/(?:ent)$/.test(s)&&PRON['~'+word]?3:0;if(mute)s=s.slice(0,-3);
  const ph=[];const C=x=>ph.push({c:x}),Vw=x=>ph.push({v:x});let i=0;const n=s.length,at=k=>s[k]||'';
  const nasalOk=k=>{const x=at(k);return !x||!isV(x)&&x!=='n'&&x!=='m';};
  while(i<n){const r=s.slice(i),end=k=>i+k>=n||/^(?:s|x|t|ts|d|ds|p|ps|z)$/.test(s.slice(i+k));
    /* the last letters */
    if(/^(es|e)$/.test(r)){if(ph.some(p=>p.v)){i=n;break;}Vw('uh');i=n;break;}
    if(/^er$/.test(r)&&ph.some(p=>p.v)){Vw('ay');i=n;break;}
    if(/^ez$/.test(r)){Vw('ay');i=n;break;}
    if(/^(et|ets)$/.test(r)){Vw('eh');i=n;break;}
    if(/^(d|ds|p|ps|s|t|ts|x|z|st)$/.test(r)&&ph.length){if(r==='st'){C('s');C('t');}i=n;break;}
    if(/^gts?$/.test(r)){i=n;break;}
    if(/^ct$/.test(r)){C('k');i=n;break;}
    let m;
    if(m=r.match(/^(?:ouill|euill|eill|aill|œill)e?s?/)){const x=m[0];Vw(x[0]==='o'?'oo':x.startsWith('eui')||x[0]==='œ'?'uh':x[0]==='e'?'eh':'ah');C('y');i+=x.replace(/es?$/,y=>i+x.length>=n?y:'').length;if(i+0<n&&/^es?$/.test(s.slice(i)))i=n;continue;}
    if(m=r.match(/^(?:euil|eil|ail)$/)){Vw(m[0]==='ail'?'ah':m[0]==='eil'?'eh':'uh');C('y');i=n;continue;}
    if(/^ill/.test(r)&&i>0&&!isV(at(i-1))){Vw('ee');C('y');i+=3;continue;}
    if(/^tion/.test(r)){C('s');C('y');Vw(nasalOk(i+4)?'ohⁿ':'oh');i+=nasalOk(i+4)?4:3;continue;}
    if(/^eau/.test(r)){Vw('oh');i+=3;continue;}
    if(/^oin/.test(r)&&nasalOk(i+3)){C('w');Vw('aⁿ');i+=3;continue;}
    if(/^(?:ain|aim|ein|eim)/.test(r)&&nasalOk(i+3)){Vw('aⁿ');i+=3;continue;}
    if(/^ien/.test(r)&&nasalOk(i+3)){C('y');Vw('aⁿ');i+=3;continue;}
    if(/^oy/.test(r)&&isV(at(i+2))){C('w');Vw('ah');C('y');i+=2;continue;}
    if(/^ay/.test(r)&&isV(at(i+2))){Vw('eh');C('y');i+=2;continue;}
    if(/^o[iî]/.test(r)){C('w');Vw('ah');i+=2;continue;}
    if(/^o[uùû]/.test(r)){if(isV(at(i+2))&&!/^e?s?$/.test(s.slice(i+2)))C('w');else Vw('oo');i+=2;continue;}
    if(/^au/.test(r)){Vw('oh');i+=2;continue;}
    if(/^(?:ai|aî|ei)/.test(r)){Vw('eh');i+=2;continue;}
    if(/^(?:eu|eû|œu|œ)/.test(r)){Vw('uh');i+=/^œ(?!u)/.test(r)?1:2;continue;}
    if(/^ui/.test(r)&&at(i-1)!=='q'&&at(i-1)!=='g'){C('w');Vw('ee');i+=2;continue;}
    if(/^(?:an|am|en|em)/.test(r)&&nasalOk(i+2)){Vw('ahⁿ');i+=2;continue;}
    if(/^(?:in|im|yn|ym)/.test(r)&&nasalOk(i+2)){Vw('aⁿ');i+=2;continue;}
    if(/^(?:on|om)/.test(r)&&nasalOk(i+2)){Vw('ohⁿ');i+=2;continue;}
    if(/^(?:un|um)/.test(r)&&nasalOk(i+2)){Vw('uhⁿ');i+=2;continue;}
    const c=s[i],x=at(i+1);
    if(isV(c)){
      if(c==='é')Vw('ay');else if('èêë'.includes(c))Vw('eh');else if('aàâ'.includes(c))Vw('ah');else if('oô'.includes(c))Vw('oh');else if('uùûü'.includes(c))Vw('ew');
      else if('iîïy'.includes(c)){if(isV(x)&&!/^es?$/.test(s.slice(i+1)))C('y');else Vw('ee');}
      else if(c==='e'){const two=!isV(at(i+1))&&at(i+1)&&!isV(at(i+2))&&at(i+2)&&!(/[lr]/.test(at(i+2))&&!/[lr]/.test(at(i+1)))&&!/^(ch|ph|gn|th)/.test(s.slice(i+1));const lastC=i+2>=n||!isV(at(i+1))&&i+2===n;if(two||lastC)Vw('eh');else Vw('uh');}
      i++;continue;}
    if(c==='c'){if(x==='h'){C('sh');i+=2;}else if(x==='c'){C('k');if(/[eéèêiîy]/.test(at(i+2)))C('s');i+=2;}else{C(/[eéèêiîy]/.test(x)?'s':'k');i++;}continue;}
    if(c==='ç'){C('s');i++;continue;}
    if(c==='g'){if(x==='n'){C('ny');i+=2;}else if(x==='u'&&isV(at(i+2))){C('g');i+=2;}else if(x==='e'&&/[aâoô]/.test(at(i+2))){C('zh');i+=2;}else{C(/[eéèêiîy]/.test(x)?'zh':'g');i++;}continue;}
    if(c==='j'){C('zh');i++;continue;}
    if(c==='q'){C('k');i+=x==='u'?2:1;continue;}
    if(c==='p'&&x==='h'){C('f');i+=2;continue;}
    if(c==='s'){if(x==='s'){C('s');i+=2;}else if(x==='c'&&/[eéèêiîy]/.test(at(i+2))){C('s');i+=2;}else{C(isV(at(i-1))&&isV(x)?'z':'s');i++;}continue;}
    if(c==='x'){C(i===1&&at(0)==='e'&&isV(x)?'gz':'ks');i++;continue;}
    if(c==='w'){C('v');i++;continue;}
    if(c==='h'){i++;continue;}
    C(c);i+=x===c?2:1;}
  /* syllables: one consonant goes with the next vowel, two are split unless they run together (tr, pl) */
  const nuc=ph.map((p,k)=>p.v?k:-1).filter(k=>k>=0);if(!nuc.length)return ph.map(p=>p.c).join('');
  const tight=(a,b)=>/^[pbfcgtdkv]$/.test(a)&&/^[lr]$/.test(b)||/^(w|y)$/.test(b);const syl=nuc.map(()=>[]);let st=0;
  nuc.forEach((ni,k)=>{if(k){const cl=ph.slice(st,ni);let left=0;if(cl.length>=2){left=cl.length-1;if(tight(cl[cl.length-2].c,cl[cl.length-1].c))left--;if(left>0&&cl.length>=3&&tight(cl[left-1]?.c||'',cl[left]?.c||''))left--;}cl.slice(0,left).forEach(p=>syl[k-1].push(p));cl.slice(left).forEach(p=>syl[k].push(p));syl[k].push(ph[ni]);}else ph.slice(0,ni+1).forEach(p=>syl[0].push(p));st=ni+1;});
  ph.slice(st).forEach(p=>syl[syl.length-1].push(p));
  return syl.map(x=>x.map(p=>p.v||p.c).join('')).join('-');}
/* For short words a respelling alone is hard to trust, so they also get a real English word that sounds close. */
const PRON_LIKE=/*{PRON_LIKE}*/{};
const likeHtml=lt=>PRON_LIKE[lt]?'<span class="like">'+esc(PRON_LIKE[lt])+'</span>':'';

/* Audio sprite map: voice -> unit -> item id -> [start, duration] seconds (written by tools/make_audio.py fr) */
const SMAP={};

/* ===================== ABOUT ME: SENTENCE BANK ===================== */
/* Every sentence is fixed here (only the name is typed in), so each one is checked French with its own recording (audio group
   me1). Countries: [code, English, "from" (des États-Unis), "in" (aux États-Unis)]. Men and women: [man, woman]. */
const ME_COUNTRIES=[['fr','France','de France','en France'],['us','the United States','des États-Unis','aux États-Unis'],['ca','Canada','du Canada','au Canada'],['gb','England',"d'Angleterre",'en Angleterre'],
  ['sc','Scotland',"d'Écosse",'en Écosse'],['ie','Ireland',"d'Irlande",'en Irlande'],['au','Australia',"d'Australie",'en Australie'],['be','Belgium','de Belgique','en Belgique'],['ch','Switzerland','de Suisse','en Suisse'],
  ['es','Spain',"d'Espagne",'en Espagne'],['de','Germany',"d'Allemagne",'en Allemagne'],['it','Italy',"d'Italie",'en Italie'],['mx','Mexico','du Mexique','au Mexique'],['pl','Poland','de Pologne','en Pologne'],
  ['lt','Lithuania','de Lituanie','en Lituanie'],['ua','Ukraine',"d'Ukraine",'en Ukraine'],['br','Brazil','du Brésil','au Brésil'],['in','India',"d'Inde",'en Inde'],['ph','the Philippines','des Philippines','aux Philippines'],
  ['jp','Japan','du Japon','au Japon'],['ma','Morocco','du Maroc','au Maroc'],['sn','Senegal','du Sénégal','au Sénégal']];
const ME_CITIES=[['paris','Paris','à Paris'],['lyon','Lyon','à Lyon'],['mrs','Marseille','à Marseille'],['bdx','Bordeaux','à Bordeaux'],['nice','Nice','à Nice'],['bru','Brussels','à Bruxelles'],['gva','Geneva','à Genève'],
  ['mtl','Montreal','à Montréal'],['ldn','London','à Londres'],['ny','New York','à New York'],['la','Los Angeles','à Los Angeles'],['chi','Chicago','à Chicago'],['tor','Toronto','à Toronto']];
const ME_JOBS=[['teacher','a teacher','professeur','professeure'],['student','a student','étudiant','étudiante'],['doctor','a doctor','médecin','médecin'],['nurse','a nurse','infirmier','infirmière'],
  ['engineer','an engineer','ingénieur','ingénieure'],['programmer','a programmer','développeur','développeuse'],['driver','a driver','chauffeur','chauffeuse'],['cook','a cook','cuisinier','cuisinière'],
  ['builder','a builder','maçon','maçonne'],['seller','a salesperson','vendeur','vendeuse'],['accountant','an accountant','comptable','comptable'],['manager','a manager','responsable','responsable'],
  ['mechanic','a mechanic','mécanicien','mécanicienne'],['farmer','a farmer','agriculteur','agricultrice'],['artist','an artist','artiste','artiste'],['home','a homemaker','homme au foyer','femme au foyer'],
  ['retired','retired','retraité','retraitée'],['unemployed','out of work','sans emploi','sans emploi']];
const ME_WORK=[['office','in an office','dans un bureau'],['home','from home','à la maison'],['hospital','in a hospital','dans un hôpital'],['shop','in a shop','dans un magasin'],['school','at a school','dans une école'],
  ['factory','in a factory','dans une usine'],['warehouse','in a warehouse','dans un entrepôt'],['restaurant','in a restaurant','dans un restaurant'],['bank','in a bank','dans une banque'],['farm','on a farm','dans une ferme'],['university','at a university','dans une université']];
const ME_PARTNER=[['married',"I'm married",['Je suis marié','Je suis mariée']],['single',"I'm single",['Je suis célibataire','Je suis célibataire']],['wife','I have a wife',"J'ai une femme"],
  ['husband','I have a husband',"J'ai un mari"],['gf','I have a girlfriend',"J'ai une copine"],['bf','I have a boyfriend',"J'ai un copain"]];
const ME_KIDS=[['none',"I don't have children","Je n'ai pas d'enfants"],['son','I have a son',"J'ai un fils"],['daughter','I have a daughter',"J'ai une fille"],['sd','I have a son and a daughter',"J'ai un fils et une fille"],
  ['two','I have two children',"J'ai deux enfants"],['three','I have three children',"J'ai trois enfants"],['four','I have four children',"J'ai quatre enfants"]];
const ME_SIBS=[['none',"I don't have brothers or sisters","Je n'ai pas de frères et sœurs"],['brother','I have a brother',"J'ai un frère"],['sister','I have a sister',"J'ai une sœur"],
  ['both','I have a brother and a sister',"J'ai un frère et une sœur"],['brothers','I have two brothers',"J'ai deux frères"],['sisters','I have two sisters',"J'ai deux sœurs"]];
const ME_PETS=[['dog','I have a dog',"J'ai un chien"],['cat','I have a cat',"J'ai un chat"],['both','I have a dog and a cat',"J'ai un chien et un chat"]];
const ME_LIKES=[['read','to read','lire'],['travel','to travel','voyager'],['cook','to cook','cuisiner'],['sport','to work out','faire du sport'],['basketball','to play basketball','jouer au basket'],
  ['football','to play soccer','jouer au foot'],['films','to watch films','regarder des films'],['music','to listen to music','écouter de la musique'],['fish','to fish','pêcher'],['walk','to go for walks','me promener'],
  ['dance','to dance','danser'],['sing','to sing','chanter'],['draw','to draw','dessiner'],['games','to play video games','jouer aux jeux vidéo'],['garden','to garden','jardiner'],['swim','to swim','nager']];
const ME_WHY=[['family','My family is from France','Ma famille vient de France'],['kids','My children speak French','Mes enfants parlent français'],['trip',"I'm going to France",'Je vais en France'],
  ['wife','My wife is French','Ma femme est française'],['husband','My husband is French','Mon mari est français'],['gf','My girlfriend is French','Ma copine est française'],['bf','My boyfriend is French','Mon copain est français'],
  ['friends','My friends are French','Mes amis sont français'],['love','I love France',"J'adore la France"],['languages','I like learning languages',"J'aime apprendre des langues"]];
function meBank(){const b=[['name','My name is…',"Je m'appelle"],['learn',"I'm learning French","J'apprends le français"],['nice','Nice to meet you!','Enchanté !']];
  const gloss=(lt,en)=>{const k=norm(lt);if(!k.includes(' ')&&!GLUE[k])GLUE[k]=en;};
  ME_COUNTRIES.forEach(c=>{b.push(['from-'+c[0],"I'm from "+c[1],'Je viens '+c[2]]);b.push(['live-'+c[0],'I live in '+c[1],"J'habite "+c[3]]);});
  ME_CITIES.forEach(c=>{b.push(['live-'+c[0],'I live in '+c[1],"J'habite "+c[2]]);});
  ME_JOBS.forEach(j=>{b.push(['job-'+j[0]+'-m',"I'm "+j[1],PERS.jobLine(j,'m').slice(0,-1)]);b.push(['job-'+j[0]+'-f',"I'm "+j[1],PERS.jobLine(j,'f').slice(0,-1)]);gloss(j[2],j[1].replace(/^an? /,''));gloss(j[3],j[1].replace(/^an? /,''));});
  ME_WORK.forEach(w=>{b.push(['work-'+w[0],'I work '+w[1],'Je travaille '+w[2]]);});
  [['partner',ME_PARTNER],['kids',ME_KIDS],['sib',ME_SIBS],['pet',ME_PETS],['why',ME_WHY]].forEach(([k,list])=>list.forEach(o=>{
    if(Array.isArray(o[2])){b.push([k+'-'+o[0]+'-m',o[1],o[2][0]]);b.push([k+'-'+o[0]+'-f',o[1],o[2][1]]);}else b.push([k+'-'+o[0],o[1],o[2]]);}));
  ME_LIKES.forEach(l=>{b.push(['like-'+l[0],'I like '+l[1],(/^[aeiouéê]/.test(l[2])?"J'aime ":"J'aime ")+l[2]]);gloss(l[2],l[1]);});
  return b.map(([k,en,lt])=>({id:'me1:'+k,lt,en,alt:[],me:true}));}
const ME_BANK=meBank();const ME_BY={};ME_BANK.forEach(i=>ME_BY[i.id]=i);
/* Before the About me lessons: what's special about talking about yourself in French. */
const ME_TIP='Every sentence here is about <b>you</b>. French never leaves out the "I": it is always <b>Je viens de France</b>, never just "viens". Before a vowel, <b>je</b> shrinks to <b>j\'</b>: <b>j\'habite</b>, <b>j\'ai</b>.<br><br>'+
  'Some words change for women: a man is <b>étudiant</b>, a woman <b>étudiante</b>, and then you hear the t.';

/* Things I can do in real life (each line finishes "I can ..."): lesson ids before the bite-size split, and the conversation that rehearses it. */
const CANDO=/*{CANDO}*/[];

/* ===================== ANSWER FEEDBACK ===================== */
/* Replies that mean the same thing all count (keys are norm()'d). Not across times of day, and not tu for vous. */
const ALSO=/*{ALSO}*/{};
const MARK_SOUND={'ç':'"s" (garçon: gahr-SOHⁿ)','é':'"ay", short (café: kah-FAY)','è':'"eh" (mère: MEHR)','ê':'"eh"','ë':'"eh", said on its own','ï':'"ee", said on its own'};
const WHO_WORDS=[];
function marksNote(g,t){const a=[...g],b=[...t];for(let i=0;i<b.length;i++)if(a[i]!==b[i]){const c=b[i];
    if(t==='à')return 'With its accent <b>à</b> means "at" or "to"; without it, <b>a</b> means "has".';if(t==='où')return 'With its accent <b>où</b> means "where"; without it, <b>ou</b> means "or".';
    if(MARK_SOUND[c])return '<b>'+c+'</b> sounds like '+MARK_SOUND[c]+', so it is not the same as plain <b>'+esc(strip(c))+'</b>.';
    if('âîôûàù'.includes(c))return 'Here <b>'+c+'</b> is written with its accent; it sounds like plain <b>'+esc(strip(c))+'</b>.';
    if('éèêëàâçîïôùû'.includes(a[i]))return 'No accent here: <b>'+esc(c)+'</b>, not <b>'+a[i]+'</b>.';
    return '';}return '';}
/* Says only what is certain: what each word means, or that it goes with a woman or with more than one. */
function endingWhy(g,t,prev){const sg=strip(g),st=strip(t),head='<b>'+esc(g)+'</b> → <b>'+esc(t)+'</b>. ',gg=glossOf(g)||'',gt=glossOf(t)||'';
  if(gg&&gt&&gg!==gt)return head+'<b>'+esc(g)+'</b> means "'+esc(gg)+'", but here you need "'+esc(gt)+'".';
  if(st===sg+'s'||st===sg+'x')return head+'Here it ends in <b>-'+st.slice(-1)+'</b>. You don\'t hear it, but you write it.';
  if(st===sg+'e')return head+'Here it ends in a silent <b>-e</b>.';
  return 'Check the ending: here it is <b>'+esc(t)+'</b>, not <b>'+esc(g)+'</b>.';}

/* ===================== PRONUNCIATION GUIDE ===================== */
const GUIDE_HTML=`<div class="card">
      <h2>Reading "sounds like"</h2>
      <p class="note">Plain English spelling, split into syllables. French gives every syllable the same weight; only the last one of a phrase rings a little, and that is the bolder one. Each spelling below always means the same sound.</p>
      <div class="sounds">
        <div><b>ah</b><span>as in f<i>a</i>ther</span></div>
        <div><b>eh</b><span>as in b<i>e</i>t: <i>mère, lait</i></span></div>
        <div><b>ay</b><span>as in d<i>ay</i>, but short, without gliding: <i>café, parler</i></span></div>
        <div><b>ee</b><span>as in s<i>ee</i>: <i>merci</i></span></div>
        <div><b>oh</b><span>as in g<i>o</i>, but short: <i>eau, hôtel</i></span></div>
        <div><b>oo</b><span>as in m<i>oo</i>n: <i>vous</i></span></div>
        <div><b>ew</b><span>the French u. Say "ee" and round your lips as if to whistle: <i>tu, musée</i></span></div>
        <div><b>uh</b><span>as in th<i>e</i>, lips a little round: <i>je, deux, neuf</i></span></div>
        <div><b>ⁿ</b><span>the vowel before it goes through your nose. Don't say an n: <i>ohⁿ</i> (pont), <i>ahⁿ</i> (France), <i>aⁿ</i> (vin), <i>uhⁿ</i> (un)</span></div>
        <div><b>wah</b><span>how <i>oi</i> is said: <i>croissant, trois</i></span></div>
        <div><b>zh</b><span>as in mea<i>s</i>ure: <i>bonjour, fromage</i></span></div>
        <div><b>r</b><span>made at the back of the throat, like a soft gargle</span></div>
      </div>
    </div>
    <div class="card">
      <h2>French letters</h2>
      <p class="note">A few habits explain most of the spelling.</p>
      <div class="sounds">
        <div><b>-s -t -d -x -z -p</b><span>silent at the end of a word: <i>Paris, huit euros, froid</i>. The letters of "careful" (c, r, f, l) are usually said: <i>avec, neuf</i></span></div>
        <div><b>-e -es</b><span>silent at the end: <i>France, elles</i></span></div>
        <div><b>é è ê</b><span>é is "ay"; è and ê are "eh": <i>été, mère, être</i></span></div>
        <div><b>ç</b><span>always "s": <i>garçon, français, ça</i></span></div>
        <div><b>h</b><span>never said: <i>hôtel, heure</i></span></div>
        <div><b>ch, ph, gn</b><span>"sh", "f" and "ny": <i>château, pharmacie, champagne</i></span></div>
        <div><b>au, eau, ou, oi</b><span>"oh", "oh", "oo" and "wah": <i>beau, vous, moi</i></span></div>
        <div><b>les enfants</b><span>a silent s, x or n wakes up before a vowel and joins the next word: <i>lay zahⁿ-FAHⁿ</i></span></div>
        <div><b>j' l' d'</b><span>je, le, la and de drop their vowel before another one: <i>j'ai, l'hôtel, d'accord</i></span></div>
      </div>
    </div>`;
