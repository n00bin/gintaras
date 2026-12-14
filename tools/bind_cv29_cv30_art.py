"""Bind only the independently reviewed, hash-matched cv29/cv30 art into Lithuanian."""
import hashlib,json,shutil
from pathlib import Path
R=Path(__file__).resolve().parents[1]
O=R/'output/cv29-cv30-art-candidates-3.191'
ART=R/'output/judges/cv29-cv30-art-review-3.192.json'
BASE=R/'output/reference-snapshot-3.191'
assert ART.is_file() and BASE.is_dir()
review=json.loads(ART.read_text(encoding='utf8'))
manifest_path=R/review['manifest']['path'];manifest=json.loads(manifest_path.read_text(encoding='utf8'))
assert review['status']=='PASS_BOUNDED_ART'
assert review['manifest']['sha256']==hashlib.sha256(manifest_path.read_bytes()).hexdigest()
assert len(manifest['assets'])==16 and len(review['assets'])==16
decision={x['id']:x for x in review['assets']};names=[];bound=[]
for item in manifest['assets']:
 assert decision[item['id']]['decision'] in ('PASS_BOUNDED_ART','PASS_BOUNDED_ART_WITH_CONTEXT'),item['id']
 for key in ('master','native_source'):
  spec=decision[item['id']]['files'][key]
  assert spec['path']==item[key] and hashlib.sha256((R/spec['path']).read_bytes()).hexdigest()==spec['sha256'],(item['id'],key)
 export=decision[item['id']]['files']['export']
 assert export['path']==item['export'] and hashlib.sha256((R/export['path']).read_bytes()).hexdigest()==export['sha256'],item['id']
 public=R/item['asset'];assert not public.exists(),public
 public.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(R/export['path'],public)
 digest=hashlib.sha256(public.read_bytes()).hexdigest();assert digest==export['sha256']
 key=item['asset_key'];names.append(key)
 rec=R/'docs/art-direction/dialogue-context-records'/(item['id']+'.json')
 record=json.loads(rec.read_text(encoding='utf8'))
 record.update(review_status='approved',reviewed_sha256=digest,art_review=str(ART.relative_to(R)).replace('\\','/'),meaning=item['meaning'])
 rec.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
 bound.append({**item,'decision':decision[item['id']]['decision'],'public_sha256':digest,'reviewed_sha256':digest})

alts={
 'lake-rain-decline-v1':'Rain cloud above waves crossed out.',
 'accept-not-eaten-v1':'Green check beside an empty plate.',
 'coffee-cup-v1':'Steaming cup with a coffee bean mark.',
 'tea-cake-v1':'Cup with a hanging tea bag and tag beside a slice of cake.',
 'cold-water-going-v1':'Footprint trail approaches cold-water waves beside a thermometer.',
 'sister-joins-agree-v1':'Three figures, a joining arrow and a green check.',
 'station-two-deal-bye-v1':'Fixed station platform and a separate clock showing two; a hand waves.',
 'late-apology-clock-v1':'Clock changes from ten to eleven beside an apology gesture.',
 'reason-forgot-v1':'Calendar reminder beside a thought bubble.',
 'reason-restaurant-location-v1':'Folded map with a restaurant storefront and question bubble.',
 'deny-repair-location-v1':'Cross mark and arrow beside a folded map with a restaurant storefront.',
 'missed-message-v1':'Text message beside a crossed-out eye.',
 'morning-sleep-v1':'Sun over a bed with sleep marks.',
 'ate-already-v1':'Plate with crumbs beside a green check.',
 'not-eaten-yet-v1':'Clock showing eleven before an empty plate.',
 'next-time-apology-v1':'Calendar, forward arrow and apology gesture.'
}
assert set(alts)==set(names)
alts_path=R/'tools/dialogue_cue_alt_text.json';all_alts=json.loads(alts_path.read_text(encoding='utf8'))
for k,v in alts.items():
 assert len(v)<=150
 if k in all_alts: assert all_alts[k]==v,(k,all_alts[k],v)
 all_alts[k]=v
alts_path.write_text(json.dumps(all_alts,ensure_ascii=False,indent=2)+'\n',encoding='utf8')

context=R/'lithuanian-dialogue-context.js';s=context.read_text(encoding='utf8')
assert context.read_bytes()==(BASE/'lithuanian-dialogue-context.js').read_bytes()
assert all(k not in s for k in names)
s=s.replace('diagramNames.push(...["holiday-seaside-v1"','diagramNames.push(...'+json.dumps(names,ensure_ascii=False,separators=(',',':'))+');\ndiagramNames.push(...["holiday-seaside-v1"',1)
s=s.replace('Object.assign(descriptions,{"holiday-seaside-v1"', 'Object.assign(descriptions,'+json.dumps(alts,ensure_ascii=False,separators=(',',':'))+');\nObject.assign(descriptions,{"holiday-seaside-v1"',1)
s=s.replace(' homeHolidayApply(by);',' homeHolidayApply(by);\n lakeLateApply(by);',1)
assert s.count('lakeLateApply(by);')==1
fragment=(R/'tools/cv29_cv30_context_fragment.js').read_text(encoding='utf8')
at=s.index('globalThis.WordamiDialogueCues=')
s=s[:at]+fragment+'\n'+s[at:]
context.write_text(s,encoding='utf8')

# Correct a source hint that incorrectly implies an explicit promise; IDs, answer, and audio stay fixed.
lt=R/'lang/lt.js';l=lt.read_text(encoding='utf8')
old="['m','Gerai! Atsiprašau!','OK! Sorry!','Promise, and say sorry again'"
new="['m','Gerai! Atsiprašau!','OK! Sorry!','Agree about next time, and apologise again'"
assert l.count(old)==1;l=l.replace(old,new,1);lt.write_text(l,encoding='utf8')

index=R/'index.html';s=index.read_text(encoding='utf8')
assert "const APP_RELEASE='3.191';" in s and 'const APP_VERSION=263;' in s
s=s.replace("const APP_RELEASE='3.191';","const APP_RELEASE='3.192';",1).replace('const APP_VERSION=263;','const APP_VERSION=264;',1)
start=s.index("const WHATS_NEW='");end=s.index("';",start+len("const WHATS_NEW='") )
s=s[:start]+"const WHATS_NEW='Your lake-plan and late-arrival conversations now use reviewed image cues and visual choices.'"+s[end:]
index.write_text(s,encoding='utf8')
sw=R/'sw.js';s=sw.read_text(encoding='utf8');assert "gintaras-shell-v263" in s
sw.write_text(s.replace('gintaras-shell-v263','gintaras-shell-v264',1),encoding='utf8')

out=O/'bound.json';out.write_text(json.dumps({
 'build':'3.192/264','status':'BOUND_PENDING_ACTUAL_APP_REVIEW',
 'art_review':str(ART.relative_to(R)).replace('\\','/'),
 'manifest':str(manifest_path.relative_to(R)).replace('\\','/'),
 'manifest_sha256':hashlib.sha256(manifest_path.read_bytes()).hexdigest(),
 'assets':bound,'conversations':['cv29','cv30'],
 'learner_reply_image_ids':[x['source_binding'] for x in review['assets'] if x.get('source_binding')],
 'actors_gender_neutral':True,'choice_art_only':True,
 'caption_contract':'Image cues precede replies in story and spaced Quick chat; essential captions identify communicative intent without supplying a target-language sentence. English help remains opt-in where the existing scaffold allows.',
 'preserved_full_native_models':True,'preserved_CEFR_FSRS_progress':True
},ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps({'build':'3.192/264','bound_assets':len(bound),'status':'BOUND_PENDING_ACTUAL_APP_REVIEW'}))
