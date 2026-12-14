"""Record Lithuanian-first scope, reviewed assets, checks and unfinished reference work."""
import hashlib,html,json,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
stem=ROOT/'docs/art-direction/lithuanian-reference-2026-11-28'
bindings=json.loads(subprocess.check_output(['node','-e',"require('./lithuanian-learner-art.js');console.log(JSON.stringify(WordamiLithuanianArt.bindings))"],cwd=ROOT,text=True))
verification=json.loads((ROOT/'output/lithuanian-learner-art-3.139/verification.json').read_text(encoding='utf8'))
assert verification['passed']
records=[]
for path in sorted((ROOT/'docs/art-direction/lt-learner-records').glob('*.json')):
    r=json.loads(path.read_text(encoding='utf8'))
    assert r['review_status']=='approved' and r['reviewed_sha256']==hashlib.sha256((ROOT/r['asset']).read_bytes()).hexdigest(),r['id']
    records.append(r)
assert len(records)==18 and len(bindings)==21
source_files=['index.html','lithuanian-learner-art.js','learner-art.js','sw.js','lang/lt.js','lang/es.js','learning-design.js','activity-core.js','course-path.js','unit-progress.js']
hashes={name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in source_files}
judges={}
for role in ['new-user','product']:
    report=json.loads((ROOT/f'output/judges/{role}-judge-3.139.json').read_text(encoding='utf8'))
    e=report.get('evidence',{})
    evidence=report.get('source_hashes') or report.get('source_hashes_sha256') or e.get('source_hashes_sha256') or e.get('source_sha256') or {}
    if 'before' in evidence:
        assert evidence['before']==evidence['after'],role
        evidence=evidence['after']
    assert all(name in evidence for name in ['index.html','lithuanian-learner-art.js','sw.js']),role
    for name,digest in evidence.items():assert name in hashes and hashes[name]==digest.lower(),name
    judges[role]=report
inventory=json.loads((ROOT/'output/lithuanian-learner-art/inventory.json').read_text(encoding='utf8'))
for row in inventory:
    row['status']='covered-in-3.139' if row['id'] in bindings else 'existing-gender-aware-profession' if row['id'] in ['u20b-1:1','u20b-1:2'] else 'pending-review-or-repair'
old=json.loads((ROOT/'output/bilingual-image-audit/inventory.json').read_text(encoding='utf8'))['languages']['lt']
result={'date':'2026-11-28','release':'3.139','build':211,'reference_language':'lt','other_language_expansion':'deferred until the Lithuanian reference is reviewed','lithuanian_complete':False,
    'deployment':'Local files; not deployed.','source_sha256':hashes,
    'this_batch':{'reviewed_new_assets':18,'stable_bound_ids':21,'known_missing_feminine_pictures':['nut allergy','No, I am American','tired but happy'],
        'method':'Built-in image_gen edits; existing production exporter; stable learner IDs mapped after inflection. Original male assets are preserved.',
        'scope':'Early Lithuanian learning/food meanings plus selected personal phrases and three conversation variants. This is not a full Lithuanian course approval.'},
    'protected_systems':['CEFR progression','spaced repetition and session builder','saved course progress','published IDs','course words and recorded-audio mappings','named cast and third-person vocabulary'],
    'remaining_work':[
        {'priority':1,'task':'Finish remaining Lithuanian first-person artwork and personal name/origin cues','pending_candidate_rows':sum(r['status']=='pending-review-or-repair' for r in inventory),'note':'Candidate rows include object/relationship cases needing role review; the count is not a count of required new images.'},
        {'priority':2,'task':'Repair family-relationship readability and frequency/abstract meaning cues at actual card sizes.'},
        {'priority':3,'task':'Extend storybook scenes through Lithuanian in course order, with learner variants, branches, resume and offline checks.','currently_illustrated':[c['id'] for c in old['conversations'] if c['live'] or c['picturePanels']],'conversation_count':len(old['conversations'])},
        {'priority':4,'task':'Extend the varied, image-led teaching structure beyond the optional Unit 1 pilot. Verify listening, reading, spoken production, interaction and changed-context use without a fixed answer pattern.'},
        {'priority':5,'task':'Run judge reviews for each finished unit and collect real learner recall/transfer feedback before copying the structure into other languages.'}
    ],
    'reference_acceptance':['Visual cues support the intended meaning; English translations remain optional help.','Male/female learner settings work without changing explicit named or third-person roles.','Listening, reading, speaking and interaction have varied tasks with taught vocabulary.','Checks distinguish interpreting meaning from memorizing task order, and assistance is recorded honestly.','Saved visits, changed-context practice and delayed checks remain usable offline where supported.','CEFR progression and spaced review remain intact.'],
    'candidate_inventory':inventory,'assets':records,'verification':verification,'judges':judges,
    'limits':['This batch does not finish Lithuanian or demonstrate fluency/long-term retention.','AI judge and headless browser evidence is bounded; real learner/native-language review remains necessary.','Other languages retain their existing behavior; no new Spanish teaching or story content was authored.']}
json_path=Path(str(stem)+'.json');html_path=Path(str(stem)+'.html')
json_path.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
esc=lambda v:html.escape(str(v),quote=True)
def render(v):
    if isinstance(v,dict):return '<dl>'+''.join('<dt>'+esc(k.replace('_',' '))+'</dt><dd>'+render(x)+'</dd>' for k,x in v.items())+'</dl>'
    if isinstance(v,list):return '<ul>'+''.join('<li>'+render(x)+'</li>' for x in v)+'</ul>'
    return esc(v)
parts=['<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Lithuanian reference course progress</title>',
    '<style>body{max-width:1100px;margin:24px auto;padding:18px;background:#f1f5f2;color:#17342e;font:16px/1.5 system-ui}section{padding:20px;margin:18px 0;background:white;border:1px solid #cbdad0;border-radius:14px}dt{font-weight:700;margin-top:12px}dd{margin-left:14px;overflow-wrap:anywhere}img{max-width:100%}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:15px}.grid img{height:200px;width:100%;object-fit:contain}summary{font-weight:700;cursor:pointer}li{margin:8px 0}a{color:#13644c}</style>',
    '<h1>Lithuanian first: reference course progress</h1><p>28 November 2026 · Local 3.139 / build 211 · Lithuanian is not yet complete</p>',
    '<section><h2>Current batch</h2>'+render(result['this_batch'])+'<h2>Protected systems</h2>'+render(result['protected_systems'])+'</section>',
    '<section><h2>Remaining Lithuanian work</h2>'+render(result['remaining_work'])+'<h2>Reference acceptance</h2>'+render(result['reference_acceptance'])+'</section>',
    '<section><h2>18 reviewed female learner images</h2><div class="grid">']
for r in records:parts.append('<article><img src="../../'+esc(r['asset'])+'" alt="'+esc(r['id'])+'"><p>'+esc(r['id'])+'</p><details><summary>Exact generation prompt and review</summary>'+render(r)+'</details></article>')
parts.append('</div></section>')
for role,report in judges.items():parts.append('<section><h2>'+esc(role.title())+' judge</h2>'+render(report)+'</section>')
parts.extend(['<section><h2>Verification</h2>'+render(verification)+'</section>',
    '<section><h2>Limits</h2>'+render(result['limits'])+'</section><details><summary>Candidate inventory and exact source hashes</summary>'+render(inventory)+render(hashes)+'</details>',
    '<p><a href="'+json_path.name+'">Full JSON evidence, prompts and remaining queue</a></p></html>'])
html_path.write_text('\n'.join(parts),encoding='utf8')
print(json.dumps({'report':html_path.relative_to(ROOT).as_posix(),'pending_candidate_rows':result['remaining_work'][0]['pending_candidate_rows'],'lithuanian_complete':False}))
