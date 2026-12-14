"""Bind the reviewed cv43 cues into lithuanian-dialogue-context.js and the alt-text register (3.210).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    "cv43-colleague-v1": "Two people with a shared laptop on a desk: colleagues.",
    "cv43-friend-sister-v1": "A friend linked to a woman who is singing: the friend's sister.",
    "cv43-host-house-v1": "A man at a grill beside his house.",
    "cv43-sure-together-v1": "A yes mark and two people walking off together."
}

BLOCK = """
/* (3.210) cv43: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The guests are part of the scene. */
function partyApply(by){
 install(by?.cv43,'At a friend’s party, Andrius asks you who the other guests are.','cv43-colleague-v1',[
  ['Who is by the window','cv43:1'],['The singer','cv43:3'],['The host','cv43:5'],['Introduce Andrius','cv43:7']
 ],{}, {}, {}, {});
 const c=by?.cv43;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv43:1':homeWeekendBeat('cv43-colleague-v1','That is your colleague · the one you work with'),
   'cv43:3':homeWeekendBeat('cv43-friend-sister-v1','That is Rūta · your friend’s sister'),
   'cv43:5':homeWeekendBeat('cv43-host-house-v1','That is the host · it is his house'),
   'cv43:7':homeWeekendBeat('cv43-sure-together-v1','Of course · let’s go together')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'partyApply' not in s, 'already bound'
anchor = " messageApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n partyApply(by);", 1)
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
