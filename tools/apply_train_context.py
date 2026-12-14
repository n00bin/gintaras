"""Bind only exact reviewed train diagrams; retain native speech and progress."""
import hashlib,json,shutil
from pathlib import Path
R=Path(__file__).resolve().parents[1];O=R/'output/train-context-art-review'
j=json.loads((R/'output/judges/train-context-art-3.183.json').read_text(encoding='utf8'))
assert j['status']=='PASS_BOUNDED_ART'
d=json.loads((O/'exports.json').read_text(encoding='utf8'))
assert hashlib.sha256((O/'exports.json').read_bytes()).hexdigest()==j['manifest']['sha256']
approved={a['id']:a for a in j['assets']};assert len(approved)==len(d['assets'])==7
for a in d['assets']:
 for key in ['export','native_source','master']:
  spec=approved[a['id']]['files'][key];assert hashlib.sha256((R/spec['path']).read_bytes()).hexdigest()==spec['sha256']
 dest=R/a['candidate_asset'];assert not dest.exists();shutil.copyfile(R/a['export'],dest);a['asset']=a['candidate_asset']
for a in j['reuse']:assert hashlib.sha256((R/a['path']).read_bytes()).hexdigest()==a['sha256']
descriptions={
 'train-seat-permission-v1':'Empty seat with a check mark and arrow toward it.',
 'train-fatigue-why-v1':'Tired-looking face beside a question mark.',
 'train-workplace-question-v2':'Briefcase beside a location pin containing a question mark.',
 'train-job-search-v1':'Briefcase below a magnifying glass containing a question mark.',
 'train-interesting-work-v1':'Briefcase beneath a star and small sparkles.',
 'train-work-finish-question-v1':'Briefcase, end marker and clock containing a question mark; no hour is shown.',
 'train-stop-farewell-v1':'Train beside a platform sign and positive speech bubble.'
}
refs={a['id'].removeprefix('lt-context-'):[a['id']] for a in d['assets']}
assert refs.keys()==descriptions.keys()
p=R/'lithuanian-dialogue-context.js';s=p.read_text(encoding='utf8');assert 'trainContextApply' not in s
s=s.replace(' luggageFamilyApply(by);',' luggageFamilyApply(by);\n trainContextApply(by);')
at=s.index('globalThis.WordamiDialogueCues=')
fragment='Object.assign(refs,'+json.dumps(refs,ensure_ascii=False,separators=(',',':'))+');\nObject.assign(descriptions,'+json.dumps(descriptions,ensure_ascii=False,separators=(',',':'))+');\n'+(R/'tools/train_context_fragment.js').read_text(encoding='utf8')+'\n'
s=s[:at]+fragment+s[at:];p.write_text(s,encoding='utf8')
p=R/'tools/dialogue_cue_alt_text.json';alts=json.loads(p.read_text(encoding='utf8'));assert len(alts)==118 and not any(k in alts for k in descriptions);alts.update(descriptions);p.write_text(json.dumps(alts,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
p=R/'index.html';s=p.read_text(encoding='utf8');assert "APP_RELEASE='3.183'" in s
s=s.replace("APP_RELEASE='3.183'","APP_RELEASE='3.184'").replace('const APP_VERSION=255;','const APP_VERSION=256;')
a=s.index("const WHATS_NEW='");b=s.index('\n',a);s=s[:a]+"const WHATS_NEW='The train conversation now uses picture/context intentions, saved work/study roles and clear unknown-time cues. The duration reply keeps its optional explanation after reading or a meaning reveal.';"+s[b:];p.write_text(s,encoding='utf8')
p=R/'sw.js';s=p.read_text(encoding='utf8');assert 'gintaras-shell-v255' in s;p.write_text(s.replace('gintaras-shell-v255','gintaras-shell-v256'),encoding='utf8')
d.update(build='3.184/256',approval='conditional artwork approved; actual app review pending',art_review='output/judges/train-context-art-3.183.json',caption_contract=j['required_visible_caption_contract'])
(O/'bound.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8');print('Bound seven reviewed train diagrams; app review remains pending.')
