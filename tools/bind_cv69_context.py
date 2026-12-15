"""Bind the reviewed cv69 cues into lithuanian-dialogue-context.js and the alt-text register (3.210).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    "cv69-clients-v1": "Not court: happy bakery customers who ask for more.",
    "cv69-four-am-v1": "More money before; now four in the morning, but you know why you get up.",
    "cv69-bees-v1": "Grandad’s bees became honey that is still in Uncle’s cupboard."
}

BLOCK = """
/* (3.218) cv69: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The family story is a practice role. */
function bakerApply(by){
 install(by?.cv69,'At a family dinner your uncle mocks your decision to leave law and become a baker. Answer with wit, not anger.','cv69-clients-v1',[
  ['Joke back','cv69:1'],['Turn it round','cv69:3'],['Remember Grandad','cv69:5']
 ],{}, {}, {}, {});
 const c=by?.cv69;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv69:1':homeWeekendBeat('cv69-clients-v1','Not yet, Uncle · unlike in court, your clients always leave satisfied · and even ask for an extra helping'),
   'cv69:3':homeWeekendBeat('cv69-four-am-v1','You used to earn more, but sleep less · now you get up at four in the morning · but at least you know why you get up'),
   'cv69:5':homeWeekendBeat('cv69-bees-v1','People asked the same about Grandad when he left the factory and started keeping bees · his honey, as Uncle will remember, still stands in his cupboard')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'bakerApply' not in s, 'already bound'
anchor = " ethicsApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n bakerApply(by);", 1)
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
