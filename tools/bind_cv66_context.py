"""Bind the reviewed cv66 cues into lithuanian-dialogue-context.js and the alt-text register (3.210).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    "cv66-music-off-v1": "Midnight, an apology, and the music switched off.",
    "cv66-text-me-v1": "You understand his anger, and offer your number so he can text next time.",
    "cv66-ten-cake-v1": "Quiet after ten in the evening, and cake tomorrow to apologise."
}

BLOCK = """
/* (3.218) cv66: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The party is a practice scene. */
function midnightApply(by){
 install(by?.cv66,'It is midnight. Your angry neighbour knocks: your party is too loud. Calm things down.','cv66-music-off-v1',[
  ['Admit and act','cv66:1'],['Offer a way','cv66:3'],['Promise and invite','cv66:5']
 ],{}, {}, {}, {});
 const c=by?.cv66;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv66:1':homeWeekendBeat('cv66-music-off-v1','He is completely right · you are very sorry · you did not notice how the time went · you will switch the music off right away'),
   'cv66:3':homeWeekendBeat('cv66-text-me-v1','You understand his anger, it is inexcusable · could you give him your phone number · so next time he could just text you'),
   'cv66:5':homeWeekendBeat('cv66-ten-cake-v1','You promise quiet after ten in the evening from now on · tomorrow evening he should drop in · you would like to apologise properly, with a cake')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'midnightApply' not in s, 'already bound'
anchor = " contractorApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n midnightApply(by);", 1)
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
print(json.dumps({'bound': names, 'replyBeats': 3}))
