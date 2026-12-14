"""Bind the reviewed cv57 cues into lithuanian-dialogue-context.js and the alt-text register (3.210).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    "cv57-discuss-pay-v1": "A check mark, a chart of the year’s results and money: discuss your salary.",
    "cv57-grown-v1": "A person with a growing pile of responsibilities and an upward arrow.",
    "cv57-market-v1": "A market chart and fifteen per cent.",
    "cv57-compromise-v1": "A handshake and a written agreement.",
    "cv57-appreciate-v1": "A heart, an ear for listening, and the manager."
}

BLOCK = """
/* (3.215) cv57: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The salary is a practice role. */
function salaryApply(by){
 install(by?.cv57,'You ask your manager Vytautas for a pay rise after a successful year. The figures are a practice role.','cv57-discuss-pay-v1',[
  ['Open the topic','cv57:1'],['Answer the objection','cv57:3'],['Give evidence','cv57:5'],['Accept on terms','cv57:7'],['Close politely','cv57:9']
 ],{}, {}, {}, {});
 const c=by?.cv57;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv57:1':homeWeekendBeat('cv57-discuss-pay-v1','Yes · you would like to discuss your salary · taking this year’s results into account'),
   'cv57:3':homeWeekendBeat('cv57-grown-v1','You understand the constraints · but your responsibilities have grown a lot'),
   'cv57:5':homeWeekendBeat('cv57-market-v1','Based on market data · similar positions are valued about fifteen per cent more'),
   'cv57:7':homeWeekendBeat('cv57-compromise-v1','An acceptable compromise · if the agreement is put in writing'),
   'cv57:9':homeWeekendBeat('cv57-appreciate-v1','Thank him for hearing you out · you appreciate his openness')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'salaryApply' not in s, 'already bound'
anchor = " adviceApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n salaryApply(by);", 1)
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
