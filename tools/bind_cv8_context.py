"""Bind the reviewed cv8 cues into lithuanian-dialogue-context.js and the alt-text register (3.210).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    "cv8-reservation-v1": "A hotel bed and a calendar with a check mark: a booking.",
    "cv8-two-nights-v1": "A yes mark and two moons: two nights.",
    "cv8-one-night-v1": "A no mark and one moon: one night.",
    "cv8-passport-v1": "A passport being handed over.",
    "cv8-breakfast-v1": "Bread and coffee with a question mark: breakfast?",
    "cv8-wifi-v1": "A Wi-Fi sign, a key and a question mark: the password?",
    "cv8-shower-broken-v1": "A shower crossed out: it does not work.",
    "cv8-noisy-v1": "Night, a hotel bed and a loud sound: it is noisy."
}

BLOCK = """
/* (3.219) cv8: picture-led replies and picture choices. Each caption names every part the reply needs; the English sentence
   stays behind help. */
function checkinApply(by){
 install(by?.cv8,'You arrive at your hotel in Klaipėda. Darius is at reception. The booking is a practice detail.','cv8-reservation-v1',[
  ['Check in','cv8:1'],['Say how long','cv8:5'],['Ask about breakfast','cv8:9'],['Ask for the Wi-Fi','cv8:11'],['Report a problem','cv8:16']
 ],{}, {}, {}, {'cv8:5':{prompt:'Choose how many nights.',options:[
  homeWeekendChoice('cv8-two-nights-v1','Yes mark and two moons','Yes · for two nights'),
  homeWeekendChoice('cv8-one-night-v1','No mark and one moon','No · for one night')
 ]},
 'cv8:16':{prompt:'Choose the problem in your room.',options:[
  homeWeekendChoice('cv8-shower-broken-v1','A crossed-out shower','The shower · it does not work'),
  homeWeekendChoice('cv8-noisy-v1','Night, a bed and loud sound','The room · it is noisy')
 ]}});
 const c=by?.cv8;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv8:1':homeWeekendBeat('cv8-reservation-v1','Greet him · say you have a reservation'),
   'cv8:3':homeWeekendBeat('personal-name','Tell him your name'),
   'cv8:5o0':homeWeekendBeat('cv8-two-nights-v1','Yes · for two nights'),
   'cv8:5o1':homeWeekendBeat('cv8-one-night-v1','No · for one night'),
   'cv8:7':homeWeekendBeat('cv8-passport-v1','Hand over your passport · say here you go'),
   'cv8:9':homeWeekendBeat('cv8-breakfast-v1','Breakfast · ask if it is included'),
   'cv8:11':homeWeekendBeat('cv8-wifi-v1','Wi-Fi · ask what the password is'),
   'cv8:13':homeWeekendBeat('cv33-thanks-much-v1','Great · thank him very much'),
   'cv8:16o0':homeWeekendBeat('cv8-shower-broken-v1','The shower · it does not work'),
   'cv8:16o1':homeWeekendBeat('cv8-noisy-v1','The room · it is noisy'),
   'cv8:17':homeWeekendBeat('cv33-thanks-much-v1','Thank him')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'checkinApply' not in s, 'already bound'
anchor = " neutralApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n checkinApply(by);", 1)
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
print(json.dumps({'bound': names, 'replyBeats': 11}))
