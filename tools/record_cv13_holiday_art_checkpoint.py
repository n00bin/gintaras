"""Record bounded 3.191 cv13 image integration after final judges and runtime checks."""
import hashlib,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
def read(p):return json.loads((R/p).read_text(encoding='utf8'))
def write(p,d):(R/p).write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
root=read('output/home-weekend-context-3.191/verification.json')
learning=read('output/judges/cv13-holiday-context-learning-3.191.json')
product=read('output/judges/cv13-holiday-context-product-3.191.json')
art=read('output/judges/cv13-holiday-art-final-3.190.json')
assert root['passed'] and len(root['cases'])==91 and not root['errors'] and root['build']=='3.191/263'
assert learning['status']=='PASS' and learning['release']=='3.191/263'
assert product['verdict']=='PASS' and product['build']=='3.191/263'
assert art['status']=='PASS_BOUNDED_ART' and len(art['assets'])==8
hashes=root['sources_sha256']
for path,digest in hashes.items():assert hashlib.sha256((R/path).read_bytes()).hexdigest()==digest,path
for path,digest in learning['sources_sha256'].items():assert hashlib.sha256((R/path).read_bytes()).hexdigest()==digest,path
for path,digest in product['final_source_sha256'].items():assert hashlib.sha256((R/path).read_bytes()).hexdigest()==digest,path
assert (R/'output/reference-snapshot-3.191/manifest.json').is_file()
bound_path='output/cv13-holiday-art-candidates-3.190/bound.json';bound=read(bound_path)
assert bound['status']=='BOUND_PENDING_ACTUAL_APP_REVIEW' and len(bound['assets'])==8
bound.update(status='BOUND_AND_RUNTIME_REVIEWED_BOUNDED_PASS',root_verification='output/home-weekend-context-3.191/verification.json',learning_review='output/judges/cv13-holiday-context-learning-3.191.json',product_review='output/judges/cv13-holiday-context-product-3.191.json')
write(bound_path,bound)
judges=['output/judges/cv13-holiday-art-final-3.190.json','output/judges/cv13-holiday-context-learning-3.191.json','output/judges/cv13-holiday-context-product-3.191.json']
cp={'status':'COMPLETE_BOUNDED_CV13_HOLIDAY_IMAGE_INTEGRATION','build':'3.191/263','sources_sha256':hashes,'root_validation':'output/home-weekend-context-3.191/verification.json','independent_reports':judges,'snapshot':'output/reference-snapshot-3.191',
 'proof':[
  'Eight editable actor-neutral SVG images for cv13 were independently checked at 112px and 190px, including the tomorrow cell progression and good-luck/goodbye actions. All eight exact WebP exports are bound with accessible alternatives.',
  'Ninety-one root browser cases cover the three latest story contexts, 36 exact cached/offline dialogue images, both learner gender profiles on cv13’s eight responses, the two invitation choices, optional English help and Spanish isolation.',
  'Learning and product judges independently pass the actual integrated cv13 screens. Full replies, omitted-act and wrong-goal controls retain their intended scoring; invitation branches remain fictional and do not save learner preferences.',
  'The cv13 question/answer mismatch was separately corrected at 3.190 and its fixed Jonas/Puck line was regenerated and reviewed. Product/learning checks confirm this exact source and recording remain aligned.',
  'Lithuanian and Spanish structure checks and the 1,844-file package pass. CEFR path, FSRS, earned progress and grading source remain unchanged.'
 ],
 'open_findings':[
  'Continue with the next Lithuanian PATH conversations cv29 (lake plan) and cv30 (late arrival), then the remaining unreviewed PATH image/story scenes.',
  'The full bilingual illustration audit and original first-conversation storybook parity review are not complete.',
  'A whole-course varied-skill transfer review, real learner retention/fluency evidence, native acoustic certification and whole-reference CEFR readiness remain open.',
  'The full Lithuanian audio sweep still has six unrelated low-volume Orus/Despina clips in cv35:5, cv35:7 and cv35:9; this batch did not change them.'
 ],'limits':['The 91 UI/browser controls and two bounded judges are not a human learning study or proof of fluency.','Some incoming partner forms are scaffolded by the existing source context rather than individually taught as productive cards; see learning report limits.','No commit, push or deployment was made.']}
write('output/cv13-holiday-art-candidates-3.190/checkpoint.json',cp)
loop_path='docs/review/lithuanian-release-loop-2026-11-29.json';loop=read(loop_path)
assert not any(x.get('round')==52 for x in loop['review_rounds'])
loop['current_review_build']=cp['build'];loop['review_rounds'].append(dict(round=52,**cp,checkpoint='output/cv13-holiday-art-candidates-3.190/checkpoint.json'))
loop['independent_dispositions']['cv13_holiday_images']=judges
loop['open_work'][:4]=cp['open_findings'];write(loop_path,loop)
readme=(R/'README.md').read_text(encoding='utf8');marker='Local **3.190/262**';assert marker in readme
readme=readme.replace(marker,'Local **3.191/263** integrates eight independently reviewed Lithuanian holiday-conversation pictures. Ninety-one browser cases, 36 offline images, both language checks, independent learning/product reviews and packaging pass. The next lake and late-arrival scenes, full bilingual image audit, six older quiet clips and whole-course fluency/CEFR review remain open.\n\n'+marker,1)
(R/'README.md').write_text(readme,encoding='utf8')
changelog=(R/'CHANGELOG.md').read_text(encoding='utf8');pos=changelog.index('\n\n')
changelog=changelog[:pos]+'\n\n- **3.191 / build263** (local; bounded independent passes) Eight reviewed editable images now support cv13’s seaside holiday, friend visit, one-week stay, bus choice, Jonas invitation, tomorrow’s work and farewell. Ninety-one browser cases, 36 cached/offline images, two integration judges, both language checks and the 1,844-file package pass. Remaining Lithuanian PATH image work, six unrelated quiet audio clips, the bilingual image census, human learning evidence and CEFR readiness remain open.'+changelog[pos:]
(R/'CHANGELOG.md').write_text(changelog,encoding='utf8')
print(json.dumps({'status':cp['status'],'build':cp['build'],'cases':len(root['cases']),'assets':8,'snapshot':cp['snapshot'],'open_findings':len(cp['open_findings'])}))
