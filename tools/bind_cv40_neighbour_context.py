"""Bind the reviewed cv40 noisy-neighbour cues into lithuanian-dialogue-context.js and the alt-text register (3.209).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    'cv40-late-loud-v1': 'A person apologising, a clock at eleven, and a loudspeaker playing loudly.',
    'cv40-birthday-early-v1': 'A birthday cake, then an early alarm clock and an office building.',
    'cv40-thanks-quiet-ten-v1': 'A heart, a clock at ten, a crossed-out loudspeaker and a weekday calendar.',
    'cv40-love-come-night-v1': 'A yes mark, a cake and a moon for good night.',
}

BLOCK = """
/* (3.209) cv40 the noisy neighbour: picture-led replies. Each caption names every part the reply needs; the English sentence
   stays behind help. The early start and the agreement are practice details. */
function neighbourApply(by){
 install(by?.cv40,'It is eleven at night. Loud music is coming from the flat above. You knock on Darius’s door.','cv40-late-loud-v1',[
  ['Explain the problem','cv40:1'],['Birthday, but…','cv40:3'],['Agree on quiet hours','cv40:5'],['Accept the invitation','cv40:7']
 ],{}, {}, {}, {});
 const c=by?.cv40;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv40:1':homeWeekendBeat('cv40-late-loud-v1','Greet him · apologise · it is late · and the music is very loud'),
   'cv40:3':homeWeekendBeat('cv40-birthday-early-v1','Happy birthday · but you get up early for work tomorrow'),
   'cv40:5':homeWeekendBeat('cv40-thanks-quiet-ten-v1','Thank him · suggest quiet from ten on working days'),
   'cv40:7':homeWeekendBeat('cv40-love-come-night-v1','You would love to come · good night')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'neighbourApply' not in s, 'already bound'
anchor = " dreamsApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n neighbourApply(by);", 1)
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
