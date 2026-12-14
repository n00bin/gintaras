"""Bind exact private-art approvals and finite suitcase/family context; preserve native data."""
import json,hashlib,shutil
from pathlib import Path
R=Path(__file__).resolve().parents[1];O=R/'output/luggage-family-art-review';j=json.loads((R/'output/judges/luggage-family-art-3.181.json').read_text(encoding='utf8'));assert j['status']=='PASS_BOUNDED_ART'
d=json.loads((O/'exports.json').read_text(encoding='utf8'));assert hashlib.sha256((O/'exports.json').read_bytes()).hexdigest()==j['manifest']['sha256'];approved={a['id']:a for a in j['assets']};assert len(approved)==len(d['assets'])==18
for a in d['assets']:
 for key in ['export','native_source','master']:
  spec=approved[a['id']]['files'][key];assert hashlib.sha256((R/spec['path']).read_bytes()).hexdigest()==spec['sha256']
 dest=R/a['candidate_asset'];assert not dest.exists();shutil.copyfile(R/a['export'],dest);a['asset']=a['candidate_asset']
for a in j['reuse']:assert hashlib.sha256((R/a['path']).read_bytes()).hexdigest()==a['sha256']
refs={a['id'].removeprefix('lt-context-'):[a['id']] for a in d['assets']};refs['personal-name']=['lt-personal-name-v1'];desc={a['id'].removeprefix('lt-context-'):a['meaning'] for a in d['assets']};desc['personal-name']='Your current saved name; the blank badge does not supply a fixed name or learner appearance.'
p=R/'lithuanian-dialogue-context.js';s=p.read_text(encoding='utf8');assert 'luggageFamilyApply' not in s;s=s.replace(' movingShoppingApply(by);',' movingShoppingApply(by);\n luggageFamilyApply(by);');at=s.index('globalThis.WordamiDialogueCues=');fragment='Object.assign(refs,'+json.dumps(refs,ensure_ascii=False,separators=(',',':'))+');\nObject.assign(descriptions,'+json.dumps(desc,ensure_ascii=False,separators=(',',':'))+');\n'+(R/'tools/luggage_family_context_fragment.js').read_text(encoding='utf8')+'\n';s=s[:at]+fragment+s[at:];p.write_text(s,encoding='utf8')
p=R/'index.html';s=p.read_text(encoding='utf8');assert "APP_RELEASE='3.181'" in s;needle='essential=[beat?.[2]?beat[1]:null,role?.context]';assert needle in s;s=s.replace(needle,'essential=[!role?.replaceBeatContext&&beat?.[2]?beat[1]:null,role?.context]')
at=s.index('.lv-panel p{');s=s[:at]+'''.choice-visual .role-choice-label{display:block;font-size:12px;line-height:1.15;margin-top:2px;white-space:normal}.qc-role-visual .role-choice-label{display:none}
'''+s[at:];s=s.replace("APP_RELEASE='3.181'","APP_RELEASE='3.182'").replace('const APP_VERSION=253;','const APP_VERSION=254;');a=s.index("const WHATS_NEW='");b=s.index('\n',a);s=s[:a]+"const WHATS_NEW='Lost-luggage and family-photo conversations now use reviewed picture intentions, explicit owners and fictional practice roles. More source-bound shorter replies work with optional English help.';"+s[b:];p.write_text(s,encoding='utf8')
p=R/'sw.js';s=p.read_text(encoding='utf8');assert 'gintaras-shell-v253' in s;p.write_text(s.replace('gintaras-shell-v253','gintaras-shell-v254'),encoding='utf8')
d.update(build='3.182/254',approval='conditional artwork approved; actual app captions/roles/recovery review pending',art_review='output/judges/luggage-family-art-3.181.json',caption_contract=j['required_visible_caption_contract']);(O/'bound.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8');print('Bound18reviewed luggage/family diagrams; actual app verification pending. Train remains deferred.')
