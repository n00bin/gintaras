"""Record the bounded 3.189 home/weekend visual teaching checkpoint."""
import hashlib,json
from pathlib import Path

R=Path(__file__).resolve().parents[1]
def read(path):return json.loads((R/path).read_text(encoding='utf8'))
def write(path,data):(R/path).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf8')

root=read('output/home-weekend-context-3.189/verification.json')
learning=read('output/judges/home-weekend-context-learning-3.189.json')
product=read('output/judges/home-weekend-context-product-3.189.json')
art=read('output/judges/home-weekend-context-art-v6-3.186.json')
assert root['passed'] and len(root['cases'])==64 and not root['errors'] and root['build']=='3.189/261'
assert learning['status']=='PASS' and learning['release']=='3.189/261'
assert product['verdict']=='PASS' and product['build']=='3.189/261'
assert art['status']=='PASS_BOUNDED_ART_WITH_CONTEXT' and len(art['assets'])==28
hashes=root['sources_sha256']
for path,digest in hashes.items():assert hashlib.sha256((R/path).read_bytes()).hexdigest()==digest,path
for report in (learning,):
 for path,digest in report['sources_sha256'].items():assert hashlib.sha256((R/path).read_bytes()).hexdigest()==digest,path
for path,digest in product['final_source_sha256'].items():assert hashlib.sha256((R/path).read_bytes()).hexdigest()==digest,path
snapshot='output/reference-snapshot-3.189'
assert (R/snapshot/'manifest.json').is_file()
judges=['output/judges/home-weekend-context-art-v6-3.186.json','output/judges/home-weekend-context-learning-3.189.json','output/judges/home-weekend-context-product-3.189.json']
cp={
 'status':'COMPLETE_BOUNDED_IMAGE_FIRST_HOME_WEEKEND_CONTEXT',
 'build':'3.189/261','sources_sha256':hashes,
 'root_validation':'output/home-weekend-context-3.189/verification.json',
 'independent_reports':judges,'snapshot':snapshot,
 'proof':[
  'Twenty-eight independently reviewed editable Lithuanian context images are bound to the app, with 28 exact image files passing cache/offline reload and image decoding.',
  'Sixty-four browser cases cover 320x568 and 390x844 prompts, image-first outgoing responses, both learner-gender settings where applicable, five image-only choice sets, optional English help without credit, Quick-listening disclosure controls, Spanish isolation and cached offline use.',
  'Independent learning review reproduced and closed four incomplete image-goal prompts. Complete replies for thanking plus compliment, agreement plus window request, thanks plus goodbye, and apology plus lateness now pass; omitted acts and wrong-goal replies remain rejected. English models stay optional and hidden by default.',
  'Product review verifies distinct saved learner profile and fixed story cast, fictional interests, accessible choice labels, all 28 offline images and neutral cinema imagery while incoming Quick content is hidden. The story counter caption describes a counterproposal without claiming playback has completed.',
  'Lithuanian and Spanish course structure and package allowlist pass. Native language packs, CEFR path, FSRS, earned progress, IDs, existing audio and grading logic are byte/hash protected for this change.'
 ],
 'open_findings':[
  'The full bilingual illustration audit and prior first-conversation storybook parity review are not complete.',
  'This bounded story/context batch is not proof of natural comprehension, spontaneous conversation, retention, human fluency, whole-course CEFR readiness or native acoustic quality.',
  'Continue the wider Lithuanian PATH image/context audit and varied-skill transfer review before treating Lithuanian as a reusable reference for more languages.'
 ],
 'limits':['Browser and synthetic learner-state evidence is bounded software validation, not a human learner study.','This build adapts 28 dialogue images in three conversations; it does not complete the whole bilingual image census.','No commit, push or deployment was made.']
}
write('output/home-weekend-context-3.189/checkpoint.json',cp)
loop_path='docs/review/lithuanian-release-loop-2026-11-29.json';loop=read(loop_path)
assert not any(item.get('round')==50 for item in loop['review_rounds'])
loop['current_review_build']=cp['build']
loop['review_rounds'].append(dict(round=50,**cp,checkpoint='output/home-weekend-context-3.189/checkpoint.json'))
loop['independent_dispositions']['home_weekend_context']=judges
loop['open_work'][:3]=cp['open_findings']
write(loop_path,loop)
readme=(R/'README.md').read_text(encoding='utf8')
marker='Local **3.186/258**'
assert marker in readme
readme=readme.replace(marker,'Local **3.189/261** completes a bounded Lithuanian image-first review for three PATH conversations. Twenty-eight reviewed images, 64 browser cases, complete speech-act acceptance, both independent integration reviews, both language course checks, offline caching and packaging pass. The complete bilingual image audit, whole-course teaching review and CEFR readiness remain open.\n\n'+marker,1)
(R/'README.md').write_text(readme,encoding='utf8')
changelog=(R/'CHANGELOG.md').read_text(encoding='utf8');pos=changelog.index('\n\n')
changelog=changelog[:pos]+'\n\n- **3.189 / build261** (local; bounded independent passes) Three Lithuanian PATH conversations gain 28 reviewed image cues and image-based choices. Four prompts now cue all required speech acts without showing the English sentence model; exact full replies pass while incomplete and wrong-goal replies remain rejected. Sixty-four browser cases, two independent 3.189 reviews, both language checks and the 1,836-file package pass. The bilingual image audit, full teaching review and CEFR readiness remain open.'+changelog[pos:]
(R/'CHANGELOG.md').write_text(changelog,encoding='utf8')
print(json.dumps({'status':cp['status'],'build':cp['build'],'cases':len(root['cases']),'judges':judges,'snapshot':snapshot}))
