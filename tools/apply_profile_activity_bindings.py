"""Keep taught prerequisites and saved unit visits bound to stable personalised cards."""
from pathlib import Path
R=Path(__file__).resolve().parents[1];p=R/'activity-core.js';s=p.read_text(encoding='utf8')
s=s.replace('definitions=new Map(),studyGates=new Map();','definitions=new Map(),studyGates=new Map(),phraseCards=new Map();')
old='definitions.set(d.id,JSON.parse(JSON.stringify(d)));}'
new="const copy=JSON.parse(JSON.stringify(d));definitions.set(d.id,copy);phraseCards.set(d.id,(copy.requiredPhrases||[]).map(text=>ITEMS.filter(i=>i.lt===text)));}"
assert s.count(old)==1;s=s.replace(old,new)
a=s.index('function requirements(id){');b=s.index('\nfunction find(',a)
s=s[:a]+'''// Bind each authored requirement to its cards when registered. About me changes their wording, not their learning records.
function requirements(id){const d=definitions.get(id);if(!d)return {ready:false,missing:[],studyMissing:[],error:'Activity unavailable'};
 const unresolved=(d.requiredPhrases||[]).map((text,index)=>{const bound=phraseCards.get(id)?.[index];return {text,items:bound?.length?bound:ITEMS.filter(i=>i.lt===text)};}).filter(row=>!row.items.some(i=>taught(i)||window.WordamiUnitSkills?.canAssess(id)));
 const missing=unresolved.map(row=>row.items[0]?.lt||row.text),studyMissing=(d.requiredStudy||[]).filter(id=>{try{return studyGates.get(id)?.()!==true;}catch(e){return true;}});
 return {ready:missing.length===0&&studyMissing.length===0,missing,studyMissing,lessons:[...new Set(unresolved.map(row=>row.items[0]?.lesson).filter(Boolean).concat(studyMissing.some(s=>s.startsWith('unit-application-teaching.'))?(UNIT_BY[d.ownerUnit]?.lessons||[]).filter(l=>!l.speak&&crowns(l.id)<1):[]))]};}
''' +s[b:];p.write_text(s,encoding='utf8')
p=R/'unit-application.js';s=p.read_text(encoding='utf8');old='signature=JSON.stringify(phrases),key=';assert s.count(old)==1;s=s.replace(old,"legacySignature=JSON.stringify(phrases),signature='cards-v1:'+JSON.stringify(Object.values(sources).map(i=>i.id)),key=")
s=s.replace('&&s.signature===signature&&','&&(s.signature===signature||s.signature===legacySignature)&&')
assert ')state=s;}catch(e){}' in s;s=s.replace(')state=s;}catch(e){}','){state={...s,signature};if(s.signature!==signature)save();}}catch(e){}');p.write_text(s,encoding='utf8')
p=R/'index.html';s=p.read_text(encoding='utf8');assert "APP_RELEASE='3.174'" in s;s=s.replace("APP_RELEASE='3.174'", "APP_RELEASE='3.175'").replace('const APP_VERSION=246;', 'const APP_VERSION=247;');a=s.index("const WHATS_NEW='");b=s.index('\n',a);s=s[:a]+"const WHATS_NEW='Changing your gender or name now keeps taught activities available. Unit visits and unfinished writing stay with the same learning cards when your profile wording changes.';"+s[b:];p.write_text(s,encoding='utf8')
p=R/'sw.js';s=p.read_text(encoding='utf8').replace('gintaras-shell-v246','gintaras-shell-v247');p.write_text(s,encoding='utf8')
