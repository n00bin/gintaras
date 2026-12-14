"""Bind the reviewed cv37 flat-rental cues into lithuanian-dialogue-context.js and the alt-text register (3.208).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    'cv37-calling-flat-free-v1': 'A phone, a block of flats with a key, and a question mark.',
    'cv37-rent-price-v1': 'A block of flats, a banknote, a calendar month and a question mark.',
    'cv37-dog-allowed-v1': 'A dog beside a block of flats with a question mark.',
    'cv37-come-tomorrow-v1': 'A yes mark, a calendar pointing to the next day, an evening sun, an office with an arrow to the flats, and a question mark.',
    'cv37-great-see-tomorrow-v1': 'A thumbs-up, a calendar pointing to the next day and a waving hand.',
}

BLOCK = """
/* (3.208) cv37 renting a flat: picture-led replies. Each caption names every part the reply needs; the English sentence
   stays behind help. The dog and the visit are practice details, not the learner's own. */
function flatApply(by){
 install(by?.cv37,'You phone Aldona about a flat to rent. The dog and the visit time are practice details.','cv37-calling-flat-free-v1',[
  ['Say why you are calling','cv37:1'],['Ask the rent','cv37:3'],['Ask about a dog','cv37:5'],['Arrange a visit','cv37:7'],['Say goodbye','cv37:9']
 ],{}, {}, {}, {});
 const c=by?.cv37;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv37:1':homeWeekendBeat('cv37-calling-flat-free-v1','Greet her · you are calling about the flat · ask if it is still free'),
   'cv37:3':homeWeekendBeat('cv37-rent-price-v1','Ask how much the rent is'),
   'cv37:5':homeWeekendBeat('cv37-dog-allowed-v1','Ask if you can live there with a dog'),
   'cv37:7':homeWeekendBeat('cv37-come-tomorrow-v1','Yes · ask if you can come tomorrow after work'),
   'cv37:9':homeWeekendBeat('cv37-great-see-tomorrow-v1','Great · see you tomorrow')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'flatApply' not in s, 'already bound'
anchor = " interviewApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n flatApply(by);", 1)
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
