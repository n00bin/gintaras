"""Bind the reviewed cv56 cues into lithuanian-dialogue-context.js and the alt-text register (3.210).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    "cv56-other-job-v1": "A heart for understanding, your friend, an office, and a question mark: another job already?",
    "cv56-first-search-v1": "Step 1 look for a new job, step 2 leave.",
    "cv56-talk-boss-v1": "Your friend telling the boss what he does not like.",
    "cv56-any-time-v1": "A heart, a phone and a question: let me know how it went."
}

BLOCK = """
/* (3.215) cv56: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The job is your friend’s story. */
function adviceApply(by){
 install(by?.cv56,'Your friend Paulius is thinking of quitting his job. He asks your advice.','cv56-other-job-v1',[
  ['Ask first','cv56:1'],['Give advice','cv56:3'],['Suggest a talk','cv56:5'],['Stay in touch','cv56:7']
 ],{}, {}, {}, {});
 const c=by?.cv56;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv56:1':homeWeekendBeat('cv56-other-job-v1','You understand him · ask if he already has another job'),
   'cv56:3':homeWeekendBeat('cv56-first-search-v1','If you were him · you would look for a new job first · and only then leave'),
   'cv56:5':homeWeekendBeat('cv56-talk-boss-v1','Suggest he talks to his boss once more · and says what he does not like'),
   'cv56:7':homeWeekendBeat('cv56-any-time-v1','Any time · ask him to let you know how it went')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'adviceApply' not in s, 'already bound'
anchor = " treeApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n adviceApply(by);", 1)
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
