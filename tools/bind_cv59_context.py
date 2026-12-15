"""Bind the reviewed cv59 cues into lithuanian-dialogue-context.js and the alt-text register (3.210).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    "cv59-not-clear-cut-v1": "A heart for understanding, the AI robot, and balanced scales: it is not so clear-cut.",
    "cv59-faster-check-v1": "A fast robot, a target hit off-centre, and a person checking the facts.",
    "cv59-new-tasks-v1": "A task changing, and a new task with a star that nobody imagines yet.",
    "cv59-work-with-v1": "A person and the AI robot working together, and VS crossed out."
}

BLOCK = """
/* (3.216) cv59: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The opinions are a practice role. */
function aiApply(by){
 install(by?.cv59,'Your colleague Karolis thinks artificial intelligence will soon replace your whole team. You disagree, politely.','cv59-not-clear-cut-v1',[
  ['Acknowledge','cv59:1'],['Add a limit','cv59:3'],['Look ahead','cv59:5'],['Suggest a way','cv59:7']
 ],{}, {}, {}, {});
 const c=by?.cv59;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv59:1':homeWeekendBeat('cv59-not-clear-cut-v1','You understand his worry · but you do not think it is so clear-cut'),
   'cv59:3':homeWeekendBeat('cv59-faster-check-v1','Faster, yes · but not always more accurate · someone has to check the facts and take responsibility'),
   'cv59:5':homeWeekendBeat('cv59-new-tasks-v1','Likely some tasks will change · but new ones will appear · ones we cannot even imagine today'),
   'cv59:7':homeWeekendBeat('cv59-work-with-v1','You think it is worth learning to work with it · instead of trying to compete with it')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'aiApply' not in s, 'already bound'
anchor = " hotelApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n aiApply(by);", 1)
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
