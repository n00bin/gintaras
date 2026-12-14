"""Apply the reviewed source-bound preparation candidate; no learner data migration."""
from pathlib import Path
import shutil
ROOT=Path(__file__).resolve().parents[1]
p=ROOT/'index.html';s=p.read_text(encoding='utf8')
assert "const APP_RELEASE='3.169';" in s
start=s.index('function newInLine(lt,c)');end=s.index('function theirLine(ln)',start)
s=s[:start]+'''// Preparation is scoped to an authored partner line and completed chapter exposure.
function partnerPreparation(w,c,lineId){const ln=(c?.all||[]).find(l=>l.id===lineId&&l.kind==='p');if(!ln||!norm(ln.lt).split(' ').includes(w))return null;return globalThis.WordamiPartnerPreparation?.get(LANG.code,c.id,lineId,w)||null;}
function conversationGlossKnown(w,c,lineId){const entry=partnerPreparation(w,c,lineId);return !!(entry&&convDone(c.id)&&(entry.kind==='greeting'||!WORD_ITEMS?.[w]?.length));}
function newInLine(lt,c,lineId){lineId=lineId||(c?.all||[]).find(l=>l.kind==='p'&&l.lt===lt)?.id;const names=lineNames(),vocs=nameVocs(c);return lt.split(/\\s+/).map(t=>t.replace(/^[¿¡"(]+|[.,!?…:;")]+$/g,'')).filter(t=>{const w=norm(t),entry=partnerPreparation(w,c,lineId);
  if(entry?.kind==='greeting')return !conversationGlossKnown(w,c,lineId);
  return w&&/\\p{L}/u.test(w)&&(vocs.has(w)&&!S.vocTip||!names.has(w)&&!knownWord(w)&&!conversationGlossKnown(w,c,lineId));});}
function newGloss(t,c,lineId){const entry=partnerPreparation(norm(t),c,lineId);if(entry?.kind==='greeting')return entry.meaning;const v=nameVocs(c).get(norm(t));return v||entry?.meaning||glossOf(t);}
''' +s[end:]
s=s.replace('newInLine(ln.lt,CV.c)','newInLine(ln.lt,CV.c,ln.id)').replace('newGloss(m[1],CV.c)','newGloss(m[1],CV.c,ln.id)').replace('newInLine(l.lt,c)','newInLine(l.lt,c,l.id)').replace('newGloss(t,c)]','newGloss(t,c,l.id)]').replace('newInLine(k.they.lt,k.c)','newInLine(k.they.lt,k.c,k.they.id)')
s=s.replace("const APP_RELEASE='3.169';","const APP_RELEASE='3.170';").replace('const APP_VERSION=241;','const APP_VERSION=242;')
a=s.index("const WHATS_NEW='");b=s.index('\n',a)
s=s[:a]+"const WHATS_NEW='Conversation practice now recognises already explained partner words after chapter completion. Greetings use their conversational meaning, with male and female forms kept distinct.';"+s[b:]
s=s.replace('<script src="lithuanian-dialogue-audio.js"></script>','<script src="lithuanian-dialogue-audio.js"></script>\n<script src="lithuanian-partner-preparation.js"></script>')
p.write_text(s,encoding='utf8')
p=ROOT/'sw.js';s=p.read_text(encoding='utf8').replace('gintaras-shell-v241','gintaras-shell-v242').replace("CORE.push('lithuanian-dialogue-audio.js');","CORE.push('lithuanian-dialogue-audio.js','lithuanian-partner-preparation.js');");p.write_text(s,encoding='utf8')
shutil.copyfile(ROOT/'output/partner-preparation-candidate/lithuanian-partner-preparation.js',ROOT/'lithuanian-partner-preparation.js')
