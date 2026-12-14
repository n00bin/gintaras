"""Bind the reviewed cv33 police cues into lithuanian-dialogue-context.js and the alt-text register (3.205).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    'cv33-robbed-v1': 'A masked thief runs off with a red bag; a red exclamation mark.',
    'cv33-yesterday-town-v1': 'A calendar pointing back one day beside town buildings.',
    'cv33-passport-money-v1': 'A passport plus a stack of banknotes.',
    'cv33-fine-no-doctor-v1': 'A smiling face beside a crossed-out doctor bag.',
    'cv33-embassy-where-v1': 'A columned embassy building with a flag and a question mark.',
    'cv33-thanks-much-v1': 'One big heart and two small hearts.',
}

BLOCK = """
/* (3.205) cv33 at the police station: picture-led replies. Each caption names every part the reply needs; the English
   sentence stays behind help. The theft belongs to the scene, not the learner. */
function policeApply(by){
 install(by?.cv33,'Back in Vilnius, your bag is stolen in the old town. You go to the police station; Andrius is on duty.','cv33-robbed-v1',[
  ['Say what happened','cv33:1'],['When and where','cv33:3'],['What was taken','cv33:5'],['Do you need a doctor?','cv33:7'],['Ask about the embassy','cv33:9'],['Thank him','cv33:11'],['Say goodbye','cv33:13']
 ],{}, {}, {}, {});
 const c=by?.cv33;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv33:1':homeWeekendBeat('cv33-robbed-v1','Say you have been robbed'),
   'cv33:3':homeWeekendBeat('cv33-yesterday-town-v1','When and where · yesterday · in town'),
   'cv33:5':homeWeekendBeat('cv33-passport-money-v1','What was taken · your passport · and your money'),
   'cv33:7':homeWeekendBeat('cv33-fine-no-doctor-v1','A doctor? · no, you are fine'),
   'cv33:9':homeWeekendBeat('cv33-embassy-where-v1','The embassy · ask where it is'),
   'cv33:11':homeWeekendBeat('cv33-thanks-much-v1','Thank him'),
   'cv33:13':homeWeekendBeat('cv31-thanks-bye-v1','Thank him · say goodbye')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'policeApply' not in s, 'already bound'
anchor = " doctorApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n policeApply(by);", 1)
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
print(json.dumps({'bound': names, 'replyBeats': 7}))
