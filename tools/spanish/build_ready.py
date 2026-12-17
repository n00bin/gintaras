"""Puts the get-ready units of tools/spanish/ready.js into lang/es.js: the cards, their place on the path (right before their workshop), and
their tips. Safe to run again after editing ready.js: it replaces what it wrote before. Records nothing.
Run: python tools/spanish/build_ready.py"""
import json, os, re, subprocess
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; ES = ROOT / 'lang/es.js'
units = json.loads(subprocess.run(['node', '-e', "process.stdout.write(JSON.stringify(require('./tools/spanish/ready.js')))"], cwd=ROOT, capture_output=True, check=True).stdout.decode('utf8'))
src = open(ES, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in src else '\n'; s = src.replace('\r\n', '\n')
def block(name, body, before=None, after=None):
    """replace the marked block, or put it in next to a line that occurs once"""
    global s
    a, b = f'/* BEGIN ES GET-READY {name} */', f'/* END ES GET-READY {name} */'; text = f'{a}\n{body}\n{b}\n'
    if a in s: s = s[:s.index(a)] + text + s[s.index(b) + len(b) + 1:]; return
    mark = before or after; assert s.count(mark) == 1, (name, s.count(mark)); s = s.replace(mark, text + mark if before else mark + text)
j = lambda x: json.dumps(x, ensure_ascii=False)
abc = 'abcdefgh'
cards = ',\n'.join('{id:%s,title:%s,en:%s,tip:%s,lessons:[\n%s\n]}' % (j(u['id']), j(u['title']), j(u['en']), j(u['tip']), ',\n'.join(' {id:%s,title:%s,items:%s}' % (j(u['id'] + abc[k]), j(l['t']), j(l['items'])) for k, l in enumerate(u['lessons']))) for u in units)
after = '{' + ','.join(f"{j(u['after'])}:{j(u['id'])}" for u in units) + '}'
block('UNITS', f'''/* (3.235) The words a workshop uses that no earlier lesson taught, taught just before it (tools/spanish/ready.js). */
COURSE.push(
{cards});
/* each one follows the unit named here; the course is then put in path order again, so units are numbered as they come */
(()=>{{const follows={after};Object.entries(follows).forEach(([unit,id])=>{{const k=PATH.indexOf(unit);if(k<0)throw Error('No unit '+unit);PATH.splice(k+1,0,id);}});
  const at=new Map(PATH.map((p,k)=>[p,k]));COURSE.sort((a,b)=>at.get(a.id)-at.get(b.id));}})();''', before='/* Split every lesson into bite-size parts of 5 words, then flatten items with ids and back-references */\n')
tips = {u['id'] + abc[k] + '-1': l['tip'] for u in units for k, l in enumerate(u['lessons'])}
speak = {u['id']: u['speak'] for u in units}
m = re.search(r'^Object\.assign\(LESSON_TIPS,\{"u42a-1".*$', s, re.M); assert m
block('TIPS', f'Object.assign(SPEAK_TIPS,{j(speak)});\nObject.assign(LESSON_TIPS,{j(tips)});', after=m.group(0) + '\n')
ids = j([u['id'] for u in units])
gloss = json.loads((ROOT / 'tools/spanish/ready_glossary.json').read_text(encoding='utf-8'))
sense = json.loads((ROOT / 'tools/spanish/ready_sense.json').read_text(encoding='utf-8'))
block('SENSE', f"""/* what a word means in this very phrase, where its usual meaning is another one */
(()=>{{const key=t=>t.split(' ').map(w=>norm(w)).join(' '),here=Object.fromEntries(Object.entries({j(sense)}).map(([t,m])=>[key(t),m])),usual=LANG.sense;LANG.sense=(ws,k)=>here[ws.join(' ')]?.[ws[k]]||usual(ws,k);}})();""", before="function builtFrom(item){const ws=item.lt.split(' ');")
block('GLOSSARY', f'Object.assign(GLUE,Object.fromEntries(Object.entries({j(gloss)}).filter(([w])=>!GLUE[w])));', after='/* END ES CEFR TILES */\n')
block('TILES', f"(()=>{{const U=new Set({ids});ITEMS.filter(i=>U.has(i.unit.id)).forEach(i=>{{if(/[,.!?¿¡–]/.test(i.lt)||i.lt.split(' ').length>2){{NO_PIC.add(i.lt);if(typeof ART_NONE!=='undefined')ART_NONE.add(i.lt);}}else if(!EMOJI[i.lt])EMOJI[i.lt]='#'+i.en.split(/[ ,(]/).pop().slice(0,9);}});}})();", after='/* END ES CEFR TILES */\n')
open(str(ES) + '.new', 'w', encoding='utf-8', newline='').write(s.replace('\n', nl)); os.replace(str(ES) + '.new', ES)
print(len(units), 'units,', sum(len(u['lessons']) for u in units), 'lessons,', sum(len(l['items']) for u in units for l in u['lessons']), 'cards')
