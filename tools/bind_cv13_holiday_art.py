"""Bind the eight art-judge-approved cv13 SVG/WebP assets into the app."""
import hashlib,json,re,shutil
from pathlib import Path
R=Path(__file__).resolve().parents[1]
O=R/'output/cv13-holiday-art-candidates-3.190'
ART=R/'output/judges/cv13-holiday-art-final-3.190.json'
BASE=R/'output/reference-snapshot-3.190'
assert ART.is_file() and BASE.is_dir()
review=json.loads(ART.read_text(encoding='utf8'));manifest_path=R/review['manifest']['path'];manifest=json.loads(manifest_path.read_text(encoding='utf8'))
assert review['status']=='PASS_BOUNDED_ART' or review['status']=='PASS_BOUNDED_ART_WITH_CONTEXT'
assert review['manifest']['sha256']==hashlib.sha256(manifest_path.read_bytes()).hexdigest()
assert len(manifest['assets'])==8 and len(review['assets'])==8
decision={x['id']:x for x in review['assets']};names=[];meanings={};bound=[]
for item in manifest['assets']:
 assert decision[item['id']]['decision'] in ('PASS_BOUNDED_ART','PASS_BOUNDED_ART_WITH_CONTEXT'),item['id']
 for key in ('master','native_source'):
  spec=decision[item['id']]['files'][key];assert hashlib.sha256((R/spec['path']).read_bytes()).hexdigest()==spec['sha256'],key
 export=decision[item['id']]['files']['export'];assert hashlib.sha256((R/export['path']).read_bytes()).hexdigest()==export['sha256']
 public=R/item['asset'];assert not public.exists();public.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(R/export['path'],public)
 digest=hashlib.sha256(public.read_bytes()).hexdigest();assert digest==export['sha256']
 key=item['asset_key'];names.append(key);meanings[key]=item['meaning']
 rec=R/'docs/art-direction/dialogue-context-records'/(item['id']+'.json');record=json.loads(rec.read_text(encoding='utf8'))
 record.update(review_status='approved',reviewed_sha256=digest,art_review=str(ART.relative_to(R)).replace('\\','/'),meaning=item['meaning'])
 rec.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
 bound.append({**item,'decision':decision[item['id']]['decision'],'public_sha256':digest,'reviewed_sha256':digest})

alts_path=R/'tools/dialogue_cue_alt_text.json';alts=json.loads(alts_path.read_text(encoding='utf8'))
alts.update({
 'holiday-seaside-v1':'Sun, waves and a travel suitcase.',
 'visit-friends-v1':'Doorway with a visitor approaching two people.',
 'one-week-v1':'Calendar with seven highlighted day spaces.',
 'no-train-choose-bus-v1':'Train crossed out beside a selected bus.',
 'invite-yes-fun-v1':'Smiling pair with a check mark and star.',
 'invite-think-v1':'Person beside a thought bubble and calendar.',
 'tomorrow-work-v1':'Calendar advances one marked day above a briefcase.',
 'good-luck-bye-v1':'Star followed by a person raising an open hand to wave.'
})
assert all(len(alts[k])<=150 for k in names)
alts_path.write_text(json.dumps(alts,ensure_ascii=False,indent=2)+'\n',encoding='utf8')

context=R/'lithuanian-dialogue-context.js';s=context.read_text(encoding='utf8');assert context.read_bytes()==(BASE/'lithuanian-dialogue-context.js').read_bytes()
assert all(k not in s for k in names)
alt_map={k:alts[k] for k in names}
prefix='diagramNames.push(...'+json.dumps(names,ensure_ascii=False,separators=(',',':'))+');\n'
s=s.replace('const diagram=name=>',prefix+'const diagram=name=>',1)
desc='Object.assign(descriptions,'+json.dumps(alt_map,ensure_ascii=False,separators=(',',':'))+');\n'
at=s.index('function image(key,g)');s=s[:at]+desc+s[at:]
fragment=(R/'tools/cv13_holiday_context_fragment.js').read_text(encoding='utf8')
assert s.count('homeWeekendApply(by);')==1
s=s.replace('homeWeekendApply(by);','homeWeekendApply(by);\n homeHolidayApply(by);',1)
at=s.index('globalThis.WordamiDialogueCues=')
s=s[:at]+fragment+'\n'+s[at:]
context.write_text(s,encoding='utf8')

index=R/'index.html';s=index.read_text(encoding='utf8');assert "const APP_RELEASE='3.190';" in s and 'const APP_VERSION=262;' in s
s=s.replace("const APP_RELEASE='3.190';","const APP_RELEASE='3.191';",1).replace('const APP_VERSION=262;','const APP_VERSION=263;',1)
start=s.index("const WHATS_NEW='");end=s.index("';",start+len("const WHATS_NEW='"))
s=s[:start]+"const WHATS_NEW='Your holiday plans now use eight reviewed image cues, including a clearer invitation choice and tomorrow-work visual.'"+s[end:]
index.write_text(s,encoding='utf8')
sw=R/'sw.js';s=sw.read_text(encoding='utf8');assert "gintaras-shell-v262" in s;s=s.replace('gintaras-shell-v262','gintaras-shell-v263',1);sw.write_text(s,encoding='utf8')
out=O/'bound.json';out.write_text(json.dumps({'build':'3.191/263','status':'BOUND_PENDING_ACTUAL_APP_REVIEW','art_review':str(ART.relative_to(R)).replace('\\','/'),'manifest':str(manifest_path.relative_to(R)).replace('\\','/'),'manifest_sha256':hashlib.sha256(manifest_path.read_bytes()).hexdigest(),'assets':bound,'conversation':'cv13','outgoing_line_ids':['cv13:1','cv13:3','cv13:5','cv13:7','cv13:9o0','cv13:9o1','cv13:11','cv13:13'],'preserved_full_native_models':True,'question_answer_source_audio_corrected_at':'3.190/262','caption_contract':'Visible functional goals complete the picture meaning without showing English response sentences.'},ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps({'build':'3.191/263','bound_assets':len(bound),'status':'BOUND_PENDING_ACTUAL_APP_REVIEW'}))
