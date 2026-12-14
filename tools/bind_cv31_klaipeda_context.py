"""Bind the reviewed cv31 Klaipėda cues into lithuanian-dialogue-context.js and the alt-text register (3.204).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    'cv31-ask-sea-v1': 'A person raises a hand; a question bubble shows sea waves.',
    'cv31-how-long-v1': 'A bus beside a clock with a question mark.',
    'cv31-thanks-bus-station-v1': 'A heart beside a bus-stop sign with a question mark.',
    'cv31-yes-from-v1': 'A green check beside a globe with a location pin.',
    'cv31-not-yet-sea-v1': 'Sea waves, a crossed-out eye, a no mark and an hourglass.',
    'cv31-like-forest-sea-v1': 'Trees and sea waves under a heart.',
    'cv31-suitcase-light-v1': 'A no mark beside a suitcase and a feather.',
    'cv31-suitcase-heavy-v1': 'A yes mark beside a suitcase under a heavy kg weight, with downward arrows.',
    'cv31-thanks-bye-v1': 'A person waves goodbye beside a heart.',
}

BLOCK = """
/* (3.204) cv31 Klaipėda: picture-led replies. Each caption names every part the reply needs; the English sentence stays
   behind help. The home country in cv31:6 comes from the learner's profile and is never pictured. */
function klaipedaApply(by){
 install(by?.cv31,'You arrive by train in Klaipėda and want to see the sea. Danutė is at the station.','cv31-ask-sea-v1',[
  ['Ask for the sea','cv31:0'],['Ask how long','cv31:2'],['Find the bus station','cv31:4'],['Say where you are from','cv31:6'],['Seen the sea?','cv31:8'],['Forest and sea','cv31:10'],['Your suitcase','cv31:12'],['Close politely','cv31:13']
 ],{}, {}, {}, {'cv31:12':{prompt:'Choose how to answer Danutė.',options:[
  homeWeekendChoice('cv31-suitcase-light-v1','No mark, suitcase and feather','Taxi? · no, this suitcase is light'),
  homeWeekendChoice('cv31-suitcase-heavy-v1','Yes mark, suitcase and heavy weight','Taxi? · yes, this suitcase is heavy')
 ]}});
 const c=by?.cv31;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv31:0':homeWeekendBeat('cv31-ask-sea-v1','Get her attention · ask where the sea is'),
   'cv31:2':homeWeekendBeat('cv31-how-long-v1','Bus ride · ask how long'),
   'cv31:4':homeWeekendBeat('cv31-thanks-bus-station-v1','Thank her · ask where the bus station is'),
   'cv31:6':homeWeekendBeat('cv31-yes-from-v1','Yes · say where you are from'),
   'cv31:8':homeWeekendBeat('cv31-not-yet-sea-v1','Seen the sea? · no, not yet'),
   'cv31:10':homeWeekendBeat('cv31-like-forest-sea-v1','Forest and sea · say you like both'),
   'cv31:12o0':homeWeekendBeat('cv31-suitcase-light-v1','Taxi? · no, this suitcase is light'),
   'cv31:12o1':homeWeekendBeat('cv31-suitcase-heavy-v1','Taxi? · yes, this suitcase is heavy'),
   'cv31:13':homeWeekendBeat('cv31-thanks-bye-v1','Thank her very much · say goodbye')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'klaipedaApply' not in s, 'already bound'
anchor = " lakeLateApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n klaipedaApply(by);", 1)
names = list(ALTS)
reg = "diagramNames.push('cv7-no-plans-ask-back-v1','cv7-positive-music-listening-v1');"
assert s.count(reg) == 1
s = s.replace(reg, reg + "\ndiagramNames.push(" + ','.join(repr(n) for n in names) + ");\nObject.assign(descriptions," + json.dumps(ALTS, ensure_ascii=False) + ");", 1)
end = "/* Image-first conversation cues for the Lithuanian lake and late-arrival scenes. */"
assert s.count(end) == 1
s = s.replace(end, BLOCK.strip('\n') + "\n\n" + end, 1)
CTX.write_text(s, encoding='utf-8', newline='')
alts = json.loads(ALT.read_text(encoding='utf-8'))
alts.update(ALTS)
ALT.write_text(json.dumps(alts, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'bound': names, 'replyBeats': 9}))
