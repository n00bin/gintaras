"""Bind the reviewed cv32 doctor cues into lithuanian-dialogue-context.js and the alt-text register (3.205).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    'cv32-caught-cold-v1': 'A person with a runny nose and a tissue box beside a snowflake and cold wind.',
    'cv32-cough-runny-v1': 'A yes mark, a person coughing with a runny nose, and a tissue box.',
    'cv32-head-spinning-v1': 'A yes mark beside a face with spinning swirls above it.',
    'cv32-back-hurts-v1': 'A no mark beside a person with a red pain mark on the back.',
    'cv32-need-medicine-v1': 'A medicine bottle and pills with a question mark.',
    'cv32-sea-allowed-v1': 'A person, an arrow toward the sea and a question bubble.',
    'cv32-agree-thanks-v1': 'A green check beside a big heart and a small heart.',
    'cv32-feel-better-v1': 'A smiling face beside an upward arrow and a heart.',
}

BLOCK = """
/* (3.205) cv32 at the doctor's: picture-led replies. Each caption names every part the reply needs; the English sentence
   stays behind help. The illness is the scene's, not the learner's real health. */
function doctorApply(by){
 install(by?.cv32,'Too long on a windy beach: you caught a cold. The hotel sends you to a doctor, Daiva.','cv32-caught-cold-v1',[
  ['Say what is wrong','cv32:1'],['Describe the symptoms','cv32:3'],['Headache?','cv32:5'],['Ask about medicine','cv32:7'],['Ask about the sea','cv32:9'],['Thank the doctor','cv32:11'],['At the check-up','cv32:14']
 ],{}, {}, {}, {'cv32:5':{prompt:'Choose how to answer Daiva.',options:[
  homeWeekendChoice('cv32-head-spinning-v1','Yes mark and a dizzy face','Headache? · yes, your head is spinning'),
  homeWeekendChoice('cv32-back-hurts-v1','No mark and a sore back','Headache? · no, but your back hurts')
 ]}});
 const c=by?.cv32;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv32:1':homeWeekendBeat('cv32-caught-cold-v1','Greet her · say you caught a cold'),
   'cv32:3':homeWeekendBeat('cv32-cough-runny-v1','Yes · you are coughing · and you have a runny nose'),
   'cv32:5o0':homeWeekendBeat('cv32-head-spinning-v1','Headache? · yes, your head is spinning'),
   'cv32:5o1':homeWeekendBeat('cv32-back-hurts-v1','Headache? · no, but your back hurts'),
   'cv32:7':homeWeekendBeat('cv32-need-medicine-v1','Medicine · ask if you need it'),
   'cv32:9':homeWeekendBeat('cv32-sea-allowed-v1','The sea · ask if you may go'),
   'cv32:11':homeWeekendBeat('cv32-agree-thanks-v1','Agree · thank her very much'),
   'cv32:14':homeWeekendBeat('cv32-feel-better-v1','You feel better · thank her')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'doctorApply' not in s, 'already bound'
anchor = " klaipedaApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n doctorApply(by);", 1)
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
