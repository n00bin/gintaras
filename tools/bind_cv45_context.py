"""Bind the reviewed cv45 cues into lithuanian-dialogue-context.js and the alt-text register (3.210).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    "cv45-ticket-kaunas-v1": "One ticket and an arrow to a town: one ticket to a city.",
    "cv45-today-return-v1": "A calendar for today, a there-and-back arrow and a ticket.",
    "cv45-when-train-v1": "A train on rails beside a clock and a question mark.",
    "cv45-ok-card-v1": "A yes mark and a bank card with a question mark."
}

BLOCK = """
/* (3.210) cv45: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The trip belongs to the scene. */
function stationApply(by){
 install(by?.cv45,'At the station ticket office. Irena works at the window.','cv45-ticket-kaunas-v1',[
  ['Buy a ticket','cv45:1'],['When and what kind','cv45:3'],['Ask the time','cv45:5'],['Pay','cv45:7']
 ],{}, {}, {}, {});
 const c=by?.cv45;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv45:1':homeWeekendBeat('cv45-ticket-kaunas-v1','Ask for one ticket to Kaunas'),
   'cv45:3':homeWeekendBeat('cv45-today-return-v1','Today · return'),
   'cv45:5':homeWeekendBeat('cv45-when-train-v1','Ask when the train leaves'),
   'cv45:7':homeWeekendBeat('cv45-ok-card-v1','OK · ask if you can pay by card')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'stationApply' not in s, 'already bound'
anchor = " soupApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n stationApply(by);", 1)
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
