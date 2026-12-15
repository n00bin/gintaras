"""Bind the reviewed cv63 cues into lithuanian-dialogue-context.js and the alt-text register (3.210).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    "cv63-no-excuse-v1": "An apology, the birthday dinner crossed out, and an ashamed face.",
    "cv63-right-angry-v1": "You understand, she has a right to be angry, and you care about her.",
    "cv63-too-much-work-v1": "A tall pile of work, and a date forgotten: an explanation, not an excuse.",
    "cv63-saturday-dinner-v1": "A calendar marked Saturday, then dinner and a heart."
}

BLOCK = """
/* (3.218) cv63: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The quarrel is a practice story. */
function amendsApply(by){
 install(by?.cv63,'Your friend Simona is hurt that you forgot her birthday dinner. You make amends.','cv63-no-excuse-v1',[
  ['Admit it','cv63:1'],['Accept her anger','cv63:3'],['Explain','cv63:5'],['Make it up','cv63:7']
 ],{}, {}, {}, {});
 const c=by?.cv63;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv63:1':homeWeekendBeat('cv63-no-excuse-v1','You have no excuse · you completely forgot · you are very ashamed of it'),
   'cv63:3':homeWeekendBeat('cv63-right-angry-v1','You understand why she felt that way · she has every right to be angry · but you care about her a lot'),
   'cv63:5':homeWeekendBeat('cv63-too-much-work-v1','Lately so much work that you forgot even the most important things · not an excuse, just an explanation'),
   'cv63:7':homeWeekendBeat('cv63-saturday-dinner-v1','Let you make it up to her · on Saturday you invite her to dinner · at the restaurant she has long wanted to try')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'amendsApply' not in s, 'already bound'
anchor = " parkApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n amendsApply(by);", 1)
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
