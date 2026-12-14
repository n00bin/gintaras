"""Bind the reviewed cv39 holiday-dreams cues into lithuanian-dialogue-context.js and the alt-text register (3.209).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    'cv39-great-norway-v1': 'A star, a dream bubble with the Norwegian flag, and an arrow to Norway.',
    'cv39-mountains-sea-v1': 'Mountains and sea waves with a thumbs-up and sparkles.',
    'cv39-tent-cheaper-v1': 'A tent beside coins with a downward arrow: cheaper.',
    'cv39-gladly-save-v1': 'A yes mark and a travel suitcase, plus a savings jar with a coin going in.',
}

BLOCK = """
/* (3.209) cv39 holiday dreams: picture-led replies. Each caption names every part the reply needs; the English sentence
   stays behind help. Norway is the practice dream trip, not the learner's own plan. */
function dreamsApply(by){
 install(by?.cv39,'Over coffee, your friend Eglė starts dreaming about holidays. In this practice your dream trip is to Norway.','cv39-great-norway-v1',[
  ['Your dream trip','cv39:1'],['Why there','cv39:3'],['Where you would stay','cv39:5'],['Plan together','cv39:7']
 ],{}, {}, {}, {});
 const c=by?.cv39;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv39:1':homeWeekendBeat('cv39-great-norway-v1','That would be great · if you could, you would travel to Norway'),
   'cv39:3':homeWeekendBeat('cv39-mountains-sea-v1','You like mountains · and the sea · and it is very beautiful there'),
   'cv39:5':homeWeekendBeat('cv39-tent-cheaper-v1','You would live in a tent · it would be cheaper'),
   'cv39:7':homeWeekendBeat('cv39-gladly-save-v1','You would gladly go · but you need to start saving')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'dreamsApply' not in s, 'already bound'
anchor = " returnApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n dreamsApply(by);", 1)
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
