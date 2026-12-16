"""Builds french-dialogue-context.js: the picture and caption each French conversation reply is recalled from. Source:
tools/french/pictures.json {line id: picture name} (made from the reviewed maps) and the alt texts below it.
Run: python tools/french/build_pictures.py [--check]   (--collect: rebuild pictures.json from output/french-pictures/map-*.json and the drawings)"""
import json, os, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]; SRC = HERE / 'pictures.json'; OUT = ROOT / 'french-dialogue-context.js'
sys.stdout.reconfigure(encoding='utf-8')
def collect():
    from build_art import load
    alt = {}
    for l in (ROOT / 'output/french-pictures/library.txt').read_text(encoding='utf-8').splitlines(): n, a = l.split(' | ')[:2]; alt[n] = a
    for p in sorted((HERE / 'art').glob('part*.py')):
        for n, (_, a) in load(p).items(): alt[n] = a
    use = {}
    for p in sorted((ROOT / 'output/french-pictures').glob('map-*.json')):
        for i, v in json.loads(p.read_text(encoding='utf-8')).items(): use[i] = v.get('use') or v['new']
    SRC.write_text(json.dumps({'replies': use, 'alt': {n: alt[n] for n in sorted(set(use.values()))}}, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
def main():
    if '--collect' in sys.argv: collect()
    d = json.loads(SRC.read_text(encoding='utf-8')); missing = [n for n in d['alt'] if not (ROOT / f'pics/art-v2/lt-dialogue-{n}.webp').exists()]
    if missing: print('not drawn yet:', len(missing), missing[:5]); return 1
    text = '''/* Picture-led replies for the French conversations: each reply turn shows a picture with the line's own instruction as its caption,
   and the French is recalled from that. Built by tools/french/build_pictures.py from tools/french/pictures.json; do not edit by hand. */
(()=>{'use strict';
const alt=%s;
const replies=%s;
const file=name=>'pics/art-v2/lt-dialogue-'+name+'.webp',files=()=>[...new Set(Object.values(replies))].map(file);
function apply(by){globalThis.WordamiDialogueCues.register(alt);
 for(const c of Object.values(by||{})){const mine=c.all.filter(l=>l.kind==='m');if(!mine.length||c.__dialogueContext||!mine.every(l=>replies[l.id]))continue;
  c.live={compact:true,pics:['dialogue:'+replies[mine[0].id]],get open(){return c.scene},goals:[],beats:{},acceptedReplies:{},replyMeanings:{},choiceVisuals:{},retainRoleCue:true,minCueSize:112,
   say:Object.fromEntries(mine.map(l=>[l.id,'What do you say?'])),
   replyBeats:Object.fromEntries(mine.map(l=>[l.id,[['dialogue:'+replies[l.id]],l.hint,true]]))};
  c.__dialogueContext=true;}}
globalThis.WordamiFrenchCues=Object.freeze({apply,files});
if(typeof LANG!=='undefined'&&LANG.code==='fr'&&typeof CONV_BY!=='undefined')apply(CONV_BY);
})();
''' % (json.dumps(d['alt'], ensure_ascii=False, separators=(',', ':')), json.dumps(d['replies'], ensure_ascii=False, separators=(',', ':')))
    if '--check' in sys.argv:
        ok = OUT.exists() and OUT.read_text(encoding='utf-8') == text; print('up to date' if ok else 'french-dialogue-context.js is out of date'); return 0 if ok else 1
    new = OUT.with_suffix('.js.new'); new.write_text(text, encoding='utf-8', newline='\n'); os.replace(new, OUT); print(json.dumps({'replies': len(d['replies']), 'pictures': len(d['alt'])})); return 0
if __name__ == '__main__': sys.exit(main())
