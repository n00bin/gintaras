"""Record bounded round49 only after root and both independent pair reviews pass."""
import hashlib, json
from pathlib import Path

R = Path(__file__).resolve().parents[1]
O = R / 'output/incoming-address-pairs-3.186'
def read(path):
    return json.loads((R / path).read_text(encoding='utf8'))
def write(path, data):
    (R / path).write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf8')

root = read('output/incoming-address-pairs-3.186/verification.json')
learning = read('output/judges/incoming-address-pairs-learning-3.186.json')
product = read('output/judges/incoming-address-pairs-product-3.186.json')
assert root['passed'] and len(root['cases']) == 55 and root['all_partner_lines'] == 554
assert root['existing_preparation_records'] == 312 and root['added_preparation_records'] == 12 and root['sidecar_pairs'] == 11
assert learning['status'] == 'PASS_BOUNDED' and learning['source_stable'] and not learning['blockers'] and not learning['findings']
assert product['release'] == '3.186/build258' and product['source_stable'] and not product['blockers'] and not product['findings']
assert product['initial_source_sha256'] == product['final_source_sha256']
hashes = root['sources_sha256']
for report in (root,):
    for path, expected in report['sources_sha256'].items():
        assert hashlib.sha256((R / path).read_bytes()).hexdigest() == expected, path
for judge in (learning,):
    for path, expected in judge['sources_sha256'].items():
        assert hashlib.sha256((R / path).read_bytes()).hexdigest() == expected, path
for path, expected in product['final_source_sha256'].items():
    assert hashlib.sha256((R / path).read_bytes()).hexdigest() == expected, path

judges = [
    'output/judges/incoming-address-pairs-learning-3.186.json',
    'output/judges/incoming-address-pairs-product-3.186.json',
]
snapshot = R / 'output/reference-snapshot-3.186/manifest.json'
assert snapshot.is_file(), 'Build 3.186 snapshot manifest must exist before checkpoint'
cp = dict(
    status='COMPLETE_BOUNDED_INCOMING_LEARNER_ADDRESS_PAIRS', build='3.186/258',
    sources_sha256=hashes, root_validation='output/incoming-address-pairs-3.186/verification.json',
    independent_reports=judges,
    proof=[
        'The wider semantic audit screened 210 English/Lithuanian learner-address candidates, then reviewed every one of 554 authored incoming partner lines. Nine additional finite mismatches were independently confirmed and paired. Existing Eglė and Laura pairs remain; fixed actors, third parties, mixed groups and noun gender remain unchanged.',
        'The current saved-profile route now has eleven exact text/audio pairs. Six new female-learner lines and three new male/default-learner lines use the original fixed speaker and voice; switching back restores the captured original text/audio/meaning. IDs, native packs, previous recordings, CEFR path, FSRS and progress systems are source/hash guarded.',
        'Twelve line-scoped aliases prepare the changed forms while retaining all 312 prior records. Source membership, current active gender, exact line and language guards prevent inactive or unrelated aliases from surfacing; aliases grant no vocabulary or conversation credit.',
        'Fifty-five root controls pass: 554 authored lines across six saved-profile states, preparation positives/negatives, nine incoming story deliveries, eleven real shared-practice clip completions, all eleven offline ranges/reloads and four offline playback regressions, plus Spanish isolation.',
        'The independent learning review passes bounded source, profile-switch, alias and three saved-reload incoming playback samples. The independent product review passes bounded six-profile/eleven-route, online/offline media, offline cache/range, sampled UI, progress-preservation and package-allowlist controls. Both reports are bound to stable source hashes and have no blockers or findings.',
        'Both Lithuanian and Spanish structural course checks pass. Static package allowlist passes at 1,808 files/47,263,763 bytes with no authoring files. The curriculum audit reports structural PASS for 60 units/360 skill targets/480 vocabulary contexts, while correctly retaining NOT READY for complete CEFR release.',
    ],
    open_findings=[
        'Continue the next actual Lithuanian PATH conversations cv27, cv7 and cv6 with source-bound image/context audit; the wider picture census and storybook image review are not complete.',
        'Continue whole-reference varied-skill, transfer, reading, writing, listening, speaking and native source-quality review before using Lithuanian as a template for other languages.',
        'Keep independent native acoustic review, human learning/retention evidence and full CEFR readiness separate from bounded software/UI checks.',
    ],
    limits=root['limits'] + learning['driver_limits'] + product['limits'] + [
        'The 210-line candidate screen and reviewed 554 authored lines do not prove that every future or implicit gendered address has been covered.',
        'The passing curriculum audit describes structural mappings, not learner proficiency or release readiness. No human fluency/retention study, commit, push or deployment is part of this checkpoint.',
    ],
    snapshot='output/reference-snapshot-3.186',
)
write('output/incoming-address-pairs-3.186/checkpoint.json', cp)

loop_path = 'docs/review/lithuanian-release-loop-2026-11-29.json'
loop = read(loop_path)
assert not any(item.get('round') == 49 for item in loop['review_rounds'])
loop['current_review_build'] = cp['build']
loop['review_rounds'].append(dict(round=49, **cp, checkpoint='output/incoming-address-pairs-3.186/checkpoint.json'))
loop['independent_dispositions']['incoming_address_pairs'] = judges
loop['open_work'][:3] = cp['open_findings']
write(loop_path, loop)

readme = (R / 'README.md').read_text(encoding='utf8')
marker = 'Local **3.185/257**'
assert marker in readme
readme = readme.replace(marker, 'Local **3.186/258** completes a bounded audit of incoming Lithuanian learner-address forms: nine new fixed-speaker text/audio pairs and twelve line-scoped meanings. Fifty-five root controls, two independent reviews, both language structure checks and the 1,808-file package allowlist pass. CEFR release remains not ready; the next PATH image/context chapters and whole-course teaching review remain open.\n\n' + marker, 1)
(R / 'README.md').write_text(readme, encoding='utf8')

changelog = (R / 'CHANGELOG.md').read_text(encoding='utf8')
pos = changelog.index('\n\n')
changelog = changelog[:pos] + '\n\n- **3.186 / build258** (local; bounded independent passes) Nine incoming Lithuanian partner lines now use reviewed learner-gender text/audio pairs under fixed speaker voices; twelve line-scoped meanings support the changed forms without granting credit. Fifty-five root controls and independent learning/product reviews pass, as do both language structure checks and the 1,808-file package allowlist. The broader PATH image/context and whole-course audits remain open; CEFR release is not ready.' + changelog[pos:]
(R / 'CHANGELOG.md').write_text(changelog, encoding='utf8')
print(json.dumps({'status': cp['status'], 'build': cp['build'], 'root_cases': len(root['cases']), 'judges': judges, 'snapshot_manifest': str(snapshot.relative_to(R))}))
