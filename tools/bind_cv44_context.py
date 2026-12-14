"""Bind the reviewed cv44 cues into lithuanian-dialogue-context.js and the alt-text register (3.210).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    "cv44-soup-cold-v1": "A person raising a hand beside a bowl of soup and a snowflake: the soup is cold.",
    "cv44-thanks-no-cream-v1": "A heart, a bowl of soup and a crossed-out pot of sour cream.",
    "cv44-water-lemon-v1": "A glass of water with a lemon slice and a question mark.",
    "cv44-very-kind-v1": "A smiling face and a heart."
}

BLOCK = """
/* (3.210) cv44: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The meal belongs to the scene. */
function soupApply(by){
 install(by?.cv44,'In a restaurant your soup arrives cold. You call the waiter, Petras.','cv44-soup-cold-v1',[
  ['Complain politely','cv44:1'],['Thank and ask','cv44:3'],['Order something else','cv44:5'],['Thank him','cv44:7']
 ],{}, {}, {}, {});
 const c=by?.cv44;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv44:1':homeWeekendBeat('cv44-soup-cold-v1','Excuse me · but the soup is cold'),
   'cv44:3':homeWeekendBeat('cv44-thanks-no-cream-v1','Thank him · ask for it without sour cream'),
   'cv44:5':homeWeekendBeat('cv44-water-lemon-v1','Ask for a glass of water with lemon'),
   'cv44:7':homeWeekendBeat('cv44-very-kind-v1','That is very kind · thank him')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'soupApply' not in s, 'already bound'
anchor = " partyApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n soupApply(by);", 1)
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
