"""Bind the reviewed cv60 cues into lithuanian-dialogue-context.js and the alt-text register (3.210).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    "cv60-sympathy-v1": "A heart, a phone call and a candle: your deepest sympathy.",
    "cv60-warm-welcome-v1": "A home, a heart, and a remembered person with a star: he always welcomed you warmly.",
    "cv60-cry-ok-v1": "A tear, a heart, and a clock crossed out: cry as much as you need, no hurry.",
    "cv60-help-v1": "Flowers, or coming early to stay with her mum."
}

BLOCK = """
/* (3.216) cv60: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. Gentle cues only: no hospital or funeral images. */
function condolenceApply(by){
 install(by?.cv60,'Your friend Inga’s father has just died. You call her. The loss is a practice story.','cv60-sympathy-v1',[
  ['Offer sympathy','cv60:1'],['Remember him','cv60:3'],['Comfort her','cv60:5'],['Offer help','cv60:7']
 ],{}, {}, {}, {});
 const c=by?.cv60;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv60:1':homeWeekendBeat('cv60-sympathy-v1','Your deepest sympathy · you cannot even imagine how hard it is for her now'),
   'cv60:3':homeWeekendBeat('cv60-warm-welcome-v1','You remember how warmly he always welcomed you · he was an extraordinary person'),
   'cv60:5':homeWeekendBeat('cv60-cry-ok-v1','No need to apologise · she can cry as much as she needs · you are in no hurry'),
   'cv60:7':homeWeekendBeat('cv60-help-v1','Let me help · you can take care of the flowers · or come early and stay with her mum')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'condolenceApply' not in s, 'already bound'
anchor = " aiApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n condolenceApply(by);", 1)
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
