"""Bind the reviewed cv41 childhood cues into lithuanian-dialogue-context.js and the alt-text register (3.209).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    'cv41-summers-village-v1': 'An arrow back in time, the summer sun, and a grandmother at a country house.',
    'cv41-play-swim-v1': 'An arrow back in time, a child with a ball, and children swimming in a lake.',
    'cv41-granny-baked-v1': 'An arrow back in time, a yes mark, a grandmother and a cake.',
    'cv41-rarely-miss-v1': 'A calendar with just one day marked, and a person thinking of the country house.',
}

BLOCK = """
/* (3.209) cv41 childhood memories: picture-led replies. Each caption names every part the reply needs; the English sentence
   stays behind help. The childhood is a practice story, not the learner's own. */
function childhoodApply(by){
 install(by?.cv41,'Your neighbour Birutė, an older lady, asks about your childhood. The memories are a practice story.','cv41-summers-village-v1',[
  ['Summers as a child','cv41:1'],['What you did there','cv41:3'],['Grandma’s baking','cv41:5'],['And now?','cv41:7']
 ],{}, {}, {}, {});
 const c=by?.cv41;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv41:1':homeWeekendBeat('cv41-summers-village-v1','In summer · you used to go to Grandma’s · in the countryside'),
   'cv41:3':homeWeekendBeat('cv41-play-swim-v1','As a child · you used to play outside · and swim in the lake'),
   'cv41:5':homeWeekendBeat('cv41-granny-baked-v1','Yes · Grandma used to bake cakes'),
   'cv41:7':homeWeekendBeat('cv41-rarely-miss-v1','Unfortunately rarely · but you really miss it')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'childhoodApply' not in s, 'already bound'
anchor = " neighbourApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n childhoodApply(by);", 1)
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
