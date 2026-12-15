"""Bind the reviewed cv15 cues into lithuanian-dialogue-context.js and the alt-text register (3.210).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    "cv15-disagree-vilnius-v1": "A no mark for disagreeing, and the old town marked Vilnius with a star.",
    "cv15-like-old-town-v1": "A heart above the old town: you like it.",
    "cv15-agree-v1": "Two people with a check mark between them: you agree with him.",
    "cv15-prefer-coffee-v1": "Coffee with a heart, more than tea.",
    "cv15-same-to-me-v1": "Coffee equals tea, and a person shrugging: either is fine.",
    "cv15-work-then-home-v1": "Tomorrow: the office first, then home in the evening.",
    "cv15-how-nice-v1": "A happy face, a heart and a dinner: how nice, thank you.",
    "cv15-me-too-bye-v1": "Two hearts for me too, and a person waving goodbye."
}

BLOCK = """
/* (3.219) cv15: picture-led replies and picture choices. Each caption names every part the reply needs; the English sentence
   stays behind help. */
function debateApply(by){
 install(by?.cv15,'Dinner with Rūta and Jonas again. This time they want your opinions. The opinions are a practice role.','cv15-disagree-vilnius-v1',[
  ['Give your opinion','cv15:2'],['Say what you prefer','cv15:4'],['Say you do not mind','cv15:6'],['Share your plan','cv15:8'],['Accept and leave','cv15:10']
 ],{}, {}, {}, {'cv15:2':{prompt:'Choose your side in the debate.',options:[
  homeWeekendChoice('cv15-disagree-vilnius-v1','No mark and Vilnius with a star','You disagree · Vilnius is very beautiful'),
  homeWeekendChoice('cv15-agree-v1','Two people and a check mark','You agree with him')
 ]}});
 const c=by?.cv15;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv15:2o0':homeWeekendBeat('cv15-disagree-vilnius-v1','You disagree · Vilnius is very beautiful'),
   'cv15:2o0-1':homeWeekendBeat('cv15-like-old-town-v1','Say why · because you like the old town'),
   'cv15:2o1':homeWeekendBeat('cv15-agree-v1','You agree with him'),
   'cv15:4':homeWeekendBeat('cv15-prefer-coffee-v1','Coffee or tea · you prefer coffee'),
   'cv15:6':homeWeekendBeat('cv15-same-to-me-v1','Either is fine · say you do not mind'),
   'cv15:8':homeWeekendBeat('cv15-work-then-home-v1','Tomorrow you will work · but in the evening you will be at home'),
   'cv15:10':homeWeekendBeat('cv15-how-nice-v1','How nice · thank her'),
   'cv15:12':homeWeekendBeat('cv15-me-too-bye-v1','You too · say see you')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'debateApply' not in s, 'already bound'
anchor = " friendsDinnerApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n debateApply(by);", 1)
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
print(json.dumps({'bound': names, 'replyBeats': 8}))
