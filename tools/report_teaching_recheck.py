"""Publish the follow-up judge evidence for the local teaching pilot."""
import hashlib, html, json, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RELEASE = '3.137'
reports = {}
files = ['index.html', 'sw.js', 'teaching-pilot.js', 'teaching-pilot-content.js',
         'learning-design.js', 'activity-core.js', 'lang/lt.js', 'lang/es.js',
         'course-path.js', 'unit-progress.js']
hashes = {f: hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
for role in ['new-user', 'product']:
    report = json.loads((ROOT/f'output/judges/{role}-judge-{RELEASE}.json').read_text(encoding='utf8'))
    evidence = report.get('source_hashes', report.get('source_hashes_sha256', report.get('evidence', {}).get('source_hashes_sha256', {})))
    if 'before' in evidence:
        assert evidence['before'] == evidence['after'], f'Source changed during review: {role}'
        evidence = evidence['after']
    assert evidence, f'Missing source evidence: {role}'
    for name, digest in evidence.items():
        assert name in hashes and hashes[name] == digest.lower(), f'Stale source evidence: {name}'
    reports[role] = report
verification = json.loads((ROOT/'output/teaching-pilot-v3/verification.json').read_text(encoding='utf8'))
assert verification['passed']
result = {
    'date': '2026-11-28', 'release': RELEASE, 'build': 209,
    'scope': 'Local optional first-meeting teaching pilot, Lithuanian and Spanish. Not a whole-course audit.',
    'source_commit': subprocess.check_output(['git','rev-parse','HEAD'], cwd=ROOT, text=True).strip(),
    'uncommitted_changes_included': True, 'source_sha256': hashes,
    'changes': [
        'Corrective feedback sits beside the reply and scrolls into view.',
        'Three shuffled listening checks compare audio with four picture meanings.',
        'Two reading checks identify the author of a message matching a picture.',
        'Three written responses require interpreting recordings in a neutral station scene.',
        'Later recall checks listening, reading and written replies without repeating teaching stages.'
    ],
    'judges': reports, 'functional_browser_verification': verification,
    'protected_system_checks': ['Both language course checks passed.', 'Published IDs and data-safety checks passed.',
        'Session builder, language packs, CEFR design, course path, activity recorder and unit progress are byte-identical to HEAD.',
        'Semantic art boundary and site-package checks passed.'],
    'limits': ['AI judge reviews do not establish human learning gains, fluency, native accuracy or overnight retention.',
        'The pilot covers greetings and farewells only. The image-audit repair queue and broader teaching rollout remain open.',
        'Automated mobile-size browser tests do not reproduce a real phone keyboard.',
        'This report describes local files; no deployment was performed.']
}
out = ROOT/f'docs/review/2026-11-28-teaching-pilot-judges-{RELEASE}'
json_path = Path(str(out)+'.json')
html_path = Path(str(out)+'.html')
json_path.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n', encoding='utf8')
esc = lambda value: html.escape(str(value), quote=True)
def render(value):
    if isinstance(value, dict):
        return '<dl>'+''.join('<dt>'+esc(k.replace('_',' '))+'</dt><dd>'+render(v)+'</dd>' for k,v in value.items())+'</dl>'
    if isinstance(value, list): return '<ul>'+''.join('<li>'+render(v)+'</li>' for v in value)+'</ul>'
    return esc(value)
parts = ['<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">',
    '<title>Wordami teaching pilot re-review</title><style>body{max-width:1000px;margin:24px auto;padding:18px;background:#f1f5f2;color:#17342e;font:16px/1.55 system-ui}section{background:white;border:1px solid #cbdad0;border-radius:14px;padding:20px;margin:18px 0}dt{font-weight:700;margin-top:12px}dd{margin-left:16px;overflow-wrap:anywhere}li{margin:8px 0}a{color:#13644c}summary{cursor:pointer;font-weight:700}img{max-width:100%;max-height:500px}</style>',
    f'<h1>Teaching pilot: follow-up judge reviews</h1><p>28 November 2026 · {RELEASE} / build 209 · Local implementation</p>',
    '<p>Read the role verdicts and remaining findings below. This optional pilot preserves existing CEFR progression, course progress and spaced review.</p>',
    '<section><h2>What changed</h2>'+render(result['changes'])+'</section>']
for role, report in reports.items():
    parts.append('<section><h2>'+esc(role.title())+' judge</h2>'+render(report)+'</section>')
parts.extend(['<section><h2>Functional verification</h2>'+render(verification)+'</section>',
    '<section><h2>Protected systems</h2>'+render(result['protected_system_checks'])+'<h2>Limits</h2>'+render(result['limits'])+'</section>',
    '<details><summary>Source hashes</summary>'+render(hashes)+'</details>',
    '<p><a href="'+json_path.name+'">Full JSON evidence</a></p></html>'])
html_path.write_text('\n'.join(parts), encoding='utf8')
print(html_path.relative_to(ROOT))
