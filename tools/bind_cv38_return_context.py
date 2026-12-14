"""Bind the reviewed cv38 returning-a-jacket cues into lithuanian-dialogue-context.js and the alt-text register (3.208).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    'cv38-return-jacket-v1': 'A jacket with an arrow turning back to the shop counter.',
    'cv38-too-big-colour-v1': 'A jacket with arrows pointing outward for too big, and a crossed-out colour swatch.',
    'cv38-here-receipt-v1': 'A yes mark and a receipt being handed over.',
    'cv38-blue-smaller-v1': 'A red jacket, an arrow, a smaller blue jacket and a question mark.',
    'cv38-try-where-v1': 'A yes mark, a small heart for thanks, a fitting room with a curtain and a question mark.',
}

BLOCK = """
/* (3.208) cv38 returning a jacket: picture-led replies. Each caption names every part the reply needs; the English sentence
   stays behind help. The purchase is the scene's, not the learner's. */
function returnApply(by){
 install(by?.cv38,'You bought a jacket online, but it is wrong. You take it back to the shop; Jonas works there.','cv38-return-jacket-v1',[
  ['Say why you came','cv38:1'],['Say what is wrong','cv38:3'],['Show the receipt','cv38:5'],['Ask for another','cv38:7'],['Try it on','cv38:9']
 ],{}, {}, {}, {});
 const c=by?.cv38;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv38:1':homeWeekendBeat('cv38-return-jacket-v1','Greet him · you would like to return this jacket'),
   'cv38:3':homeWeekendBeat('cv38-too-big-colour-v1','It is too big · and the wrong colour'),
   'cv38:5':homeWeekendBeat('cv38-here-receipt-v1','Yes · here is the receipt'),
   'cv38:7':homeWeekendBeat('cv38-blue-smaller-v1','Ask for the same one · only blue · and smaller'),
   'cv38:9':homeWeekendBeat('cv38-try-where-v1','Yes, thanks · ask where you can try it on')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'returnApply' not in s, 'already bound'
anchor = " flatApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n returnApply(by);", 1)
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
