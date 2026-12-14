"""Record bounded round45 only after final-source evidence and independent reviews."""
import hashlib
import html
import json
from pathlib import Path

R = Path(__file__).resolve().parents[1]
O = R / 'output/luggage-family-3.182'
def read(p):
    return json.loads((R / p).read_text(encoding='utf8'))
def write(p, value):
    (R / p).write_text(json.dumps(value, ensure_ascii=False, indent=2)+'\n', encoding='utf8')

assert "APP_RELEASE='3.182'" in (R/'index.html').read_text(encoding='utf8')
t = read('output/luggage-family-3.182/verification.json')
f = read('output/luggage-family-3.182/flows-verification.json')
m = read('output/luggage-family-3.182/referent-verification.json')
a = read('output/luggage-family-3.182/alt-verification.json')
assert t['passed'] and len(t['cases']) == 132
assert f['passed'] and len(f['stories']) == 6
assert m['passed'] and len(m['cases']) == 28
assert a['passed'] and len(a['cases']) == 7 and a['catalog'] == dict(passed=True, cues=118, genderBindings=236)
hashes = t['sources_sha256']
for report in (t, f, m, a):
    for path, digest in report['sources_sha256'].items():
        assert hashlib.sha256((R/path).read_bytes()).hexdigest() == digest, path
assert read('output/required-unit-gates-3.182/verification.json')['passed']
judges = ['output/judges/luggage-family-learning-reviewed-3.182.json',
          'output/judges/luggage-family-product-reviewed-3.182.json']
for path in judges:
    report = read(path)
    assert report['status'] == 'PASS_BOUNDED' and hashes['index.html'] in json.dumps(report), path
art = 'output/judges/luggage-family-art-3.181.json'
assert read(art)['status'] == 'PASS_BOUNDED_ART'
alt_reports = ['output/judges/dialogue-alt-followup-3.182.json', 'output/judges/dialogue-alt-ax-3.182.json']
assert all(read(p)['status'] == 'PASS_BOUNDED' for p in alt_reports)
coverage = read('output/story-needs-3.182/census.json')['quick_picture_coverage']
assert coverage['supported'] == 211 and coverage['total'] == 505
cp = dict(
    status='COMPLETE_BOUNDED_LUGGAGE_FAMILY_CONTEXT', build='3.182/254', sources_sha256=hashes,
    baseline='output/judges/next-conversation-context-3.180.json', art_review=art,
    independent_reports=judges, accessibility_scope_reports=alt_reports,
    preserved_findings=['output/judges/luggage-family-learning-3.182.json',
        'output/judges/luggage-family-product-3.182.json',
        'output/judges/luggage-family-learning-final-3.182.json',
        'output/judges/dialogue-alt-baseline-3.182.json'],
    resolved_findings=['LUGGAGE-REFERENT-01', 'LUGGAGE-COLOUR-ROLE-REVERSAL-01', 'LUGGAGE-REFERENT-TYPO-01'],
    proof=[
        'Lost luggage cv24 and family photos cv25 now use eighteen new diagrams, one reviewed name-badge reuse and seven finite existing-source shorter replies. Assigned suitcase facts, fixed named photo owners and fictional learner family roles remain explicit.',
        '132 root controls include98phone states, seven short replies in story and Quick, actual supplied-word credit, wrong-meaning negatives, gender/name/relative roles, prior Birute age context, hidden incoming details and offline help/Unicode-draft recovery. All128dialogue cue files decode and belong to cache plans; Spanish remains isolated.',
        'Six complete representative paths cover both luggage branch values and all three family decision values; every family choice cross-product is not claimed.',
        'The outgoing small-suitcase cue survives Quick branch rejoining without fabricated partner speech. Opt-in replacement of photo context removes stale ownership only where learner practice-role graphs replace it; earlier essential captions remain.',
        'Independent judges exposed reversed suitcase-colour roles and then a one-edit typo bypass. A finite source-bound meaning-order guard now rejects both without word/reply/log awards, while meaningful reordered clauses and existing spelling forgiveness remain accepted. Twenty-eight root controls include actual injected-recognizer scoring callbacks and unrelated Lithuanian/Spanish matching comparisons.',
        '118 curated visual alternatives replace private audit notes. Seven root DOM/accessibility snapshots and bounded independent reviews verify sampled hidden-answer removal and retained assigned facts; a Chromium accessibility tree confirms a sampled image description is exposed. Packaging checks catalog coverage and known leaks.',
        'Both final independent judges pass eight actual story/Quick typo controls each. Earlier findings and intermediate evidence remain available rather than being relabelled as passing.',
        'Both language structures, ID/data safety, required-unit media gates and1791-file packaging pass. Native packs/audio, published IDs, CEFR progression, FSRS formulas and earned progress remain preserved. Shared answer matching intentionally gains the narrow meaning guard; validators are not byte-identical.'
    ],
    open_findings=[
        'Implement cv26 train context with an honest post-reply distinction between work duration and an unanswered finishing-time question, then continue actual PATH order.',
        'Continue whole-reference varied-skill, image/context, writing and transfer review. Metadata coverage211of505Quickcards across19chapters is not approval of the remaining294cards.'
    ],
    limits=t['limits'] + m['limits'] + a['limits'] + [
        'The train design is conditional: no12-hour duration may be treated as12:00, and explanatory noticing must follow the native reply/audio boundary.',
        'Browser accessibility snapshots and one Chromium AX-tree sample do not prove screen-reader speech or whole-product accessibility compliance.',
        'Representative authored paths, injected recognition and AI judges do not prove native acoustics, human transfer, delayed retention or fluency.',
        'Complete CEFR release remains not ready. No commit, push or deployment.'
    ])
write('output/luggage-family-3.182/checkpoint.json', cp)
assets = read('output/luggage-family-art-review/bound.json')['assets']
assert len(assets) == 18
for asset in assets:
    assert hashlib.sha256((R/asset['asset']).read_bytes()).hexdigest() == asset['export_sha256']
    asset.update(status='bound-reviewed-with-required-context', app_review_reports=judges)
stem = 'lithuanian-luggage-family-2026-12-11'
write('docs/art-direction/'+stem+'.json', dict(**cp, assets=assets, offline_dialogue_files=t['offline_files']))
e = lambda s: html.escape(str(s))
page = '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Luggage and family picture review</title><style>body{max-width:1100px;margin:32px auto;padding:0 18px;background:#fff8ee;color:#14264e;font:16px/1.5 system-ui}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}article{padding:16px;background:white;border:1px solid #d6cbb6;border-radius:18px}img{width:190px;height:190px;display:block;margin:auto}h2{font-size:18px}</style><h1>Luggage and family pictures</h1><p>'+e(cp['status'])+' · '+e(cp['build'])+'</p><p>Suitcase comparisons require explicit offered/owned context. Family photographs belong to Jonas until a labelled fictional learner role replaces the photo. Private audit meanings below are review notes, not product alternative text.</p><div class="grid">'+''.join('<article><img alt="" src="../../'+e(x['asset'])+'"><h2>'+e(x['id'])+'</h2><p>'+e(x['meaning'])+'</p><a href="../../'+e(x['native_source'])+'">Editable SVG</a></article>' for x in assets)+'</div><ul>'+''.join('<li>'+e(x)+'</li>' for x in cp['proof']+cp['open_findings']+cp['limits'])+'</ul><a href="'+stem+'.json">Exact hashes and evidence</a>'
(R/'docs/art-direction'/ (stem+'.html')).write_text(page, encoding='utf8')
ledger_path = 'docs/review/lithuanian-release-loop-2026-11-29.json'
d = read(ledger_path)
assert not any(x.get('round') == 45 for x in d['review_rounds'])
d['current_review_build'] = cp['build']
d['review_rounds'].append(dict(round=45, **cp, checkpoint='output/luggage-family-3.182/checkpoint.json'))
d['independent_dispositions']['luggage_family_app'] = judges
d['independent_dispositions']['luggage_family_art'] = art
d['independent_dispositions']['dialogue_visual_alternatives'] = alt_reports
d['current_picture_coverage'] = dict(**coverage, evidence='output/story-needs-3.182/census.json')
d['open_work'][:2] = cp['open_findings']
write(ledger_path, d)
p = R/'README.md'; s = p.read_text(encoding='utf8'); i = s.index('Local **3.181/253**')
s = s[:i] + 'Local **3.182/254** adds reviewed luggage and family picture/context intentions, eighteen diagrams and seven shorter source replies. Reversed suitcase colours, including spelling-assisted swaps, earn no credit; meaningful spelling mistakes retain existing support. 118 image descriptions now use product text instead of private review notes. Focused phone/recovery/credit tests, six representative paths and two final independent reviews pass. Native content, CEFR, spaced repetition and earned progress remain protected. The full reference course is still under review.\n\n' + s[i:]; p.write_text(s, encoding='utf8')
p = R/'CHANGELOG.md'; s = p.read_text(encoding='utf8'); i = s.index('\n\n')
s = s[:i] + '\n\n- **3.182 / build254** (local; bounded independent pass) Luggage and family conversations gain eighteen diagrams, explicit owner/practice-role context and seven source-bound shorter replies. A narrow meaning guard rejects swapped suitcase colours even with one-edit typos, while preserving meaningful variants. 118 visual descriptions remove private notes and sampled future-answer leaks. 132 focused controls, six representative paths, 28 semantic/recognizer controls, accessibility samples and two final judges pass. Native packs, CEFR, FSRS and earned progress remain preserved; whole-reference review continues.' + s[i:]; p.write_text(s, encoding='utf8')
print('Recorded round45; whole-reference review remains open.')
