"""Bind the reviewed cv64 cues into lithuanian-dialogue-context.js and the alt-text register (3.210).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    "cv64-context-v1": "A microphone with a fair question, and an explanation to give.",
    "cv64-retraining-v1": "Yes, and every employee gets retraining (a book) and severance pay (money).",
    "cv64-orders-fell-v1": "Falling orders, down by a third, and twice as many people you do not want to lay off.",
    "cv64-first-to-know-v1": "You cannot promise what you do not know, but the employees will be the first to learn."
}

BLOCK = """
/* (3.218) cv64: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The company is a practice role. */
function spokespersonApply(by){
 install(by?.cv64,'You are a company spokesperson. A journalist asks a hostile question about job cuts.','cv64-context-v1',[
  ['Accept the question','cv64:1'],['Say what you offer','cv64:3'],['Explain the numbers','cv64:5'],['Be honest','cv64:7']
 ],{}, {}, {}, {});
 const c=by?.cv64;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv64:1':homeWeekendBeat('cv64-context-v1','You understand why it looks that way · it is a legitimate question · ask to explain the context'),
   'cv64:3':homeWeekendBeat('cv64-retraining-v1','You completely agree · that is why every employee is offered retraining · and severance pay above what the law requires'),
   'cv64:5':homeWeekendBeat('cv64-orders-fell-v1','The profit was a one-off · orders fell by almost a third this year · you do not want to wait until twice as many must go'),
   'cv64:7':homeWeekendBeat('cv64-first-to-know-v1','You cannot promise what you do not know and do not want to mislead · the employees themselves will be the first to learn of changes')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'spokespersonApply' not in s, 'already bound'
anchor = " amendsApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n spokespersonApply(by);", 1)
names = list(ALTS)
reg = "function image(key,g){"
assert s.count(reg) == 1
s = s.replace(reg, "diagramNames.push(" + ','.join(repr(n) for n in names) + ");\nObject.assign(descriptions," + json.dumps(ALTS, ensure_ascii=False) + ");\n" + reg, 1)
end = "/* Image-first conversation cues for the Lithuanian lake and late-arrival scenes. */"
assert s.count(end) == 1
s = s.replace(end, BLOCK.strip('\n') + "\n\n" + end, 1)
CTX.write_text(s, encoding='utf-8', newline='')
alts = json.loads(ALT.read_text(encoding='utf-8'))
alts.update(ALTS)
ALT.write_text(json.dumps(alts, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'bound': names, 'replyBeats': 4}))
