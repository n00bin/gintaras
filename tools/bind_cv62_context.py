"""Bind the reviewed cv62 cues into lithuanian-dialogue-context.js and the alt-text register (3.210).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    "cv62-no-funds-v1": "The council, money crossed out, the park tree, and three years.",
    "cv62-initiative-v1": "Blame crossed out, then hands joined for the park: nobody blames you, we must act ourselves.",
    "cv62-advise-v1": "Heavy lifting crossed out, an old photo of the park, and the neighbour giving advice.",
    "cv62-replant-v1": "A story book and two neighbours replanting a young tree together."
}

BLOCK = """
/* (3.216) cv62: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The park is a practice scene. */
function parkApply(by){
 install(by?.cv62,'You want your sceptical neighbour Kazimieras to help clean up the park by the river.','cv62-no-funds-v1',[
  ['Give the reason','cv62:1'],['Reassure him','cv62:3'],['Offer him a role','cv62:5'],['Build on his story','cv62:7']
 ],{}, {}, {}, {});
 const c=by?.cv62;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv62:1':homeWeekendBeat('cv62-no-funds-v1','You understand his view · but the council has given this park no money for three years'),
   'cv62:3':homeWeekendBeat('cv62-initiative-v1','Of course nobody blames him · if we do not take the initiative ourselves · nothing will change'),
   'cv62:5':homeWeekendBeat('cv62-advise-v1','He would not need to lift anything · he knows best how the park used to look · he could advise you'),
   'cv62:7':homeWeekendBeat('cv62-replant-v1','That is exactly the story you need · maybe replant those lindens together')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'parkApply' not in s, 'already bound'
anchor = " hardInterviewApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n parkApply(by);", 1)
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
