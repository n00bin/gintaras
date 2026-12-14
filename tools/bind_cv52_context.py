"""Bind the reviewed cv52 cues into lithuanian-dialogue-context.js and the alt-text register (3.210).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    "cv52-too-much-v1": "A tall pile of work, a report and a calendar marked Friday.",
    "cv52-check-tables-v1": "A table of figures with a check and a question mark: could you check the figures?",
    "cv52-tomorrow-help-v1": "A calendar pointing to tomorrow with a check, and help passed back to the colleague next time."
}

BLOCK = """
/* (3.214) cv52: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The workload is a practice detail. */
function helpApply(by){
 install(by?.cv52,'You are overloaded at work and ask your colleague Petras for help.','cv52-too-much-v1',[
  ['Explain the problem','cv52:1'],['Ask for help','cv52:3'],['Agree on timing','cv52:5']
 ],{}, {}, {}, {});
 const c=by?.cv52;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv52:1':homeWeekendBeat('cv52-too-much-v1','You have too much work · the report must be ready by Friday'),
   'cv52:3':homeWeekendBeat('cv52-check-tables-v1','That would be great · ask him to check the figures in the tables'),
   'cv52:5':homeWeekendBeat('cv52-tomorrow-help-v1','Tomorrow is fine · next time you will help him')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'helpApply' not in s, 'already bound'
anchor = " holidayApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n helpApply(by);", 1)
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
print(json.dumps({'bound': names, 'replyBeats': 3}))
