"""Bind the reviewed cv36 job-interview cues into lithuanian-dialogue-context.js and the alt-text register (3.207).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    'cv36-from-two-years-v1': 'A globe with a pin, an arrow to the Lithuanian flag and two calendars marked 2.',
    'cv36-reception-v1': 'A yes mark and a person behind a hotel reception desk with a bell.',
    'cv36-languages-v1': 'Speech bubbles marked EN and FR, and a smaller one marked LT.',
    'cv36-people-learn-v1': 'Two speech bubbles, a book with Lithuanian flag colours and an upward arrow.',
    'cv36-shifts-start-v1': 'A yes mark, a sun and a moon for day and night shifts, a calendar and a question mark.',
    'cv36-great-thanks-v1': 'Two speech bubbles, a star and a heart.',
}

BLOCK = """
/* (3.207) cv36 job interview: picture-led replies. Each caption names every part the reply needs; the English sentence
   stays behind help. The home country in cv36:1 is any country the course knows; the work history is a practice role. */
function interviewApply(by){
 install(by?.cv36,'A job interview at a hotel. Rasa, the manager, asks you questions. Your past job here is a practice role.','cv36-from-two-years-v1',[
  ['Introduce yourself','cv36:1'],['Your experience','cv36:3'],['Your languages','cv36:5'],['Why this job','cv36:7'],['Shifts and start','cv36:9'],['Thank her','cv36:11']
 ],{}, {}, {}, {});
 const c=by?.cv36;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv36:1':homeWeekendBeat('cv36-from-two-years-v1','Greet her · where you are from · two years living in Lithuania'),
   'cv36:3':homeWeekendBeat('cv36-reception-v1','Yes · you worked at reception'),
   'cv36:5':homeWeekendBeat('cv36-languages-v1','You speak English · French · and a little Lithuanian'),
   'cv36:7':homeWeekendBeat('cv36-people-learn-v1','You like dealing with people · and want to learn Lithuanian better'),
   'cv36:9':homeWeekendBeat('cv36-shifts-start-v1','It suits you · ask when you can start'),
   'cv36:11':homeWeekendBeat('cv36-great-thanks-v1','Great · thank her for the interview')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'interviewApply' not in s, 'already bound'
anchor = " clinicApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n interviewApply(by);", 1)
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
print(json.dumps({'bound': names, 'replyBeats': 6}))
