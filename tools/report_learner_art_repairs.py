"""Publish reviewed learner assets and independent evidence without renewing approval."""
import hashlib, html, json, subprocess
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'docs/art-direction/learner-art-repairs-2026-11-28'
records=[]
for path in sorted((ROOT/'docs/art-direction/learner-records').glob('*.json')):
    r=json.loads(path.read_text(encoding='utf8'))
    assert r['review_status']=='approved' and r['status']=='exported'
    assert r['reviewed_sha256']==hashlib.sha256((ROOT/r['asset']).read_bytes()).hexdigest(),r['id']
    assert (ROOT/r['master']).exists()
    records.append(r)
assert len(records)==13
verification=json.loads((ROOT/'output/learner-art-3.138/verification.json').read_text(encoding='utf8'))
assert verification['passed']
source_files=['index.html','learner-art.js','sw.js','lang/lt.js','lang/es.js','learning-design.js','activity-core.js','course-path.js','unit-progress.js']
hashes={name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in source_files}
judges={}
for role in ['new-user','product']:
    report=json.loads((ROOT/f'output/judges/{role}-judge-3.138.json').read_text(encoding='utf8'))
    evidence=report.get('source_hashes',report.get('source_hashes_sha256',report.get('evidence',{}).get('source_hashes_sha256',report.get('evidence',{}).get('source_sha256',{}))))
    if 'before' in evidence:
        assert evidence['before']==evidence['after'],role
        evidence=evidence['after']
    assert all(name in evidence for name in ['index.html','learner-art.js','sw.js']),role
    for name,digest in evidence.items():
        assert name in hashes and hashes[name]==digest.lower(),name
    for asset in report.get('evidence',{}).get('new_assets',[]):
        assert hashlib.sha256((ROOT/asset['asset']).read_bytes()).hexdigest()==asset['sha256'],asset['asset']
    judges[role]=report
result={'date':'2026-11-28','release':'3.138','build':210,'deployment':'Local files only; not deployed.',
    'source_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
    'source_sha256':hashes,'generator':'built-in image_gen; existing export_course_art.py used for production encoding',
    'addressed_findings':[
        {'id':'G01','status':'addressed','scope':'Default learner portrait follows saved male/female choice in both languages; explicit custom avatars stay selected; missing portrait falls back to a neutral monogram.'},
        {'id':'G02','status':'addressed','scope':'All 12 learner-visible Lithuanian cafe panels have matched female versions, selected by a shared resolver. Named cast and original male files remain.'},
        {'id':'R01','status':'addressed','scope':'Resume restores opening, narrative panels, partner beats and completed action outcomes from saved conversation branches; it renders with the current learner choice.'}
    ],
    'offline':'Shared app/service-worker manifest includes both variants. Browser checks decode all relevant assets after an offline reload, then switch gender offline.',
    'protected_systems':'CEFR design, spaced-review session builder, language packs, published course IDs and progress modules remain unchanged. Conversation save keys and branches remain compatible.',
    'remaining_findings':[f['id'] for f in json.loads((ROOT/'docs/art-direction/bilingual-image-audit-2026-11-27.json').read_text(encoding='utf8'))['findings'] if f['id'] not in ['G01','G02','R01']],
    'limits':['This is a scoped follow-up to the historical 864-image audit; it does not approve the remaining image queue.',
        'Spanish receives the corrected learner portrait. A Spanish storybook is still to be authored.',
        'Story art uses a consistent preset learner per selected gender; it does not recreate every custom avatar in each scene.',
        'Headless browser and AI judge evidence do not establish learning outcomes or replace real phone/native-language review.'],
    'assets':records,'functional_verification':verification,'judges':judges}
json_path=Path(str(OUT)+'.json');html_path=Path(str(OUT)+'.html')
json_path.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
esc=lambda value:html.escape(str(value),quote=True)
def render(value):
    if isinstance(value,dict):return '<dl>'+''.join('<dt>'+esc(k.replace('_',' '))+'</dt><dd>'+render(v)+'</dd>' for k,v in value.items())+'</dl>'
    if isinstance(value,list):return '<ul>'+''.join('<li>'+render(v)+'</li>' for v in value)+'</ul>'
    return esc(value)
parts=['<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Wordami learner artwork repairs</title>',
    '<style>body{max-width:1100px;margin:24px auto;padding:18px;color:#17342e;background:#f1f5f2;font:16px/1.5 system-ui}section{background:white;border:1px solid #cbdad0;border-radius:14px;padding:20px;margin:18px 0}dt{font-weight:700;margin-top:12px}dd{margin-left:14px;overflow-wrap:anywhere}img{max-width:100%}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:14px}.grid img{width:100%;height:230px;object-fit:contain}summary{cursor:pointer;font-weight:700}a{color:#13644c}li{margin:8px 0}</style>',
    '<h1>Learner artwork repairs</h1><p>28 November 2026 · 3.138 / build 210 · Local implementation</p>',
    '<section><h2>Addressed audit findings</h2>'+render(result['addressed_findings'])+'<p>'+esc(result['offline'])+'</p><p>'+esc(result['protected_systems'])+'</p></section>',
    '<section><h2>Reviewed exports</h2><p>Female learner: wavy brown hair, golden yellow top. Rūta and Darius retain their named identities. Original male illustrations remain available.</p><div class="grid">']
for r in records:
    parts.append('<article><img src="../../'+esc(r['asset'])+'" alt="'+esc(r['id'])+'"><p>'+esc(r['id'])+'</p><details><summary>Exact prompt and review record</summary>'+render(r)+'</details></article>')
parts.append('</div></section><section><h2>Small cue review</h2><p>112px and 56px, light and dark backgrounds.</p><img src="../../output/learner-art-3.138/review-light.png" alt="Light background review sheet"><img src="../../output/learner-art-3.138/review-dark.png" alt="Dark background review sheet"></section>')
for role,report in judges.items():parts.append('<section><h2>'+esc(role.title())+' judge</h2>'+render(report)+'</section>')
parts.extend(['<section><h2>Functional browser checks</h2>'+render(verification)+'</section>',
    '<section><h2>Remaining queue</h2>'+render(result['remaining_findings'])+'<h2>Limits</h2>'+render(result['limits'])+'</section>',
    '<details><summary>Source hashes</summary>'+render(hashes)+'</details><p><a href="'+json_path.name+'">Full JSON evidence and prompts</a></p></html>'])
html_path.write_text('\n'.join(parts),encoding='utf8')
print(html_path.relative_to(ROOT))
