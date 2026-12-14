"""Keep the current work list separate from superseded historical checkpoint notes."""
import json
from pathlib import Path
R=Path(__file__).resolve().parents[1];p=R/'docs/review/lithuanian-release-loop-2026-11-29.json';d=json.loads(p.read_text(encoding='utf8'));assert d['current_review_build']=='3.178/250'
c=json.loads((R/'output/story-needs-3.178/census.json').read_text(encoding='utf8'))['quick_picture_coverage'];assert c['supported']==157 and c['total']==505 and len(c['chapters'])==14
if not any(a.get('reconciled_at_build')=='3.178/250' for a in d.get('historical_open_work',[])):
 d.setdefault('historical_open_work',[]).append(dict(reconciled_at_build='3.178/250',reason='Checkpoint notes accumulated historical coverage and already-repaired prerequisites. Retained here for traceability; the current list follows reviewed source state.',entries=d['open_work']))
d['current_picture_coverage']=dict(**c,evidence='output/story-needs-3.178/census.json',limits='Metadata reach only; specific image meanings and app flows require their own bounded reviews.')
d['independent_dispositions']['next_conversation_context']='output/judges/next-conversation-context-3.178.json'
d['open_work']=[
'Implement and independently review the next actual-path picture/context batch: cv28 moving help, cv5 market shopping and cv12 jacket shopping. Baseline: output/judges/next-conversation-context-3.178.json. Private diagram drafts are not approved app bindings.',
'Continue source-bound picture/context and role review beyond the four full storybooks and ten context-cue chapters. Current metadata reaches157of505Quick cards across14chapters; this does not approve the remaining348cards.',
'Extend image/context-led writing beyond reviewed word-recall scopes and the four market questions; preserve support/independence accounting, source preparation and strict meaning checks.',
'Continue actual-route teaching review for answer-copying, position/pattern shortcuts, varied receptive/productive/interaction practice and honest skill evidence. Independent reading/listening plans and saved support/drafts are already repaired in the recorded rounds.',
'Complete the remaining native/CEFR descriptor, genre breadth and assessment-calibration review described by the curriculum audit; a structural pass alone is not a complete CEFR product pass.',
'Gather native and delayed real-learner feedback on the implied-meaning and varied higher-skill tasks. Keep this outcome validation distinct from software release checks and any promise of fluency.',
'Use the reviewed Lithuanian structure as the reference before expanding other languages, then independently audit their own forms, images, audio and learner flows. Spanish structural/isolation checks do not constitute equivalent teaching/art approval.'
]
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8');print('Reconciled current review scope; all superseded notes retained in history.')
