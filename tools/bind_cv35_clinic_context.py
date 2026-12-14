"""Bind the reviewed cv35 clinic cues into lithuanian-dialogue-context.js and the alt-text register (3.207).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    'cv35-head-throat-v1': 'A pained face with red pain marks at the head and the throat.',
    'cv35-since-temperature-v1': 'A calendar pointing back a day, a thermometer and a yes mark.',
    'cv35-night-cough-tea-v1': 'A moon, a person coughing, a cup of tea and a honey jar.',
    'cv35-work-question-v1': 'A person, an arrow toward an office building, and a question mark.',
    'cv35-understood-thanks-v1': 'A check mark for understood beside a big heart.',
}

BLOCK = """
/* (3.207) cv35 at the clinic: picture-led replies. Each caption names every part the reply needs; the English sentence
   stays behind help. The illness belongs to the scene, not the learner. */
function clinicApply(by){
 install(by?.cv35,'You feel ill and go to the clinic. Dr Mindaugas sees you.','cv35-head-throat-v1',[
  ['Say what hurts','cv35:1'],['Since when · temperature','cv35:3'],['Cough and medicine','cv35:5'],['Ask about work','cv35:7'],['Thank the doctor','cv35:9']
 ],{}, {}, {}, {});
 const c=by?.cv35;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv35:1':homeWeekendBeat('cv35-head-throat-v1','Greet him · your head · and your throat hurt'),
   'cv35:3':homeWeekendBeat('cv35-since-temperature-v1','Since yesterday · yes, you have a temperature'),
   'cv35:5':homeWeekendBeat('cv35-night-cough-tea-v1','You cough at night · you only drank tea with honey'),
   'cv35:7':homeWeekendBeat('cv35-work-question-v1','Ask if you can go to work'),
   'cv35:9':homeWeekendBeat('cv35-understood-thanks-v1','You understand · thank the doctor')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'clinicApply' not in s, 'already bound'
anchor = " eveningApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n clinicApply(by);", 1)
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
print(json.dumps({'bound': names, 'replyBeats': 5}))
