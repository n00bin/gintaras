"""Bind the reviewed cv51 cues into lithuanian-dialogue-context.js and the alt-text register (3.210).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    "cv51-beach-mountains-v1": "The Greek flag and a beach with a bored face, and mountains with a check: you prefer the mountains.",
    "cv51-both-v1": "Sea and mountains together with a question mark.",
    "cv51-croatia-day-v1": "Mountains with the morning sun, then the sea with the afternoon sun.",
    "cv51-deal-hotel-v1": "A check mark, the evening moon, a phone and a hotel: you will look for a hotel tonight."
}

BLOCK = """
/* (3.214) cv51: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The preferences are a practice role. */
function holidayApply(by){
 install(by?.cv51,'Your partner Agnė wants a beach holiday; you prefer the mountains. The preferences are a practice role.','cv51-beach-mountains-v1',[
  ['Say what you prefer','cv51:1'],['Suggest both','cv51:3'],['Give an example','cv51:5'],['Agree and plan','cv51:7']
 ],{}, {}, {}, {});
 const c=by?.cv51;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv51:1':homeWeekendBeat('cv51-beach-mountains-v1','Greece is beautiful · but beaches bore you · you would like the mountains'),
   'cv51:3':homeWeekendBeat('cv51-both-v1','Suggest finding a place with both the sea and the mountains'),
   'cv51:5':homeWeekendBeat('cv51-croatia-day-v1','For example, Croatia · mountains in the morning · the sea after lunch'),
   'cv51:7':homeWeekendBeat('cv51-deal-hotel-v1','Deal · you will look for a hotel this evening')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'holidayApply' not in s, 'already bound'
anchor = " backApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n holidayApply(by);", 1)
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
