"""Puts the get-ready units of tools/lithuanian/ready.js into lang/lt.js: the cards, their place on the path, their tips, and meanings for
words no card gives. Safe to run again after editing ready.js: it replaces what it wrote before. Records nothing.
Run: python tools/lithuanian/build_ready.py"""
import json, os, re, subprocess
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; LT = ROOT / 'lang/lt.js'; HERE = Path(__file__).resolve().parent
units = json.loads(subprocess.run(['node', '-e', "process.stdout.write(JSON.stringify(require('./tools/lithuanian/ready.js')))"], cwd=ROOT, capture_output=True, check=True).stdout.decode('utf8'))
src = open(LT, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in src else '\n'; s = src.replace('\r\n', '\n')
def block(name, body, before=None, after=None):
    """replace the marked block, or put it in next to a text that occurs once"""
    global s
    a, b = f'/* BEGIN LT GET-READY {name} */', f'/* END LT GET-READY {name} */'; text = f'{a}\n{body}\n{b}\n'
    if a in s: s = s[:s.index(a)] + text + s[s.index(b) + len(b) + 1:]; return
    mark = before or after; assert s.count(mark) == 1, (name, s.count(mark)); s = s.replace(mark, text + mark if before else mark + text)
j = lambda x: json.dumps(x, ensure_ascii=False)
abc = 'abcdefgh'; ids = j([u['id'] for u in units])
cards = ',\n'.join('{id:%s,title:%s,en:%s,tip:%s,lessons:[\n%s\n]}' % (j(u['id']), j(u['title']), j(u['en']), j(u['tip']), ',\n'.join(' {id:%s,title:%s,items:%s}' % (j(u['id'] + abc[k]), j(l['t']), j(l['items'])) for k, l in enumerate(u['lessons']))) for u in units)
follows = '{' + ','.join(f"{j(u['after'])}:{j(u['id'])}" for u in units) + '}'
block('UNITS', f'''/* (3.238) The words a workshop uses that no earlier lesson taught, taught just before it (tools/lithuanian/ready.js).
   Each unit follows the one named here; TEN_STEPS below puts the course in path order. */
COURSE.push(
{cards});
Object.entries({follows}).forEach(([unit,id])=>{{const k=PATH.indexOf(unit);if(k<0)throw Error('No unit '+unit);PATH.splice(k+1,0,id);}});''', after='/* END A1 GET-READY UNITS */\n')
block('TILES', f'{ids}.forEach(id=>GET_READY_UNITS.add(id));', before='const ITEMS=[]; const BYID={};\n')
tips = {u['id'] + abc[k]: l['tip'] for u in units for k, l in enumerate(u['lessons'])}
speak = {u['id']: u['speak'] for u in units}
gloss = json.loads((HERE / 'ready_glossary.json').read_text(encoding='utf-8'))
sounds = json.loads((HERE / 'ready_sounds.json').read_text(encoding='utf-8'))
block('SOUNDS', f'Object.entries({j(sounds)}).forEach(([k,v])=>{{if(!PRON[k])PRON[k]=v;}});', before='Object.assign(PRON,{"balandis"')
here = {re.sub(r'[.,!?;:"]', '', k.lower()): v for k, v in json.loads((HERE / 'ready_sense.json').read_text(encoding='utf-8')).items()}
block('MEANINGS', f'Object.assign(HERE_MEANS,{j(here)});', after='const HERE_MEANS={};\n')
block('TIPS', f'Object.assign(LESSON_TIPS,{j(tips)});\nObject.assign(SPEAK_TIPS,{j(speak)});\nObject.entries({j(gloss)}).forEach(([k,v])=>{{if(!GLUE[k])GLUE[k]=v;}});', before='(()=>{const OWN=Object.assign({},LESSON_TIPS)')
open(str(LT) + '.new', 'w', encoding='utf-8', newline='').write(s.replace('\n', nl)); os.replace(str(LT) + '.new', LT)
print(len(units), 'units,', sum(len(u['lessons']) for u in units), 'lessons,', sum(len(l['items']) for u in units for l in u['lessons']), 'cards')
