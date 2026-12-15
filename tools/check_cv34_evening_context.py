"""3.206 cv34 language-evening picture-led replies.

Walks the whole conversation in text mode for both learner genders and the single path (run twice) at 320x568 and 390x844:
every reply turn shows its picture cue and a caption, the English sentence and the target are not visible before the
attempt, the fork shows two picture choices without the answer sentences, the full line is accepted. Then checks that
partial answers that drop a part the caption names are refused and fair complete answers are accepted, that the
that the cue images decode at 512x512, and that Spanish is untouched.
Writes output/cv34-evening-context-3.211/verification.json.
"""
import hashlib, http.server, json, sys, threading
from functools import partial
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.stdout.reconfigure(encoding='utf-8')
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from check_moving_shopping_context import Quiet, ready, FOUNDATIONS_SEED, SETUP

OUT = ROOT / 'output/cv34-evening-context-3.211'
FILES = ['index.html', 'sw.js', 'lithuanian-dialogue-context.js', 'tools/dialogue_cue_alt_text.json', 'lang/lt.js', 'lang/es.js']
EXPECTED = {'cv34:1': 'cv34-learning-lt-v1', 'cv34:3': 'cv34-seriously-thanks-v1', 'cv34:5': 'cv34-from-ask-back-v1', 'cv34:7': 'cv34-how-long-here-v1',
            'cv34:9': 'cv34-like-here-v1', 'cv34:11': 'cv34-tell-more-v1', 'cv34:13': 'cv34-idea-come-v1', 'cv34:14': 'cv34-ask-number-v1',
            'cv34:16': 'cv34-talk-tomorrow-v1'}
ACCEPT = [('cv34:1', 'Taip! Mokausi lietuvių kalbos.'), ('cv34:5', 'Aš esu iš Kanados. O tu?'), ('cv34:5', 'Esu iš Kanados. O tu?'),
          ('cv34:13', 'Taip, ateisiu.'), ('cv34:13', 'Puiki idėja! Ateisiu.'), ('cv34:16', 'Buvo malonu pasikalbėti. Iki rytojaus!')]
REJECT = [('cv34:3', 'Ačiū!'), ('cv34:3', 'Rimtai?'), ('cv34:5', 'Aš esu iš Kanados.'), ('cv34:5', 'O tu?'), ('cv34:11', 'Negali būti!'),
          ('cv34:11', 'Papasakok daugiau.'), ('cv34:16', 'Iki rytojaus!'), ('cv34:16', 'Buvo malonu pasikalbėti.'), ('cv34:1', 'Ne.'), ('cv34:13', 'Puiki idėja!')]

H = lambda: {f: hashlib.sha256((ROOT / f).read_bytes()).hexdigest() for f in FILES}
SEED = """arg=>{const now=Date.now(),base=()=>({lvl:3,ok:7,bad:1,ivl:7,due:now-86400000,up:'2000-01-01',fs:{s:7,d:4,t:now-7*86400000,day:'2000-01-01'}});
 S.sound=false;S.autoNext=false;S.repliesSeeded=1;S.me={g:arg.g,name:arg.g==='f'?'Ava':'Alex',from:'ca',job:'teacher'};personalise();S.convs.cv34={};S.replies={};
 for(const l of CONV_BY.cv34.all)if(l.kind==='m')S.replies[l.id]=base();for(const i of ITEMS)S.items[i.id]={...base(),seen:true,intro:true,st:3};save();startConv('cv34','text');}"""


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    hashes = H(); flows = []; fails = []; judged = []
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), partial(Quiet, directory=str(ROOT)))
    threading.Thread(target=srv.serve_forever, daemon=True).start(); url = f'http://127.0.0.1:{srv.server_port}/'
    try:
        with sync_playwright() as w:
            b = w.chromium.launch(channel='chrome', headless=True)
            for vw, vh in [(320, 568), (390, 844)]:
                for g in ['m', 'f']:
                    for branch in [0, 1]:
                        ctx = b.new_context(service_workers='block', viewport={'width': vw, 'height': vh}, is_mobile=vw == 320, has_touch=vw == 320)
                        p = ctx.new_page(); errs = []; p.on('pageerror', lambda e: errs.append(str(e)[:200]))
                        p.goto(url + '?lang=lt'); ready(p); p.evaluate(FOUNDATIONS_SEED); p.evaluate(SEED, {'g': g})
                        seen = []; captions = {}
                        while True:
                            p.wait_for_function("document.querySelector('#stage .done')||document.querySelector('[data-ch]')||document.querySelector('#cin:not(:disabled)')", timeout=30000)
                            if p.locator('#stage .done').count(): break
                            if p.locator('[data-ch]').count():
                                if p.locator('.choice-visual svg image').count() != 2: fails.append(f'{vw} {g} fork: picture choices missing')
                                opts = ' '.join(p.locator('[data-ch]').all_text_contents())
                                if 'svaigsta' in opts or 'nugarą' in opts or 'spinning.' in opts: fails.append(f'{vw} {g} fork shows the answer: {opts!r}')
                                p.locator(f'[data-ch="{branch}"]').click(); continue
                            lid = p.evaluate('CV.lines[CV.i].id'); target = p.evaluate('CV.lines[CV.i].lt'); en = p.evaluate('CV.lines[CV.i].en')
                            turn = p.locator('#turn').inner_text()
                            if target in turn or en in turn: fails.append(f'{vw} {g} {lid}: model visible before the attempt')
                            if lid in EXPECTED:
                                src = p.evaluate("()=>{const e=[...document.querySelectorAll('#msgs .lv-panel')].at(-1)?.querySelector('img,.qc-role-visual image');return e?.src||e?.getAttribute('href')||''}")
                                if EXPECTED[lid] not in (src or ''): fails.append(f'{vw} {g} {lid}: cue {src!r}, expected {EXPECTED[lid]}')
                                cap = p.evaluate("()=>{const c=[...document.querySelectorAll('#msgs .qc-cue')].pop();const e=c&&c.querySelector('.lv-essential');return e?e.innerText:(c?c.innerText:'')}")
                                captions[lid] = cap
                                if not cap.strip(): fails.append(f'{vw} {g} {lid}: no caption')
                                seen.append(lid)
                            else:
                                fails.append(f'{vw} {g} unexpected learner turn {lid}')
                            old = p.evaluate('CV.i'); p.locator('#cin').fill(target); p.locator('#btn-check').click()
                            p.wait_for_function('old=>CV.i>old||document.querySelector("#stage .done")', arg=old, timeout=15000)
                        need = 9
                        if len(seen) < need: fails.append(f'{vw} {g} b{branch}: only {seen}')
                        if errs: fails.append(f'{vw} {g} errors {errs[:2]}')
                        flows.append(dict(viewport=[vw, vh], gender=g, branch=branch, cues=seen, captions=captions))
                        ctx.close()
            # answers through the real Check button
            ctx = b.new_context(service_workers='block', viewport={'width': 320, 'height': 568}, is_mobile=True, has_touch=True)
            p = ctx.new_page(); errs = []; p.on('pageerror', lambda e: errs.append(str(e)[:200]))
            p.goto(url + '?lang=lt'); ready(p); p.evaluate(FOUNDATIONS_SEED)
            p.evaluate("()=>{S.me={g:'m',name:'Alex',from:'ca',job:'teacher'};personalise();save();}")
            for lid, text, exp in [(a, t, True) for a, t in ACCEPT] + [(a, t, False) for a, t in REJECT]:
                p.evaluate(SETUP, dict(owner='cv34', id=lid, g='m')); p.locator('#cin').wait_for(timeout=8000)
                p.locator('#cin').fill(text); p.locator('#btn-check').click(); p.wait_for_timeout(450)
                fb = p.locator('#turn').inner_text()
                ok = ('Correct' in fb or 'works too' in fb or 'works here' in fb) and 'part of it' not in fb and 'Not quite' not in fb
                p.evaluate('stopConv()')
                judged.append(dict(id=lid, said=text, expect=exp, accepted=ok, feedback=fb.replace('\n', ' / ')[-160:]))
                if ok != exp: fails.append(f"{lid} {text!r}: expected {'accept' if exp else 'refuse'}, got {fb[-120:]!r}")
            files = p.evaluate("WordamiDialogueCues.files().filter(f=>f.includes('cv34-'))")
            if len(files) != 9: fails.append(f'cue files {len(files)}')
            for f in files:
                okim = p.evaluate("async f=>{const i=new Image();i.src=f;await i.decode();return i.naturalWidth===512&&i.naturalHeight===512}", f)
                if not okim: fails.append(f'{f} not 512x512')
            p.goto(url + '?lang=es'); ready(p)
            if p.evaluate("CONVS.some(c=>c.__dialogueContext&&c.live.open!==c.scene)"): fails.append('Spanish conversations gained dialogue context')
            if errs: fails.append(f'errors {errs[:2]}')
            b.close()
    finally:
        srv.shutdown()
    if H() != hashes: fails.append('sources changed during the check')
    rep = dict(passed=not fails, sources_sha256=hashes, flows=flows, judged=judged, fails=fails,
               limits=['Synthetic complete-conversation paths and typed answers; no human spontaneous transfer claim.', 'Captions and cues are actor-neutral; the home country comes from the profile and is not pictured.'])
    (OUT / 'verification.json').write_text(json.dumps(rep, ensure_ascii=False, indent=2) + '\n', encoding='utf8')
    for f in fails: print('FAIL', f)
    print(json.dumps({'passed': not fails, 'flows': len(flows), 'judged': len(judged)}))
    sys.exit(0 if not fails else 1)


if __name__ == '__main__':
    main()
