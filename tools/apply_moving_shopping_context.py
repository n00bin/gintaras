"""Bind only exact independently reviewed moving/shopping art and source-bound metadata."""
import hashlib,json,shutil
from pathlib import Path
R=Path(__file__).resolve().parents[1];O=R/'output/moving-shopping-art-review'
j=json.loads((R/'output/judges/moving-shopping-art-3.178.json').read_text(encoding='utf8'));assert j['status']=='PASS_BOUNDED_ART'
d=json.loads((O/'exports.json').read_text(encoding='utf8'));assert hashlib.sha256((O/'exports.json').read_bytes()).hexdigest()==j['manifest']['sha256']
approved={a['id']:a for a in j['assets']};assert len(approved)==len(d['assets'])==12
for a in d['assets']:
 for key in ['export','native_source','master']:
  spec=approved[a['id']]['files'][key];assert hashlib.sha256((R/spec['path']).read_bytes()).hexdigest()==spec['sha256']
 dest=R/a['candidate_asset'];assert not dest.exists();shutil.copyfile(R/a['export'],dest);a['asset']=a['candidate_asset']
for a in j['reuse']:assert hashlib.sha256((R/a['path']).read_bytes()).hexdigest()==a['sha256']
refs={a['id'].removeprefix('lt-context-'):[a['id']] for a in d['assets']};refs.update({'stock-apples':['lt-market-stock-apples-v2'],'car-object':['es-car'],'sofa-object':['es-sofa'],'jacket-object':['jacket'],'discount-object':['discount'],'thinking':['i-m-thinking','lt-i-m-thinking-female-v1']})
descriptions={a['id'].removeprefix('lt-context-'):a['meaning'] for a in d['assets']};descriptions.update({'stock-apples':'Ask about apple stock, not price.','car-object':'Jonas’s car in the moving practice; no learner driving ability is implied.','sofa-object':'The sofa in the new-flat moving practice.','jacket-object':'The jacket in Inga’s shop.','discount-object':'A possible discount; no numerical rate is supplied.','thinking':'The learner considering this purchase, matching saved gender; not a concluded decision.'})
p=R/'lithuanian-dialogue-context.js';s=p.read_text(encoding='utf8');assert 'movingShoppingApply' not in s;s=s.replace(' numberTimeRoutineApply(by);',' numberTimeRoutineApply(by);\n movingShoppingApply(by);');at=s.index('globalThis.WordamiDialogueCues=');fragment='Object.assign(refs,'+json.dumps(refs,ensure_ascii=False,separators=(',',':'))+');\nObject.assign(descriptions,'+json.dumps(descriptions,ensure_ascii=False,separators=(',',':'))+');\n'+(R/'tools/moving_shopping_context_fragment.js').read_text(encoding='utf8')+'\n';s=s[:at]+fragment+s[at:];p.write_text(s,encoding='utf8')
p=R/'index.html';s=p.read_text(encoding='utf8');assert "APP_RELEASE='3.179'" in s
needle="+(c.live?.retainRoleCue?' lv-role-context':'')";assert s.count(needle)==2;s=s.replace(needle,needle+"+(c.live?.minCueSize?' lv-reviewed-cues':'')")
needle="C.pictureCue=qcPictureCue(k);const chat=$('#stage .chat');";assert needle in s;s=s.replace(needle,needle+"chat.classList.toggle('lv-reviewed-cues',!!k.c.live?.minCueSize);")
at=s.index('.lv-panel p{');s=s[:at]+'''@media(max-height:660px){#stage .chat.lv-context-chat.lv-reviewed-cues .lv-pics img.lv-stairs{height:112px}#stage .chat.lv-context-chat.lv-reviewed-cues .qc-role-visual{height:120px}#stage .chat.lv-context-chat.lv-reviewed-cues .qc-role-visual svg,#stage .chat.lv-context-chat.lv-reviewed-cues .qc-role-visual img{height:112px}}
'''+s[at:]
s=s.replace("APP_RELEASE='3.179'","APP_RELEASE='3.180'").replace('const APP_VERSION=251;','const APP_VERSION=252;');a=s.index("const WHATS_NEW='");b=s.index('\n',a);s=s[:a]+"const WHATS_NEW='Moving-help, market and jacket conversations now use picture/context goals and explicit practice choices, with source-bound shorter replies and optional English help.';"+s[b:];p.write_text(s,encoding='utf8')
p=R/'sw.js';s=p.read_text(encoding='utf8');assert 'gintaras-shell-v251' in s;p.write_text(s.replace('gintaras-shell-v251','gintaras-shell-v252'),encoding='utf8')
d.update(build='3.180/252',approval='art approved with required context; actual app review pending',art_review='output/judges/moving-shopping-art-3.178.json');(O/'bound.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8');print('Bound12 reviewed diagrams and practice/context metadata; app verification pending.')
