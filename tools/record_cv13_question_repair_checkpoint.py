"""Record the bounded cv13 source and fixed-speaker recording correction."""
import hashlib,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
def read(p):return json.loads((R/p).read_text(encoding='utf8'))
def write(p,d):(R/p).write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
root=read('output/home-weekend-context-3.190/verification.json')
learning=read('output/judges/cv13-question-repair-learning-3.190.json')
product=read('output/judges/cv13-question-repair-product-3.190.json')
recording=read('output/judges/cv13-recording-check-3.189.json')
assert root['passed'] and len(root['cases'])==65 and not root['errors'] and root['build']=='3.190/262'
assert learning['status']=='PASS' and product['verdict']=='PASS' and product['build']=='3.190/262'
assert recording['status']=='PASS_BOUNDED_RECORDING_INTEGRITY'
hashes=root['sources_sha256']
for path,digest in hashes.items():assert hashlib.sha256((R/path).read_bytes()).hexdigest()==digest,path
for report in (learning,):
 for path,digest in report['sources_sha256'].items():assert hashlib.sha256((R/path).read_bytes()).hexdigest()==digest,path
for path,digest in product['final_source_sha256'].items():assert hashlib.sha256((R/path).read_bytes()).hexdigest()==digest,path
for item in recording['inputs']:
 path,digest=item['path'],item['sha256'];assert hashlib.sha256((R/path).read_bytes()).hexdigest()==digest,path
snapshot='output/reference-snapshot-3.190';assert (R/snapshot/'manifest.json').is_file()
judges=['output/judges/next-path-cv13-learning-design-3.189.json','output/judges/cv13-source-voice-review-3.189.json','output/judges/cv13-recording-check-3.189.json','output/judges/cv13-question-repair-learning-3.190.json','output/judges/cv13-question-repair-product-3.190.json']
cp={
 'status':'COMPLETE_BOUNDED_CV13_QUESTION_AND_FIXED_VOICE_REPAIR',
 'build':'3.190/262','sources_sha256':hashes,
 'root_validation':'output/home-weekend-context-3.190/verification.json',
 'independent_reports':judges,'snapshot':snapshot,
 'proof':[
  'Independent learning review found cv13:2 asked “With whom?” while the compulsory cv13:3 response said “I will visit friends”; pictures could not repair this meaning mismatch.',
  'Independent Lithuanian source review recommended “Puiku! Ką ten veiksi?” / “Great! What will you do there?”, which matches the taught future reply without changing that reply, learner roles or IDs.',
  'The existing project voice pipeline regenerated the one fixed Jonas/Puck conversation clip and manifest for all profiles. The target segment decoded cleanly with RMS 121.7/1000 against threshold 20; text, manifest and line map agree.',
  'Sixty-five browser cases pass, including matched source/answer audio map, 28 images/offline behavior, gender profile fixtures, optional-English boundaries and both languages’ context isolation. Both course checks and 1,836-file package validation pass.',
  'Independent learning and product reviewers pass the corrected question/answer. Product playback completion evidence is explicitly inconclusive; acoustic/native-pronunciation certification is not claimed.'
 ],
 'open_findings':[
  'Illustrate cv13 only after the revised source/audio and all remaining semantic cues receive image review; continue cv29, cv30 and following uncovered Lithuanian PATH scenes.',
  'The whole Lithuanian audio sweep still reports six existing low-volume clips (Orus and Despina cv35:5, cv35:7, cv35:9); those are unrelated to the regenerated cv13 clip and remain open.',
  'The full bilingual illustration audit, varied-skill whole-course transfer review, human fluency/retention evidence and CEFR release readiness remain open.'
 ],
 'limits':['Software fixtures and callbacks do not establish natural speech recognition or spontaneous fluency.','The whole-audio check found six unrelated quiet clips; only the target Puck clip was independently checked in this correction.','No commit, push or deployment was made.']
}
write('output/home-weekend-context-3.190/checkpoint.json',cp)
loop_path='docs/review/lithuanian-release-loop-2026-11-29.json';loop=read(loop_path)
assert not any(x.get('round')==51 for x in loop['review_rounds'])
loop['current_review_build']=cp['build'];loop['review_rounds'].append(dict(round=51,**cp,checkpoint='output/home-weekend-context-3.190/checkpoint.json'))
loop['independent_dispositions']['cv13_question_repair']=judges
loop['open_work'][:3]=cp['open_findings'];write(loop_path,loop)
readme=(R/'README.md').read_text(encoding='utf8');marker='Local **3.189/261**'
assert marker in readme
readme=readme.replace(marker,'Local **3.190/262** fixes the Lithuanian holiday-plan question/reply mismatch and regenerates Jonas’s fixed-voice clip. Sixty-five browser checks, two independent learning/product reviews, the targeted recording review, both language course checks and the package pass. The complete illustration audit, remaining cv13 visual work, six unrelated quiet clips, whole-course learning review and CEFR readiness remain open.\n\n'+marker,1)
(R/'README.md').write_text(readme,encoding='utf8')
changelog=(R/'CHANGELOG.md').read_text(encoding='utf8');pos=changelog.index('\n\n')
changelog=changelog[:pos]+'\n\n- **3.190 / build262** (local; bounded independent passes) Holiday-plan dialogue cv13 now asks what the learner will do there, matching its already taught future response about visiting friends. Jonas’s fixed Puck clip was regenerated and checked against the source map. Sixty-five browser cases, both independent reviews, both language checks and the 1,836-file package pass. Six unrelated quiet clips, remaining PATH illustrations, the broader teaching review and CEFR readiness remain open.'+changelog[pos:]
(R/'CHANGELOG.md').write_text(changelog,encoding='utf8')
print(json.dumps({'status':cp['status'],'build':cp['build'],'cases':len(root['cases']),'snapshot':snapshot,'open_findings':len(cp['open_findings'])}))
