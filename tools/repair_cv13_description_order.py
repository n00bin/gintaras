import json
from pathlib import Path
R=Path(__file__).resolve().parents[1];p=R/'lithuanian-dialogue-context.js';s=p.read_text(encoding='utf8')
names=['holiday-seaside-v1','visit-friends-v1','one-week-v1','no-train-choose-bus-v1','invite-yes-fun-v1','invite-think-v1','tomorrow-work-v1','good-luck-bye-v1']
alt=json.loads((R/'tools/dialogue_cue_alt_text.json').read_text(encoding='utf8'));vals={k:alt[k] for k in names}
block='Object.assign(descriptions,'+json.dumps(vals,ensure_ascii=False,separators=(',',':'))+');\n'
assert s.count(block)==1;s=s.replace(block,'',1);at=s.index('function image(key,g)');s=s[:at]+block+s[at:];p.write_text(s,encoding='utf8')
print('Moved cv13 alt text registration after the shared descriptions object initializes.')
