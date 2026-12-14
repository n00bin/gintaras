"""Bind the reviewed cv53 cues into lithuanian-dialogue-context.js and the alt-text register (3.210).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    "cv53-sorry-birthday-v1": "A person apologising beside a birthday cake crossed out: you missed the birthday.",
    "cv53-right-hospital-v1": "A yes mark, a phone you should have used, and a hospital.",
    "cv53-better-never-again-v1": "A smiling face for better now, and a no mark: it will not happen again.",
    "cv53-coffee-treat-v1": "A heart, a coffee cup and a calendar marked Saturday."
}

BLOCK = """
/* (3.214) cv53: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The reason is a practice story. */
function apologyApply(by){
 install(by?.cv53,'You missed your friend Rasa’s birthday party without telling her. You call to apologise. The reason is a practice story.','cv53-sorry-birthday-v1',[
  ['Apologise','cv53:1'],['Explain','cv53:3'],['Reassure','cv53:5'],['Make it up','cv53:7']
 ],{}, {}, {}, {});
 const c=by?.cv53;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv53:1':homeWeekendBeat('cv53-sorry-birthday-v1','Greet her · say sorry you did not come to her birthday'),
   'cv53:3':homeWeekendBeat('cv53-right-hospital-v1','She is right · you should have written · your mum fell ill · you were at the hospital all evening'),
   'cv53:5':homeWeekendBeat('cv53-better-never-again-v1','Better now, thanks · it will not happen again'),
   'cv53:7':homeWeekendBeat('cv53-coffee-treat-v1','Thank her · invite her for coffee on Saturday · your treat')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'apologyApply' not in s, 'already bound'
anchor = " helpApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n apologyApply(by);", 1)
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
