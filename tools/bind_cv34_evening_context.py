"""Bind the reviewed cv34 language-evening cues into lithuanian-dialogue-context.js and the alt-text register (3.206).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    'cv34-learning-lt-v1': 'A yes mark beside an open book with the Lithuanian flag colours.',
    'cv34-seriously-thanks-v1': 'A surprised face, a question-and-exclamation mark and a heart.',
    'cv34-from-ask-back-v1': 'A globe with a pin, an arrow to the other person and a question mark.',
    'cv34-how-long-here-v1': 'Stacked calendars beside a pin flag and a question mark.',
    'cv34-like-here-v1': 'Town buildings with a thumbs-up and a question mark.',
    'cv34-tell-more-v1': 'A surprised face with an exclamation mark and a speech bubble with dots.',
    'cv34-idea-come-v1': 'A light bulb, a check mark and a person walking toward an arrow.',
    'cv34-ask-number-v1': 'A phone keypad with a question mark.',
    'cv34-talk-tomorrow-v1': 'Two speech bubbles with a heart, a waving hand and a calendar pointing to the next day.',
}

BLOCK = """
/* (3.206) cv34 back at the language evening: picture-led replies. Each caption names every part the reply needs; the
   English sentence stays behind help. The home country in cv34:5 comes from the profile and is never pictured. */
function eveningApply(by){
 install(by?.cv34,'Months later, you go back to the language evening and speak only Lithuanian. Paulius sits down next to you.','cv34-learning-lt-v1',[
  ['Say you are learning','cv34:1'],['React to the compliment','cv34:3'],['Where you are from','cv34:5'],['How long here','cv34:7'],['Does he like it?','cv34:9'],['React and ask more','cv34:11'],['Accept the invitation','cv34:13'],['Ask for his number','cv34:14'],['Say goodbye','cv34:16']
 ],{}, {}, {}, {});
 const c=by?.cv34;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv34:1':homeWeekendBeat('cv34-learning-lt-v1','Yes · you are learning Lithuanian'),
   'cv34:3':homeWeekendBeat('cv34-seriously-thanks-v1','React: seriously? · thank him'),
   'cv34:5':homeWeekendBeat('cv34-from-ask-back-v1','Say where you are from · ask him back'),
   'cv34:7':homeWeekendBeat('cv34-how-long-here-v1','Ask how long he has been here'),
   'cv34:9':homeWeekendBeat('cv34-like-here-v1','Ask if he likes it here'),
   'cv34:11':homeWeekendBeat('cv34-tell-more-v1','React with surprise · ask him to tell you more'),
   'cv34:13':homeWeekendBeat('cv34-idea-come-v1','Will you come? · yes, you will come'),
   'cv34:14':homeWeekendBeat('cv34-ask-number-v1','Ask for his number'),
   'cv34:16':homeWeekendBeat('cv34-talk-tomorrow-v1','Nice to talk · see you tomorrow')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'eveningApply' not in s, 'already bound'
anchor = " policeApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n eveningApply(by);", 1)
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
print(json.dumps({'bound': names, 'replyBeats': 9}))
