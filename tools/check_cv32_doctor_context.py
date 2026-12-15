"""3.205 cv32 doctor picture-led replies.

Walks the whole conversation in text mode for both learner genders and both headache branches at 320x568 and 390x844:
every reply turn shows its picture cue and a caption, the English sentence and the target are not visible before the
attempt, the fork shows two picture choices without the answer sentences, the full line is accepted. Then checks that
partial answers that drop a part the caption names are refused and fair complete answers are accepted, that the
that the eight cue images decode at 512x512, and that Spanish is untouched.
Writes output/cv32-doctor-context-3.211/verification.json.
"""
import hashlib, http.server, json, sys, threading
from functools import partial
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.stdout.reconfigure(encoding='utf-8')
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from check_moving_shopping_context import Quiet, ready, FOUNDATIONS_SEED, SETUP

OUT = ROOT / 'output/cv32-doctor-context-3.211'
FILES = ['index.html', 'sw.js', 'lithuanian-dialogue-context.js', 'tools/dialogue_cue_alt_text.json', 'lang/lt.js', 'lang/es.js']
EXPECTED = {'cv32:1': 'cv32-caught-cold-v1', 'cv32:3': 'cv32-cough-runny-v2', 'cv32:5o0': 'cv32-head-spinning-v1', 'cv32:5o1': 'cv32-back-hurts-v2',
            'cv32:7': 'cv32-need-medicine-v1', 'cv32:9': 'cv32-sea-allowed-v1', 'cv32:11': 'cv32-agree-thanks-v1', 'cv32:14': 'cv32-feel-better-v1'}
ACCEPT = [('cv32:1', 'Laba diena. Peršalau.'), ('cv32:3', 'Taip, kosėju. Ir man sloga.'), ('cv32:5o1', 'Ne, man skauda nugarą.'),
          ('cv32:7', 'Ar man reikia vaistų?'), ('cv32:11', 'Gerai, labai ačiū!'), ('cv32:14', 'Jaučiuosi geriau. Ačiū!')]
REJECT = [('cv32:1', 'Laba diena.'), ('cv32:1', 'Aš peršalau.'), ('cv32:3', 'Taip, aš kosėju.'), ('cv32:3', 'Kosėju.'), ('cv32:5o0', 'Taip.'),
          ('cv32:5o1', 'Ne.'), ('cv32:5o1', 'Taip, man skauda nugarą.'), ('cv32:9', 'Ar galima?'), ('cv32:11', 'Gerai.'), ('cv32:11', 'Labai ačiū!'),
          ('cv32:14', 'Ačiū!'), ('cv32:14', 'Aš jaučiuosi geriau.')]

H = lambda: {f: hashlib.sha256((ROOT / f).read_bytes()).hexdigest() for f in FILES}
SEED = """arg=>{const now=Date.now(),base=()=>({lvl:3,ok:7,bad:1,ivl:7,due:now-86400000,up:'2000-01-01',fs:{s:7,d:4,t:now-7*86400000,day:'2000-01-01'}});
 S.sound=false;S.autoNext=false;S.repliesSeeded=1;S.me={g:arg.g,name:arg.g==='f'?'Ava':'Alex',from:'ca',job:'teacher'};personalise();S.convs.cv32={};S.replies={};
 for(const l of CONV_BY.cv32.all)if(l.kind==='m')S.replies[l.id]=base();for(const i of ITEMS)S.items[i.id]={...base(),seen:true,intro:true,st:3};save();startConv('cv32','text');}"""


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
                        need = 7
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
                p.evaluate(SETUP, dict(owner='cv32', id=lid, g='m')); p.locator('#cin').wait_for(timeout=8000)
                p.locator('#cin').fill(text); p.locator('#btn-check').click(); p.wait_for_timeout(450)
                fb = p.locator('#turn').inner_text()
                ok = ('Correct' in fb or 'works too' in fb or 'works here' in fb) and 'part of it' not in fb and 'Not quite' not in fb
                p.evaluate('stopConv()')
                judged.append(dict(id=lid, said=text, expect=exp, accepted=ok, feedback=fb.replace('\n', ' / ')[-160:]))
                if ok != exp: fails.append(f"{lid} {text!r}: expected {'accept' if exp else 'refuse'}, got {fb[-120:]!r}")
            files = p.evaluate("WordamiDialogueCues.files().filter(f=>f.includes('cv32-'))")
            if len(files) != 10: fails.append(f'cue files {len(files)}')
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
               limits=['Synthetic complete-conversation paths and typed answers; no human spontaneous transfer claim.', 'Captions and cues are actor-neutral; the illness belongs to the scene, not the learner.'])
    (OUT / 'verification.json').write_text(json.dumps(rep, ensure_ascii=False, indent=2) + '\n', encoding='utf8')
    for f in fails: print('FAIL', f)
    print(json.dumps({'passed': not fails, 'flows': len(flows), 'judged': len(judged)}))
    sys.exit(0 if not fails else 1)


if __name__ == '__main__':
    main()
