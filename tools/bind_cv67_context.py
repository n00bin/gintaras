"""Bind the reviewed cv67 cues into lithuanian-dialogue-context.js and the alt-text register (3.210).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    "cv67-post-gone-v1": "A desk crossed out beside Jonas: his post will be abolished.",
    "cv67-department-moves-v1": "His work is fine; the department is moving to another building.",
    "cv67-options-v1": "Three options: move, severance pay, or a personal recommendation.",
    "cv67-door-open-v1": "Take your time, the door is open, and you are sorry."
}

BLOCK = """
/* (3.218) cv67: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The company is a practice role. */
function badNewsApply(by){
 install(by?.cv67,'You are a manager. You must tell your long-serving colleague Jonas that his post is being abolished.','cv67-post-gone-v1',[
  ['Say it plainly','cv67:1'],['Say why','cv67:3'],['Give the options','cv67:5'],['Leave the door open','cv67:7']
 ],{}, {}, {}, {});
 const c=by?.cv67;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv67:1':homeWeekendBeat('cv67-post-gone-v1','Yes, Jonas · you do not want to beat about the bush · after the reorganisation his post will be abolished'),
   'cv67:3':homeWeekendBeat('cv67-department-moves-v1','No, and he should hear it clearly · it is not an assessment of his work · the whole department is being moved to another city'),
   'cv67:5':homeWeekendBeat('cv67-options-v1','He has several options · move with the department · take severance pay · or you will personally recommend him to other companies'),
   'cv67:7':homeWeekendBeat('cv67-door-open-v1','Of course, he can take his time · if he wants to talk again, your door is always open · you are truly very sorry, Jonas')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'badNewsApply' not in s, 'already bound'
anchor = " midnightApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n badNewsApply(by);", 1)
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
