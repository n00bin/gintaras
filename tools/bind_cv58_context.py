"""Bind the reviewed cv58 cues into lithuanian-dialogue-context.js and the alt-text register (3.210).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    "cv58-sorry-check-v1": "A receptionist apologising and checking the booking on a computer.",
    "cv58-right-sea-v1": "A check mark, the booking and a sea-view window: the booking says sea view.",
    "cv58-suite-v1": "An arrow to a suite with a balcony, and no extra money.",
    "cv58-night-dinner-v1": "One night off the bill, and dinner.",
    "cv58-glad-v1": "A smile and the reception desk bell: ask any time."
}

BLOCK = """
/* (3.215) cv58: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. You play the receptionist. */
function hotelApply(by){
 install(by?.cv58,'You work at a hotel reception. Gražina, a guest, is furious about her room.','cv58-sorry-check-v1',[
  ['Apologise','cv58:1'],['Admit the mistake','cv58:3'],['Offer a solution','cv58:5'],['Add a gesture','cv58:7'],['Close the service','cv58:9']
 ],{}, {}, {}, {});
 const c=by?.cv58;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv58:1':homeWeekendBeat('cv58-sorry-check-v1','Apologise for the inconvenience · offer to check her booking'),
   'cv58:3':homeWeekendBeat('cv58-right-sea-v1','She is completely right · the booking clearly says sea view · it is your mistake'),
   'cv58:5':homeWeekendBeat('cv58-suite-v1','Offer to move her straight away to a suite with a balcony · at no extra charge'),
   'cv58:7':homeWeekendBeat('cv58-night-dinner-v1','Also · one night off the bill · and an invitation to dinner'),
   'cv58:9':homeWeekendBeat('cv58-glad-v1','You are glad you found a solution · she can ask any time')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'hotelApply' not in s, 'already bound'
anchor = " salaryApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n hotelApply(by);", 1)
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
print(json.dumps({'bound': names, 'replyBeats': 5}))
