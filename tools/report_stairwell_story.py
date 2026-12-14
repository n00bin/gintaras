"""Write a reviewable HTML/JSON checkpoint with exact assets, prompts and limits."""
import hashlib,html,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'docs/art-direction'
def main():
    assert "const APP_RELEASE='3.145';" in (ROOT/'index.html').read_text(encoding='utf8'), 'Historical checkpoint must retain its tested release'
    rows=[json.loads((OUT/'stairwell-records'/('lt-stairs-'+name+'-v1.json')).read_text(encoding='utf8')) for name in ['arrival','chat','spill','sorry','thanks','goodnight']]
    reports=['output/judges/product-loop-8-3.145.json','output/judges/product-loop-8-3.145-followup.json','output/judges/new-user-loop-8-3.145-followup.json']
    if (ROOT/'output/judges/new-user-loop-8-width-followup.json').exists():reports.append('output/judges/new-user-loop-8-width-followup.json')
    assert all((ROOT/f).exists() for f in reports)
    for row in rows:assert row['reviewed_sha256']==hashlib.sha256((ROOT/row['asset']).read_bytes()).hexdigest()
    sources=['index.html','sw.js','lithuanian-stairwell-story.js','pattern-application.js','pattern-application-content.js','lang/lt.js','lang/es.js','learning-design.js','activity-core.js']
    result={'release':'3.145','build':217,'status':'Scoped implementation and independent follow-ups passed; whole reference course remains incomplete.','scope':'Six first-person Danutė cv0 panels, situation-first prompts, optional English and persistent ordinary-conversation help, compact mobile response card.','assets':rows,'judge_reports':reports,'local_tests':['output/stairwell-story-3.145/verification.json','output/stairwell-story-3.145/help-resume-verification.json','output/stairwell-story-3.145/viewport-verification.json'],'sources_sha256':{f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in sources},'limits':['Native-language accuracy and human delayed transfer/fluency are not established.','Headless390x844/360x740 layout and actual Chromium service-worker/panel decoding tested; native phone keyboard and offline audio completion not certified.','New-user review reported a small360px intrinsic-width diagnostic, without visible clipping; follow-up investigation is recorded separately.','Quick chat assistance/transcript persistence is the next independently reproduced repair; this ordinary-conversation pass does not cover it.','Other family/abstract imagery, remaining conversations and wider teaching coverage remain open.']}
    stem='lithuanian-stairwell-story-2026-11-30'
    if len(reports)==4:result['limits'][2]='The360px intrinsic-width diagnostic was repaired and independently rechecked: stage widths now match their containers; full scene and reply controls remain visible.'
    (OUT/(stem+'.json')).write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    esc=html.escape
    cards=[]
    for r in rows:
        cards.append('<article><h2>'+esc(r['id'])+'</h2><div class="samples"><div><img width="170" height="170" src="../../'+esc(r['asset'])+'"></div><div class="dark"><img width="170" height="170" src="../../'+esc(r['asset'])+'"></div></div><p>'+esc(r['review_scope'])+'</p><details><summary>Exact generation request and references</summary><p>'+esc(r['prompt'])+'</p><p>'+esc(', '.join(r['references']))+'</p><code>'+esc(r['reviewed_sha256'])+'</code></details></article>')
    body='<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Lithuanian stairwell story review</title><style>body{font:17px/1.55 system-ui;background:#fff8ee;color:#14264e;max-width:1080px;margin:auto;padding:24px}article{border:1px solid #ded2bd;border-radius:16px;padding:16px;margin:18px 0}h1{line-height:1.15}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px}.samples{display:flex;gap:8px}.samples>div{flex:1;text-align:center;border-radius:12px}.dark{background:#14264e}img{object-fit:contain;max-width:100%}code{overflow-wrap:anywhere;font-size:12px}summary{cursor:pointer;font-weight:700}</style><h1>Danutė on the stairs</h1><p>Local3.145/build217. '+esc(result['status'])+'</p><p>'+esc(result['scope'])+'</p><p>The learner remains outside the illustration frame. Male/female choices retain their own reply portrait; Danutė stays the same neighbour.</p><div class="grid">'+''.join(cards)+'</div><h2>Review boundaries</h2><ul>'+''.join('<li>'+esc(x)+'</li>' for x in result['limits'])+'</ul><p>Exact source hashes, evidence paths and prompts are in the accompanying <a href="'+stem+'.json">JSON record</a>.</p>'
    (OUT/(stem+'.html')).write_text(body,encoding='utf8')
    print('Wrote scoped story checkpoint with six reviewed assets.')
if __name__=='__main__':main()
