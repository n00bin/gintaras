"""Record round48 after exact paired-address playback and independent checks."""
import hashlib,json
from pathlib import Path
R=Path(__file__).resolve().parents[1];O=R/'output/laura-question-3.185'
t=json.loads((O/'verification.json').read_text(encoding='utf8'));assert t['passed'] and len(t['cases'])==10
hashes=t['sources_sha256'];assert all(hashlib.sha256((R/p).read_bytes()).hexdigest()==h for p,h in hashes.items())
judges=['output/judges/laura-female-question-learning-3.185.json','output/judges/laura-female-question-product-3.185.json']
for p in judges:
 d=json.loads((R/p).read_text(encoding='utf8'));assert d['status']=='PASS_BOUNDED' and hashes['index.html'] in json.dumps(d),p
cp=dict(status='COMPLETE_BOUNDED_LAURA_FEMALE_ADDRESS',build='3.185/257',sources_sha256=hashes,
 baseline='output/judges/next-conversation-context-3.184.json',
 design_review='output/judges/laura-female-question-design-3.184.json',independent_reports=judges,
 proof=[
  'The female learner replies in cv27 already used pavargusi/laiminga, but fixed Laura still asked the masculine tired-form question. The saved-female profile now pairs Gerai. Tu pavargusi? with its exact reviewed2.088-second Laomedeia recording; male/default restores the original utterance/recording.',
  'One bounded existing-integration synthesis request generated the private clip; duplicate paid requests are refused. The public8352-byte file matches reviewed hash3877c7dff3238ac3d6a468b9dcf7fb6d097ee07191aae28443de561d09f992a2. Laura keeps her named voice, independently of the learner’s gender.',
  'Ten root controls pass repeated female/male/default switching with no progress writes, existing Egle regression, saved-gender reload/actual conversation, real ordinary player and full-practice listener completion, cached offline playback, exact206byte-range recovery and Spanish isolation.',
  'Both independent judges pass their recorded actual switching/UI/media/recovery checks. Female and original male recordings complete under fixed Laura; no hearing, word-memory or proficiency awards arise from changing the profile or reading the question.',
  'Native packs, original male and earlier Egle audio bytes, published IDs, context/goal repairs, grading/credit, CEFR, FSRS and earned progress remain protected. Both-language structure, data/ID safety and1799-file packaging pass.'
 ],open_findings=[
  'Finish the incoming learner-address semantic audit across210candidate lines. A newly flagged opposite-gender case cv52:0 addresses both male/female profiles with pavargusi; complete source/actual-role verification and paired correction if confirmed.',
  'Continue next actual PATH conversations cv27/cv7/cv6 from the preserved full-source design baseline; their full image/context upgrades remain open.',
  'Whole-reference varied-skill, writing, transfer and native source-quality review remains open before other-language expansion.'
 ],limits=t['limits']+['The210-line inventory uses English you/your and explicit Lithuanian tu/jūs; it is a candidate screen, not proof of every implicit learner address.','Complete CEFR release remains not ready. No native acoustic/fluency certificate, commit, push or deployment.'])
(O/'checkpoint.json').write_text(json.dumps(cp,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
p=R/'docs/review/lithuanian-release-loop-2026-11-29.json';d=json.loads(p.read_text(encoding='utf8'));assert not any(r.get('round')==48 for r in d['review_rounds']);d['current_review_build']=cp['build'];d['review_rounds'].append(dict(round=48,**cp,checkpoint='output/laura-question-3.185/checkpoint.json'));d['independent_dispositions']['laura_female_question']=judges;d['independent_dispositions']['next_conversation_context']='output/judges/next-conversation-context-3.184.json';d['open_work'].insert(0,cp['open_findings'][0]);p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
p=R/'README.md';s=p.read_text(encoding='utf8');i=s.index('Local **3.184/256**');s=s[:i]+'Local **3.185/257** corrects Laura’s incoming question for a saved female learner with paired text and a reviewed recording in Laura’s existing voice. Male/default dialogue and the earlier restaurant correction remain intact. Ten root switching/media/offline controls and two independent reviews pass without progress changes. A broader incoming-address audit is underway before continuing the next image batch.\n\n'+s[i:];p.write_text(s,encoding='utf8')
p=R/'CHANGELOG.md';s=p.read_text(encoding='utf8');i=s.index('\n\n');s=s[:i]+'\n\n- **3.185 / build257** (local; bounded independent pass) Laura’s tired-form question now agrees with the saved female learner in text and the paired Laomedeia recording. Male/default restores the original source; fixed speaker, earlier restaurant audio, IDs, CEFR, FSRS and progress remain protected. Ten root gender/reload/real-playback/offline controls and two independent reviews pass. The wider incoming-address audit continues.'+s[i:];p.write_text(s,encoding='utf8');print('Recorded round48 Laura paired question; wider incoming-address audit remains open.')
