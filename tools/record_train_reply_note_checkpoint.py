"""Record round46 after actual reply-support and independent keyboard rechecks."""
import hashlib,json
from pathlib import Path
R=Path(__file__).resolve().parents[1];O=R/'output/train-reply-note-3.183'
t=json.loads((O/'verification.json').read_text(encoding='utf8'))
assert t['passed'] and len(t['cases'])==23
hashes=t['sources_sha256']
assert all(hashlib.sha256((R/f).read_bytes()).hexdigest()==h for f,h in hashes.items())
judges=['output/judges/train-reply-note-learning-reviewed-3.183.json','output/judges/train-reply-note-product-reviewed-3.183.json']
for p in judges:
 j=json.loads((R/p).read_text(encoding='utf8'));assert j['status']=='PASS_BOUNDED' and hashes['index.html'] in json.dumps(j),p
cp=dict(status='COMPLETE_BOUNDED_TRAIN_REPLY_EXPLANATION',build='3.183/255',sources_sha256=hashes,
 design_review='output/judges/train-reply-note-design-3.182.json',independent_reports=judges,
 initial_reports=['output/judges/train-reply-note-learning-3.183.json','output/judges/train-reply-note-product-3.183.json'],
 proof=[
  'Original finish-time question and twelve-hour duration reply remain exact. A source-bound unvoiced explanation says Agne has given duration, not her finishing time. It is optional guided clarification, not a rewritten or aligned native exemplar.',
  'Text mode places explanation after the readable native reply. Listening initially hides it with the transcript; a dedicated Meaning and context button exposes it after transcript reveal. Resume history restores the same reading support without inventing hearing credit.',
  'Judges found the ordinary typing-ahead shortcut consumed Space on the new focused button. A narrow Enter/Space exemption preserves native activation of that button and leaves other keyboard shortcuts unchanged.',
  'Twenty-three root controls cover both saved genders, both phone widths, actual incoming replies, authored resumed history, click/Enter/Space, unchanged draft and ahead buffer, no word/reply/log/profile/hearing awards, unrelated replies and Spanish isolation. Both final independent reviews pass their recorded bounded controls.',
  'The explanation is visually separated from the translation. Native packs/audio, original translations, published IDs, answer validators, credit rules, CEFR path, FSRS and earned progress remain unchanged against3.182. Both-language structure, data/ID safety and packaging pass.'
 ],open_findings=[
  'Complete cv26 train picture/context and selected learner-work roles, starting with seven private SVG/PNG/WebP candidates in output/train-context-art-review; they are not bound or approved by this checkpoint.',
  'Keep the native duration-versus-finishing-time source-quality follow-up open. Optional explanation does not prove a learner noticed or can repair the non-answer.',
  'Continue the whole Lithuanian reference varied-skill, image/context, writing and transfer review before other-language expansion.'
 ],limits=t['limits']+['Complete CEFR release remains not ready; no native acoustic certification, human retention/fluency guarantee, commit, push or deployment.'])
(O/'checkpoint.json').write_text(json.dumps(cp,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
p=R/'docs/review/lithuanian-release-loop-2026-11-29.json';d=json.loads(p.read_text(encoding='utf8'));assert not any(r.get('round')==46 for r in d['review_rounds']);d['current_review_build']=cp['build'];d['review_rounds'].append(dict(round=46,**cp,checkpoint='output/train-reply-note-3.183/checkpoint.json'));d['independent_dispositions']['train_reply_note']=judges;d['open_work'][0]=cp['open_findings'][0];p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
p=R/'README.md';s=p.read_text(encoding='utf8');i=s.index('Local **3.182/254**');s=s[:i]+'Local **3.183/255** offers a clear explanation of the train conversation’s duration-versus-finishing-time mismatch after reading or an explicit listening-meaning reveal. The new meaning button works with click, Enter and Space without entering a draft or earning listening credit. Twenty-three root controls and two final independent reviews pass. The original native reply remains a non-answer, and the full train picture upgrade remains open.\n\n'+s[i:];p.write_text(s,encoding='utf8')
p=R/'CHANGELOG.md';s=p.read_text(encoding='utf8');i=s.index('\n\n');s=s[:i]+'\n\n- **3.183 / build255** (local; bounded independent pass) Optional train-reply context distinguishes working twelve hours from a finishing clock time. Listening keeps the explanation behind transcript/meaning reveal; text places it after the native reply. Click, Enter and Space work without draft capture or hearing credit. Twenty-three root controls and two final independent reviews pass; native content, validators, CEFR, FSRS and saved progress remain preserved.'+s[i:];p.write_text(s,encoding='utf8');print('Recorded round46 optional train reply explanation; source-quality and image work remain open.')
