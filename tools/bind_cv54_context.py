"""Bind the reviewed cv54 cues into lithuanian-dialogue-context.js and the alt-text register (3.210).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    "cv54-broken-v1": "An arrow back in time, headphones with a broken line, and a no mark: they no longer work.",
    "cv54-receipt-refund-v1": "A yes mark, the receipt, and money coming back.",
    "cv54-money-back-v1": "Money coming back, the headphones, and an unhappy face: you did not like them."
}

BLOCK = """
/* (3.214) cv54: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The purchase is the scene’s. */
function refundApply(by){
 install(by?.cv54,'Your new headphones broke after a week. You return to the shop; Jurgita is at the counter.','cv54-broken-v1',[
  ['Explain the problem','cv54:1'],['Show the receipt','cv54:3'],['Choose a refund','cv54:5']
 ],{}, {}, {}, {});
 const c=by?.cv54;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv54:1':homeWeekendBeat('cv54-broken-v1','A week ago you bought these headphones · they do not work any more'),
   'cv54:3':homeWeekendBeat('cv54-receipt-refund-v1','Yes, here is the receipt · ask for a refund'),
   'cv54:5':homeWeekendBeat('cv54-money-back-v1','You would like your money back · you did not like these')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'refundApply' not in s, 'already bound'
anchor = " apologyApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n refundApply(by);", 1)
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
