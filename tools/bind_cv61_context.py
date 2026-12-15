"""Bind the reviewed cv61 cues into lithuanian-dialogue-context.js and the alt-text register (3.210).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    "cv61-caring-v1": "Caring for a sick parent at a bedside, which taught patience and organisation.",
    "cv61-delegate-v1": "A person under a pile of tasks, passing work to others, and a book: learning to delegate.",
    "cv61-grow-v1": "A trophy on a mountain top, then a growing plant and an upward arrow: room to grow and more responsibility.",
    "cv61-lead-team-v1": "A leader with a star in front of a team, and a globe: new markets."
}

BLOCK = """
/* (3.216) cv61: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The career story is a practice role. */
function hardInterviewApply(by){
 install(by?.cv61,'Laima, a director, interviews you for a senior job and asks difficult questions. The answers are a practice role.','cv61-caring-v1',[
  ['Explain a gap','cv61:1'],['Name a weakness','cv61:3'],['Say why you move','cv61:5'],['Say your goal','cv61:7']
 ],{}, {}, {}, {});
 const c=by?.cv61;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv61:1':homeWeekendBeat('cv61-caring-v1','At that time you were caring for your sick father · hard, but it taught you patience and organisation'),
   'cv61:3':homeWeekendBeat('cv61-delegate-v1','Sometimes you take on too much yourself · instead of delegating · lately you are consciously learning to'),
   'cv61:5':homeWeekendBeat('cv61-grow-v1','You achieved everything you could there · you want a place to keep developing and take on more responsibility'),
   'cv61:7':homeWeekendBeat('cv61-lead-team-v1','You hope to lead a team · and help the company expand into new markets')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'hardInterviewApply' not in s, 'already bound'
anchor = " condolenceApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n hardInterviewApply(by);", 1)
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
