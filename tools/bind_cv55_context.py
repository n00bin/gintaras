"""Bind the reviewed cv55 cues into lithuanian-dialogue-context.js and the alt-text register (3.210).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    "cv55-talk-tree-v1": "A person speaking beside the neighbour’s apple tree in the evening.",
    "cv55-branches-light-v1": "The apple tree over the fence blocking the sun, and small plants that do not grow.",
    "cv55-cut-few-v1": "A check mark, the apple tree and garden shears: cut just a few branches.",
    "cv55-thanks-cake-v1": "A heart, a cake, and the neighbour: you will bake a cake and share it."
}

BLOCK = """
/* (3.215) cv55: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The garden is a practice detail. */
function treeApply(by){
 install(by?.cv55,'Your neighbour Antanas’s apple tree hangs over your fence and blocks the light.','cv55-talk-tree-v1',[
  ['Raise the topic','cv55:1'],['Explain the problem','cv55:3'],['Offer a compromise','cv55:5'],['Thank him','cv55:7']
 ],{}, {}, {}, {});
 const c=by?.cv55;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv55:1':homeWeekendBeat('cv55-talk-tree-v1','Good evening · you wanted to talk about his apple tree'),
   'cv55:3':homeWeekendBeat('cv55-branches-light-v1','The branches grow into your yard · block the light · your vegetables do not grow'),
   'cv55:5':homeWeekendBeat('cv55-cut-few-v1','You understand · no need to cut it down · maybe just cut off a few branches'),
   'cv55:7':homeWeekendBeat('cv55-thanks-cake-v1','Thank him · you will bake a cake and share it')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'treeApply' not in s, 'already bound'
anchor = " refundApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n treeApply(by);", 1)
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
