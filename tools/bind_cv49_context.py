"""Bind the reviewed cv49 cues into lithuanian-dialogue-context.js and the alt-text register (3.210).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    "cv49-patience-listen-v1": "An hourglass for patience, an ear for listening, and two people calming a conflict.",
    "cv49-delegate-v1": "A person with too many tasks, and an arrow handing work to a team.",
    "cv49-lead-team-v1": "A person above a team with an upward arrow: more responsibility, leading a team.",
    "cv49-dept-learn-v1": "An office building for a department, an open book and an upward arrow: keep learning."
}

BLOCK = """
/* (3.213) cv49: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The career story is a practice role. */
function leaderApply(by){
 install(by?.cv49,'A job interview for a team leader position. Irena from HR asks you hard questions.','cv49-patience-listen-v1',[
  ['Your strength','cv49:1'],['Your weakness','cv49:3'],['Why this job','cv49:5'],['In five years','cv49:7']
 ],{}, {}, {}, {});
 const c=by?.cv49;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv49:1':homeWeekendBeat('cv49-patience-listen-v1','Your strength is patience · you can listen · and resolve conflicts calmly'),
   'cv49:3':homeWeekendBeat('cv49-delegate-v1','Sometimes you try too hard to do everything yourself · but you are learning to delegate'),
   'cv49:5':homeWeekendBeat('cv49-lead-team-v1','You want more responsibility · and the chance to lead a team'),
   'cv49:7':homeWeekendBeat('cv49-dept-learn-v1','You hope to run a department · and keep learning')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'leaderApply' not in s, 'already bound'
anchor = " newsApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n leaderApply(by);", 1)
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
