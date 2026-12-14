"""Bind the independently approved cv27/cv7/cv6 cue batch to build 3.187."""
import hashlib,json,re,shutil
from pathlib import Path

R=Path(__file__).resolve().parents[1]
O=R/'output/home-weekend-art-review-v6'
ART=R/'output/judges/home-weekend-context-art-v6-3.186.json'
BASE=R/'output/reference-snapshot-3.186'
assert ART.is_file() and BASE.is_dir()
review=json.loads(ART.read_text(encoding='utf8'))
manifest_path=R/review['manifest']['path'];manifest=json.loads(manifest_path.read_text(encoding='utf8'))
assert review['status']=='PASS_BOUNDED_ART_WITH_CONTEXT' and review['manifest']['sha256']==hashlib.sha256(manifest_path.read_bytes()).hexdigest()
assert manifest['status']=='PRIVATE_ART_REVIEW_CANDIDATES' and len(review['assets'])==len(manifest['assets'])==28
decisions={x['id']:x for x in review['assets']};assert len(decisions)==28
names=[];descriptions={};bound=[]
for item in manifest['assets']:
    assert item['id'] in decisions and decisions[item['id']]['decision']=='PASS_BOUNDED_ART_WITH_CONTEXT'
    decision=decisions[item['id']]
    for key in ('export','native_source','master'):
        spec=decision['files'][key];path=R/spec['path']
        assert hashlib.sha256(path.read_bytes()).hexdigest()==spec['sha256']
    assert item['export_sha256']==decision['files']['export']['sha256']
    name=item['id'].removeprefix('lt-dialogue-');asset=item['asset']
    target=R/asset;assert not target.exists();target.parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(R/item['export'],target)
    assert hashlib.sha256(target.read_bytes()).hexdigest()==item['export_sha256']
    names.append(name);descriptions[name]=item['meaning']
    bound.append({**item,'decision':decision['decision'],'source_binding':decision['source_binding'],'public_sha256':hashlib.sha256(target.read_bytes()).hexdigest()})

context=R/'lithuanian-dialogue-context.js';s=context.read_text(encoding='utf8')
assert context.read_bytes()==(BASE/'lithuanian-dialogue-context.js').read_bytes()
assert all(name not in s for name in names)
s=s.replace('const diagram=name=>',"diagramNames.push(..."+json.dumps(names,ensure_ascii=False,separators=(',',':'))+");\nObject.assign(descriptions,"+json.dumps(descriptions,ensure_ascii=False,separators=(',',':'))+");\nconst diagram=name=>",1)
assert s.count('trainContextApply(by);')==1
s=s.replace('trainContextApply(by);','trainContextApply(by);\n homeWeekendApply(by);',1)
at=s.index('globalThis.WordamiDialogueCues=')
fragment=(R/'tools/home_weekend_context_fragment.js').read_text(encoding='utf8')
s=s[:at]+fragment+'\n'+s[at:]
context.write_text(s,encoding='utf8')

index=R/'index.html';s=index.read_text(encoding='utf8')
assert "const APP_RELEASE='3.186';" in s and 'const APP_VERSION=258;' in s
s=s.replace("const APP_RELEASE='3.186';","const APP_RELEASE='3.187';",1).replace('const APP_VERSION=258;','const APP_VERSION=259;',1)
start=s.index("const WHATS_NEW='");end=s.index("';",start+len("const WHATS_NEW='"))
s=s[:start]+"const WHATS_NEW='Three Lithuanian conversations now use scene pictures as speaking cues, with distinct image choices, the original full reply models and optional English help intact.'"+s[end:]
index.write_text(s,encoding='utf8')

sw=R/'sw.js';s=sw.read_text(encoding='utf8');assert "gintaras-shell-v258" in s;s=s.replace('gintaras-shell-v258','gintaras-shell-v259',1);sw.write_text(s,encoding='utf8')
out=O/'bound.json';assert not out.exists()
out.write_text(json.dumps({'build':'3.187/259','status':'BOUND_PENDING_ACTUAL_APP_REVIEW','art_review':str(ART.relative_to(R)).replace('\\','/'),'manifest':str(manifest_path.relative_to(R)).replace('\\','/'),'assets':bound,'outgoing_line_ids':['cv27:1','cv27:3','cv27:5','cv27:8o0','cv27:8o1','cv27:10','cv27:12','cv27:14o0','cv27:14o1','cv27:16','cv27:18','cv7:1','cv7:3o0','cv7:3o1','cv7:5o0','cv7:5o1','cv7:5o2','cv7:7','cv7:9','cv7:11','cv6:1','cv6:3','cv6:5o0','cv6:5o1','cv6:5o1-1','cv6:6','cv6:8','cv6:11'],'preserved_full_native_models':True,'picture_cues_are_primary_hints':'Generic What do you say? and native source remain; full English model stays behind explicit help.'},ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps({'build':'3.187/259','bound_assets':len(bound),'status':'BOUND_PENDING_ACTUAL_APP_REVIEW'}))
