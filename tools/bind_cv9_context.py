"""Bind the reviewed cv9 cues into lithuanian-dialogue-context.js and the alt-text register (3.210).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    "cv9-sick-v1": "A sick face beside a thermometer.",
    "cv9-headache-v1": "A pained face with red pain marks at the head.",
    "cv9-fever-unknown-v1": "A person shrugging beside a thermometer with a question mark.",
    "cv9-fever-yes-v1": "A yes mark and a thermometer up high: a fever.",
    "cv9-repeat-v1": "An ear and a repeat arrow with a question mark: say it again?",
    "cv9-got-it-price-v1": "A check for understood, the medicine, and a euro sign with a question mark."
}

BLOCK = """
/* (3.219) cv9: picture-led replies and picture choices. Each caption names every part the reply needs; the English sentence
   stays behind help. */
function pharmacyApply(by){
 install(by?.cv9,'You wake up with a headache and walk into a pharmacy. Jurgita is at the counter. The illness is a practice story.','cv9-sick-v1',[
  ['Say what is wrong','cv9:1'],['Say where it hurts','cv9:3'],['Answer about a fever','cv9:5'],['Check the dose','cv9:7'],['Pay','cv9:11']
 ],{}, {}, {}, {'cv9:5':{prompt:'Choose how to answer Jurgita.',options:[
  homeWeekendChoice('cv9-fever-unknown-v1','A shrug beside a thermometer','A fever? · you do not know'),
  homeWeekendChoice('cv9-fever-yes-v1','Yes mark and a high thermometer','A fever? · yes, you have one')
 ]}});
 const c=by?.cv9;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv9:1':homeWeekendBeat('cv9-sick-v1','Greet her · say you are sick'),
   'cv9:3':homeWeekendBeat('cv9-headache-v1','What hurts · your head'),
   'cv9:5o0':homeWeekendBeat('cv9-fever-unknown-v1','A fever? · you do not know'),
   'cv9:5o1':homeWeekendBeat('cv9-fever-yes-v1','A fever? · yes, you have one'),
   'cv9:7':homeWeekendBeat('cv9-repeat-v1','Ask if she can repeat that'),
   'cv9:9':homeWeekendBeat('cv9-got-it-price-v1','You got it · ask how much it costs'),
   'cv9:11':homeWeekendBeat('card-question-v1','Ask if you can pay by card'),
   'cv9:13':homeWeekendBeat('cv31-thanks-bye-v1','Thank her very much · say goodbye')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'pharmacyApply' not in s, 'already bound'
anchor = " checkinApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n pharmacyApply(by);", 1)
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
print(json.dumps({'bound': names, 'replyBeats': 8}))
