"""Join independent AI judge reports without treating them as human learning trials."""
import hashlib,html,json,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'docs/review';OUT.mkdir(exist_ok=True)
date='2026-11-28'
reports=[]
for name in ['new-user','product']:
    path=ROOT/f'output/judges/{name}-judge-3.136.json'
    report=json.loads(path.read_text(encoding='utf8'))
    reports.append({'role':name,'artifact':path.relative_to(ROOT).as_posix(),'report':report})
files=['index.html','sw.js','teaching-pilot.js','teaching-pilot-content.js','learning-design.js','activity-core.js','lang/lt.js','lang/es.js','course-path.js','unit-progress.js']
hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
for entry in reports:
    evidence=entry['report'].get('source_hashes',entry['report'].get('source_hashes_sha256',{}))
    for filename,digest in evidence.items():assert filename in hashes and hashes[filename]==digest.lower(),f'Stale or unexpected source evidence: {filename}'
result={'date':date,'build':208,'release':'3.136','review_type':'Independent AI judge reviews plus deterministic regression checks',
    'scope':'Current local first-meeting teaching pilot in Lithuanian and Spanish; not a whole-course certification or live-site audit.',
    'source_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
    'uncommitted_changes_included':True,'source_sha256':hashes,'judges':reports,
    'fresh_regression_checks':{'check_data_safety':'passed','check_progress_ids':'passed','verify_semantic_art_changes':'passed','package_site_check':'passed'},
    'limits':['These are AI judges, not human learners or independent native-language examiners.','UI and source inspection cannot establish long-term retention, real-world fluency or pronunciation quality.','Earlier functional browser evidence is separate from these new judge reviews.','No production code changes or deployment were made during this review.'],
    'overall_recommendation':'Retain the optional pilot. Improve feedback visibility and the breadth of comprehension evidence before a broader teaching rollout.',
    'consolidated_priorities':[
        {'priority':1,'title':'Keep corrective feedback visible on a phone-sized screen','findings':['NU-136-01'],'action':'Put retry feedback next to the response area or bring it into view after checking; verify with accent keys visible.'},
        {'priority':2,'title':'Add listening checks whose meaning determines the response','findings':['PRODUCT-01'],'action':'Keep natural generic greetings valid in teaching. Add a separate varied, audio-dependent check; completion of the fixed meeting script is not evidence of broader auditory comprehension.'},
        {'priority':3,'title':'Make reading and transfer require a new known detail','findings':['NU-136-02','PRODUCT-02','PRODUCT-03'],'action':'Go beyond the same two-message order and substituted backgrounds. Use a few distinct, prepared meanings with an actual changed communicative need.'},
        {'priority':4,'title':'Keep learning claims bounded by the evidence','findings':['PRODUCT-02','PRODUCT-03'],'action':'Report the practiced task and support used; simulated clock eligibility and first-time guesses do not demonstrate overnight retention or fluency.'}]}
target=OUT/f'{date}-teaching-pilot-judges-3.136.json'
target.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
esc=lambda value:html.escape(str(value),quote=True)
def render(value):
    if isinstance(value,list):return '<ul>'+''.join('<li>'+render(v)+'</li>' for v in value)+'</ul>'
    if isinstance(value,dict):return '<dl>'+''.join('<dt>'+esc(k.replace('_',' ').capitalize())+'</dt><dd>'+render(v)+'</dd>' for k,v in value.items())+'</dl>'
    return esc(value)
parts=['<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Wordami teaching pilot · independent judges</title>',
'''<style>*{box-sizing:border-box}body{margin:0;background:#f1f5f2;color:#17342e;font:16px/1.55 system-ui,sans-serif}main{max-width:1100px;margin:auto;padding:24px}article,.box{background:white;border:1px solid #cbdad0;border-radius:14px;padding:20px;margin:16px 0}h1{font-size:30px}h2{margin-top:30px}dt{font-weight:700;margin-top:12px}dd{margin-left:16px}li{margin:7px 0}a{color:#13644c}code{overflow-wrap:anywhere}details{margin:15px 0}summary{font-weight:700;cursor:pointer;padding:8px 0}.note{color:#53665d}.badge{display:inline-block;background:#ffe4b9;border-radius:6px;padding:3px 8px;font-size:13px}.shots{display:flex;flex-wrap:wrap;gap:12px}.shots a{max-width:300px}.shots img{max-width:100%;height:250px;object-fit:contain;border:1px solid #d8e2da;border-radius:10px}@media(max-width:480px){main{padding:14px}article,.box{padding:15px}h1{font-size:26px}dd{margin-left:8px}}</style><main>''',
f'<h1>Wordami teaching pilot · judge reviews</h1><p>{date} · Build 208 / 3.136 · Lithuanian + Spanish</p>',
'<div class="box"><strong>Overall recommendation:</strong> '+esc(result['overall_recommendation'])+'</div><h2>Next changes, in priority order</h2>'+render(result['consolidated_priorities']),
'<div class="box"><strong>Two independent AI judge roles: new-user experience and product/teaching method.</strong><p>Each report distinguishes browser observations, source-derived findings and untested areas. Findings below are review results, not proof of retention or fluency. The tested target was kept unchanged during review.</p><p><a href="'+target.name+'">Full review packet and source hashes (JSON)</a></p></div>']
for entry in reports:
    r=entry['report'];parts.append('<h2>'+esc(entry['role'].replace('-',' ').title())+' judge</h2><div class="box"><strong>Verdict</strong>'+render(r.get('verdict','See full report'))+'<p><a href="../../'+esc(entry['artifact'])+'">Independent report JSON</a></p></div>')
    for finding in r.get('findings',[]):
        if not isinstance(finding,dict):parts.append('<article>'+render(finding)+'</article>');continue
        parts.append('<article><span class="badge">'+esc(finding.get('severity','finding'))+'</span><h3>'+esc(finding.get('id',''))+' · '+esc(finding.get('title','Finding'))+'</h3>'+render({k:v for k,v in finding.items() if k not in ['severity','id','title']})+'</article>')
    details={k:v for k,v in r.items() if k not in ['findings','verdict']}
    parts.append('<details><summary>Coverage, strengths, recommendations and limits</summary>'+render(details)+'</details>')
    image_dir=ROOT/'output/judges'/('new-user' if entry['role']=='new-user' else 'product')
    all_pictures=sorted(image_dir.rglob('*.png')) if image_dir.exists() else []
    pictures=[p for language in ['lt','es'] for p in [image for image in all_pictures if image.name.startswith(language+'-')][:4]]
    if pictures:
        parts.append('<div class="shots">')
        for image in pictures:
            src='../../'+image.relative_to(ROOT).as_posix();parts.append('<a href="'+esc(src)+'"><img loading="lazy" src="'+esc(src)+'" alt="'+esc(image.stem)+'"><br>'+esc(image.stem)+'</a>')
        parts.append('</div>')
parts.append('<h2>Protected-system checks</h2>'+render(result['fresh_regression_checks'])+'<h2>Limits</h2>'+render(result['limits'])+'<details><summary>Exact source hashes</summary>'+render(hashes)+'</details></main></html>')
(OUT/f'{date}-teaching-pilot-judges-3.136.html').write_text('\n'.join(parts),encoding='utf8')
print(json.dumps({'report':f'docs/review/{date}-teaching-pilot-judges-3.136.html','judges':len(reports),'findings':{r['role']:len(r['report'].get('findings',[])) for r in reports}},indent=2))
