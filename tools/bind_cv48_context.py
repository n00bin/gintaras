"""Bind the reviewed cv48 cues into lithuanian-dialogue-context.js and the alt-text register (3.210).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    "cv48-heard-disagree-v1": "An ear for \"I heard\", a no mark for disagreeing, and a light bulb for a good idea.",
    "cv48-more-people-v1": "A globe, a crossed-out car, and more people coming.",
    "cv48-buses-permits-v1": "A yes mark, a bus, and a disability permit sign.",
    "cv48-sometimes-right-v1": "A heart, the friend, and a check mark: you are right too."
}

BLOCK = """
/* (3.213) cv48: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The opinion is a practice role. */
function newsApply(by){
 install(by?.cv48,'Over coffee, your friend Vytautas brings up a news story about banning cars from the old town. Your opinion here is a practice role.','cv48-heard-disagree-v1',[
  ['Disagree politely','cv48:1'],['Give an example','cv48:3'],['Add a condition','cv48:5'],['End on good terms','cv48:7']
 ],{}, {}, {}, {});
 const c=by?.cv48;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv48:1':homeWeekendBeat('cv48-heard-disagree-v1','You heard · but you disagree · you think it is a good idea'),
   'cv48:3':homeWeekendBeat('cv48-more-people-v1','In other countries · when cars were banned · more people came'),
   'cv48:5':homeWeekendBeat('cv48-buses-permits-v1','True · so more buses are needed · and permits for people with disabilities'),
   'cv48:7':homeWeekendBeat('cv48-sometimes-right-v1','Thank him · sometimes he is right too')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'newsApply' not in s, 'already bound'
anchor = " billApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n newsApply(by);", 1)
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
