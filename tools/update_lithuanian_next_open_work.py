import json
from pathlib import Path
r=Path(__file__).resolve().parents[1]
p=r/'docs/review/lithuanian-release-loop-2026-11-29.json'
d=json.loads(p.read_text(encoding='utf8'))
d['independent_dispositions']['cv13_learning_design']='output/judges/next-path-cv13-learning-design-3.189.json'
d['open_work'][0]='Fix cv13 question/answer mismatch (Jonas asks “With whom?”; reply says “I will visit friends”) with reviewed Lithuanian/English wording and synchronized audio before adding its image cues; then continue the next uncovered Lithuanian PATH scenes.'
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print('Updated the active open-work record with the independently confirmed cv13 source/audio blocker.')
