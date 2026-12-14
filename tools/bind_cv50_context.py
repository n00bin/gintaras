"""Bind the reviewed cv50 cues into lithuanian-dialogue-context.js and the alt-text register (3.210).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    "cv50-back-week-v1": "A sore back, a calendar marked 7, and a morning sun.",
    "cv50-furniture-v1": "An arrow back in time and a person carrying a sofa.",
    "cv50-lower-here-v1": "A no mark and a person with a pain mark low on the back.",
    "cv50-work-computer-v1": "A laptop with a question mark."
}

BLOCK = """
/* (3.213) cv50: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The pain belongs to the scene, not the learner. */
function backApply(by){
 install(by?.cv50,'Your back has hurt for a week. Dr Mindaugas asks for details.','cv50-back-week-v1',[
  ['Describe the pain','cv50:1'],['What happened','cv50:3'],['Where it hurts','cv50:5'],['Ask about work','cv50:7']
 ],{}, {}, {}, {});
 const c=by?.cv50;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv50:1':homeWeekendBeat('cv50-back-week-v1','Your back has hurt for a week · especially in the morning when you get up'),
   'cv50:3':homeWeekendBeat('cv50-furniture-v1','Last week you carried furniture · when you were moving'),
   'cv50:5':homeWeekendBeat('cv50-lower-here-v1','No · it only hurts lower down, here'),
   'cv50:7':homeWeekendBeat('cv50-work-computer-v1','Ask if you can work · you work at a computer')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'backApply' not in s, 'already bound'
anchor = " leaderApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n backApply(by);", 1)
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
