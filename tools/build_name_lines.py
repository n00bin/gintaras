"""The course lines that say the learner's name, as sentences with a gap for it. Writes the list into name-voice.js (the app) and
supabase/functions/wordami-name-voice/lines.ts (the server, which only ever records these sentences).
Every language that has a course is included (the owner's rule: the voices say the learner's name in every language), and each needs
its Google voice code in CODE in supabase/functions/wordami-name-voice/index.ts.
Run after a line with a name changes: python tools/build_name_lines.py   (--check: fail if the lists are out of date)"""
import http.server, json, re, sys, threading
from functools import partial
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_moving_shopping_context import Quiet, ready, ROOT
sys.stdout.reconfigure(encoding='utf-8')
# 'me' lines are said by the learner's voice (and, on lesson cards, the two lesson voices); the others by whoever speaks
GET = r"""()=>{const gap=t=>LANG.code==='lt'?t.replace(/(?<!\p{L})Tomas(?!\p{L})/gu,'{nom}').replace(/(?<!\p{L})Tomai(?!\p{L})/gu,'{voc}').replace(/(?<!\p{L})Tomu(?!\p{L})/gu,'{ins}'):t.replace(new RegExp(HAS_NAME.source,'gu'),'{nom}'); /* every other language: its own base name, unchanged by grammar */
 const out={};persLines().forEach(([x,role])=>{const t=x.lt0||x.lt;if(!HAS_NAME.test(t))return;const m=gap(persText(t,role,{g:'m'})),f=gap(persText(t,role,{g:'f'}));if(!/\{/.test(m))return;
  let voices;if(role==='me')voices=/^cv/.test(x.id)?[ME_GV.m,ME_GV.f]:['ona','leonas',ME_GV.m,ME_GV.f];else{const p=x.conv.cast[x.who||0];voices=[castVoice(p)];}
  out[x.id]=m===f?[m,voices]:[m,voices,f];});const n=ITEMS.find(i=>i.lt0&&HAS_NAME.test(i.lt0)&&persAudio(i,'me',{name:'X',g:'m'}).id==='me1:name')||ITEMS.find(i=>/^(Mano vardas Tomas|Me llamo Tomás)$/.test(i.lt0||i.lt));if(n)out['me1:name']=out[n.id];
 const dot=t=>/[.!?]$/.test(t)?t:t+'.';Object.values(out).forEach(r=>{r[0]=dot(r[0]);if(r[2])r[2]=dot(r[2]);});return out;}"""
def main():
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), partial(Quiet, directory=str(ROOT))); threading.Thread(target=srv.serve_forever, daemon=True).start()
    L = {}
    with sync_playwright() as w:
        b = w.chromium.launch(channel='chrome', headless=True)
        langs = ['lt']
        for lang in langs:
            p = b.new_context(service_workers='block').new_page(); p.goto(f'http://127.0.0.1:{srv.server_port}/?lang={lang}&preview=1'); ready(p)
            assert p.evaluate('LANG.code') == lang, lang
            if lang == 'lt': langs += p.evaluate("LANGS.filter(l=>!l.planned&&l.code!=='lt').map(l=>l.code)")
            L[lang] = p.evaluate(GET); assert 'me1:name' in L[lang], (lang, 'has no recorded line that says the name')
        b.close()
    srv.shutdown()
    server = (ROOT / 'supabase/functions/wordami-name-voice/index.ts').read_text(encoding='utf-8'); codes = re.search(r'const CODE[^=]*= \{(.*?)\}', server)[1]
    missing = [x for x in L if f'{x}: "' not in codes]; assert not missing, ('no voice code on the server for', missing)
    text = json.dumps(L, ensure_ascii=False, separators=(',', ':')).replace('\u202f', '\\u202f'); stale = []  # the narrow space before ? and ! stays visible in the files
    for path, start, end in ((ROOT / 'name-voice.js', 'const LINES=', ';//lines'), (ROOT / 'supabase/functions/wordami-name-voice/lines.ts', 'export const LINES: Lines = ', ';//lines')):
        s = path.read_bytes().decode('utf-8'); i = s.index(start) + len(start); j = s.index(end, i)
        if s[i:j] != text:
            stale.append(path.name)
            if '--check' not in sys.argv: path.write_bytes((s[:i] + text + s[j:]).encode('utf-8'))
    print(json.dumps({'lines': {k: len(v) for k, v in L.items()}, 'sentences': {k: len({(t, v) for r in d.values() for t in [r[0]] + r[2:] for v in r[1]}) for k, d in L.items()}, 'changed': stale}))
    return 1 if stale and '--check' in sys.argv else 0
if __name__ == '__main__': sys.exit(main())
