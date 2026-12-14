"""Separate product image alternatives from private audit notes and hidden answers."""
import json,subprocess
from pathlib import Path
R=Path(__file__).resolve().parents[1];p=R/'lithuanian-dialogue-context.js';s=p.read_text(encoding='utf8');assert 'Plain visual alternatives' not in s
program="const fs=require('fs'),vm=require('vm'),s=fs.readFileSync('lithuanian-dialogue-context.js','utf8').replace('globalThis.WordamiDialogueCues=','globalThis.auditDescriptions=descriptions;globalThis.WordamiDialogueCues=');const c={};vm.createContext(c);vm.runInContext(s,c);console.log(JSON.stringify(Object.keys(c.auditDescriptions)));"
keys=set(json.loads(subprocess.check_output(['node','-e',program],cwd=R).decode('utf8')));alts=json.loads((R/'tools/dialogue_cue_alt_text.json').read_text(encoding='utf8'));assert keys==set(alts),dict(missing=sorted(keys-set(alts)),extra=sorted(set(alts)-keys))
at=s.index('globalThis.WordamiDialogueCues=');s=s[:at]+'/* Plain visual alternatives; source-review notes stay in private authoring records. */\nObject.assign(descriptions,'+json.dumps(alts,ensure_ascii=False,separators=(',',':'))+');\n'+s[at:];p.write_text(s,encoding='utf8');print('Applied '+str(len(alts))+' plain visual alternatives; native source and visible cue goals unchanged.')
