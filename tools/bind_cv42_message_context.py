"""Bind the reviewed cv42 passing-on-a-message cues into lithuanian-dialogue-context.js and the alt-text register (3.210).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    'cv42-said-tomorrow-v1': 'A yes mark, the boss saying that a meeting is on the next day.',
    'cv42-ten-office-v1': 'A clock at ten beside an office door with a name plate.',
    'cv42-asked-report-v1': 'The boss asking whether a report is ready.',
    'cv42-sure-tell-v1': 'A yes mark, a message passed on to the boss: it will be sent by evening.',
}

BLOCK = """
/* (3.210) cv42 passing on a message: picture-led replies. Each caption names every part the reply needs; the English
   sentence stays behind help. The meeting and the report are practice details. */
function messageApply(by){
 install(by?.cv42,'Your colleague Laura asks what your boss said while she was out.','cv42-said-tomorrow-v1',[
  ['What the boss said','cv42:1'],['When and where','cv42:3'],['Anything else?','cv42:5'],['Pass on her answer','cv42:7']
 ],{}, {}, {}, {});
 const c=by?.cv42;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv42:1':homeWeekendBeat('cv42-said-tomorrow-v1','Yes · he said the meeting will be tomorrow'),
   'cv42:3':homeWeekendBeat('cv42-ten-office-v1','At ten o’clock · in his office'),
   'cv42:5':homeWeekendBeat('cv42-asked-report-v1','He asked whether the report is ready yet'),
   'cv42:7':homeWeekendBeat('cv42-sure-tell-v1','Of course · you will tell him she will send it by this evening')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'messageApply' not in s, 'already bound'
anchor = " childhoodApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n messageApply(by);", 1)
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
