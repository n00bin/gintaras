"""Bind the reviewed cv47 cues into lithuanian-dialogue-context.js and the alt-text register (3.210).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    "cv47-bill-error-v1": "A bill with a red warning mark: there is a mistake.",
    "cv47-not-abroad-v1": "A phone, a globe for calls abroad, a bill, and a no mark.",
    "cv47-keep-refund-v1": "A person who keeps the phone with them, and money coming back.",
    "cv47-thanks-email-v1": "A heart and an email envelope with a check mark."
}

BLOCK = """
/* (3.213) cv47: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The bill is a practice detail. */
function billApply(by){
 install(by?.cv47,'Your phone bill is far too high. You call customer service; Laura answers.','cv47-bill-error-v1',[
  ['Explain the problem','cv47:1'],['The wrong charge','cv47:3'],['Ask for a refund','cv47:5'],['Ask for confirmation','cv47:7']
 ],{}, {}, {}, {});
 const c=by?.cv47;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv47:1':homeWeekendBeat('cv47-bill-error-v1','Greet her · you got a bill · and there is a mistake in it'),
   'cv47:3':homeWeekendBeat('cv47-not-abroad-v1','You were charged for calls abroad · but you did not call abroad'),
   'cv47:5':homeWeekendBeat('cv47-keep-refund-v1','No, you always keep the phone with you · ask for a refund'),
   'cv47:7':homeWeekendBeat('cv47-thanks-email-v1','Thank her · ask for an email confirmation')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'billApply' not in s, 'already bound'
anchor = " rentApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n billApply(by);", 1)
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
