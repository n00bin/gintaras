"""Bind the reviewed cv70 cues into lithuanian-dialogue-context.js and the alt-text register (3.210).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    "cv70-both-dear-v1": "Two people balanced on the scales, both dear to you: you take no side.",
    "cv70-talk-open-v1": "You talk to her, but the two of them should talk openly themselves.",
    "cv70-neutral-cafe-v1": "The two meeting at a café, with your help organising it."
}

BLOCK = """
/* (3.218) cv70: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The family quarrel is a practice story. */
function neutralApply(by){
 install(by?.cv70,'Your partner’s mother wants you to take her side in a quarrel with her daughter, your partner. Stay kind but neutral.','cv70-both-dear-v1',[
  ['Stay neutral','cv70:1'],['Offer to listen','cv70:3'],['Suggest a place','cv70:5']
 ],{}, {}, {}, {});
 const c=by?.cv70;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv70:1':homeWeekendBeat('cv70-both-dear-v1','You can see she is very hurt, and that is understandable · but you would not want to take either side · both are very dear to you'),
   'cv70:3':homeWeekendBeat('cv70-talk-open-v1','You can talk to her and ask what stops her from coming · but the most important thing is that the two of them talk openly themselves'),
   'cv70:5':homeWeekendBeat('cv70-neutral-cafe-v1','What if they tried meeting somewhere neutral, say a café, where both would feel calmer · you could help organise it')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'neutralApply' not in s, 'already bound'
anchor = " bakerApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n neutralApply(by);", 1)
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
print(json.dumps({'bound': names, 'replyBeats': 3}))
