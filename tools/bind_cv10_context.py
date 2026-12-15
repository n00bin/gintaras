"""Bind the reviewed cv10 cues into lithuanian-dialogue-context.js and the alt-text register (3.210).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    "cv10-gift-v1": "An evening visit and a gift being given.",
    "cv10-great-ask-back-v1": "A big smile with a star, then a question back to the other person.",
    "cv10-me-too-v1": "Two tired faces, the same: me too.",
    "cv10-hungry-v1": "A yes mark, a face, and a fork and knife: hungry.",
    "cv10-no-meat-v1": "An apology, and meat crossed out.",
    "cv10-tasty-v1": "A heart, a plate of food and a happy face: thanks, it is tasty.",
    "cv10-vilnius-beautiful-v1": "A yes mark, the old town marked Vilnius, and a star: beautiful.",
    "cv10-kaunas-tomorrow-v1": "A calendar pointing to tomorrow and an arrow to a town marked Kaunas.",
    "cv10-cheers-v1": "Two glasses clinking: cheers."
}

BLOCK = """
/* (3.219) cv10: picture-led replies and picture choices. Each caption names every part the reply needs; the English sentence
   stays behind help. */
function friendsDinnerApply(by){
 install(by?.cv10,'Rūta invites you to dinner at her flat. Jonas is there too. Use everything you know.','cv10-gift-v1',[
  ['Arrive with a gift','cv10:1'],['Chat with Jonas','cv10:4'],['Answer about food','cv10:8'],['Talk about the city','cv10:11'],['Share your plan','cv10:13'],['Say goodbye','cv10:18']
 ],{}, {}, {}, {'cv10:8':{prompt:'Choose what to tell Rūta.',options:[
  homeWeekendChoice('cv10-hungry-v1','Yes mark, a face and cutlery','Hungry? · yes, you are'),
  homeWeekendChoice('cv10-no-meat-v1','An apology and crossed-out meat','Say sorry · you do not eat meat')
 ]}});
 const c=by?.cv10;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv10:1':homeWeekendBeat('cv10-gift-v1','Good evening · here is a gift for her'),
   'cv10:4':homeWeekendBeat('cv10-great-ask-back-v1','You are great, thanks · ask him back'),
   'cv10:6':homeWeekendBeat('cv10-me-too-v1','Tired · you are too'),
   'cv10:8o0':homeWeekendBeat('cv10-hungry-v1','Hungry? · yes, you are'),
   'cv10:8o1':homeWeekendBeat('cv10-no-meat-v1','Say sorry · you do not eat meat'),
   'cv10:9':homeWeekendBeat('cv10-tasty-v1','Thank her · it is very tasty'),
   'cv10:11':homeWeekendBeat('cv10-vilnius-beautiful-v1','Yes, a lot · Vilnius is very beautiful'),
   'cv10:13':homeWeekendBeat('cv10-kaunas-tomorrow-v1','Tomorrow · you are going to Kaunas'),
   'cv10:16':homeWeekendBeat('cv10-cheers-v1','Raise your glass · say cheers'),
   'cv10:18':homeWeekendBeat('cv31-thanks-bye-v1','Thank them very much · say see you later')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'friendsDinnerApply' not in s, 'already bound'
anchor = " pharmacyApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n friendsDinnerApply(by);", 1)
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
print(json.dumps({'bound': names, 'replyBeats': 10}))
