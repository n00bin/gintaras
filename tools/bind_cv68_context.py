"""Bind the reviewed cv68 cues into lithuanian-dialogue-context.js and the alt-text register (3.210).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    "cv68-no-fake-v1": "The funding matters, but changed figures are crossed out.",
    "cv68-reputation-v1": "If they check, both the money and the organisation are lost.",
    "cv68-honest-three-hundred-v1": "Honest results for three hundred, and a plan to reach more next year.",
    "cv68-eye-plan-v1": "Looking them in the eye, and helping to prepare a strong plan."
}

BLOCK = """
/* (3.218) cv68: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The report is a practice scene. */
function ethicsApply(by){
 install(by?.cv68,'Your boss asks you to change figures in a report to a funder. Refuse firmly but tactfully.','cv68-no-fake-v1',[
  ['Refuse politely','cv68:1'],['Name the risk','cv68:3'],['Offer another way','cv68:5'],['Offer help','cv68:7']
 ],{}, {}, {}, {});
 const c=by?.cv68;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv68:1':homeWeekendBeat('cv68-no-fake-v1','You understand how much this funding means to you all · but you cannot put down figures that do not match reality'),
   'cv68:3':homeWeekendBeat('cv68-reputation-v1','Perhaps they will not check · but if they did · you would risk not only the funding but the whole organisation’s reputation'),
   'cv68:5':homeWeekendBeat('cv68-honest-three-hundred-v1','No · you suggest honestly showing the results for the three hundred participants · and explaining how you will reach more next year'),
   'cv68:7':homeWeekendBeat('cv68-eye-plan-v1','Then at least you will be able to look them in the eye · and you would gladly help prepare a strong plan so it does not happen')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'ethicsApply' not in s, 'already bound'
anchor = " badNewsApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n ethicsApply(by);", 1)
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
