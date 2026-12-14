"""Bind the reviewed cv46 cues into lithuanian-dialogue-context.js and the alt-text register (3.210).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    "cv46-too-much-agree-v1": "Rising coins crossed out, and two people meeting to agree.",
    "cv46-pay-on-time-v1": "A calendar and check for paying on time, a sparkling cared-for home, and a small rise with a question mark.",
    "cv46-two-years-v1": "A contract and a big 2 with a question mark.",
    "cv46-agreed-email-v1": "A yes mark, a contract and an arrow to an envelope."
}

BLOCK = """
/* (3.210) cv46: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The rent and the contract are practice details. */
function rentApply(by){
 install(by?.cv46,'Your landlord Antanas wants to raise the rent. You try to negotiate.','cv46-too-much-agree-v1',[
  ['Push back','cv46:1'],['Make an offer','cv46:3'],['Offer a longer contract','cv46:5'],['Agree','cv46:7']
 ],{}, {}, {}, {});
 const c=by?.cv46;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv46:1':homeWeekendBeat('cv46-too-much-agree-v1','You understand, but it is too much · ask if you could come to an agreement'),
   'cv46:3':homeWeekendBeat('cv46-pay-on-time-v1','You always pay on time · you look after the flat · offer fifty euros more'),
   'cv46:5':homeWeekendBeat('cv46-two-years-v1','Offer to sign the agreement for two years'),
   'cv46:7':homeWeekendBeat('cv46-agreed-email-v1','Agreed · ask him to email the agreement')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'rentApply' not in s, 'already bound'
anchor = " stationApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n rentApply(by);", 1)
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
