"""Bind the reviewed cv65 cues into lithuanian-dialogue-context.js and the alt-text register (3.210).
Captions name every part each reply needs; the English sentence model stays behind help. Idempotent: refuses to run twice."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / 'lithuanian-dialogue-context.js'
ALT = ROOT / 'tools/dialogue_cue_alt_text.json'

ALTS = {
    "cv65-contract-deadline-v1": "The contract with its final sum, and a deadline two months ago.",
    "cv65-your-risk-v1": "His contract, his risk, and two extra months of rent for you.",
    "cv65-half-invoices-v1": "A compromise: half of the costs with invoices, finished in three weeks.",
    "cv65-penalty-v1": "For each late day, money comes off the price: fair to both sides."
}

BLOCK = """
/* (3.218) cv65: picture-led replies. Each caption names every part the reply needs; the English sentence stays behind
   help. The contract is a practice detail. */
function contractorApply(by){
 install(by?.cv65,'Your builder is two months late with your house renovation and now asks for more money.','cv65-contract-deadline-v1',[
  ['Point to the contract','cv65:1'],['Answer his reason','cv65:3'],['Offer a compromise','cv65:5'],['Set the terms','cv65:7']
 ],{}, {}, {}, {});
 const c=by?.cv65;if(c?.__dialogueContext){
  c.live.retainRoleCue=true;c.live.minCueSize=112;
  c.live.replyBeats={
   'cv65:1':homeWeekendBeat('cv65-contract-deadline-v1','You understand prices are rising · but the contract clearly states the final sum · and a deadline that passed two months ago'),
   'cv65:3':homeWeekendBeat('cv65-your-risk-v1','Perhaps · but the price risk was his when he signed · besides, the delay cost you two extra months of rent'),
   'cv65:5':homeWeekendBeat('cv65-half-invoices-v1','You propose a compromise · you cover half of the proven rise in material costs if he gives invoices · and he finishes within three weeks'),
   'cv65:7':homeWeekendBeat('cv65-penalty-v1','Then for each day of delay you will deduct the penalty in the contract · that is fair to both sides')
  };
 }
}
"""

s = CTX.read_text(encoding='utf-8')
assert 'contractorApply' not in s, 'already bound'
anchor = " spokespersonApply(by);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "\n contractorApply(by);", 1)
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
