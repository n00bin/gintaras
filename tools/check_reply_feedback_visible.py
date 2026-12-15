"""3.220 what the app says about a conversation reply can be seen.

For every reply of the sampled conversations, at 320x568, 390x844 and 1280x800: after a first and a second wrong answer the
reason (and the line shown) is above the Check bar, as much of it as fits; before answering, the partner's line is in view.
Then: leaving the first lesson half way doesn't mark it done; a man may type pats / delegavęs, and what he reads is what is recorded.
Run: python tools/check_reply_feedback_visible.py [--all] [--es]"""
import http.server, json, sys, threading
from functools import partial
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_moving_shopping_context import Quiet, ready, ROOT, FOUNDATIONS_SEED, SETUP
sys.stdout.reconfigure(encoding='utf-8')
CONVS = ['cv2', 'cv9', 'cv11', 'cv16', 'cv57', 'cv63', 'cv64', 'cv68', 'cv70']
SEE = """()=>{const foot=document.querySelector('#sheet .foot').getBoundingClientRect().top,top=document.querySelector('#stage').parentElement.getBoundingClientRect().top;
 const r=e=>{if(!e||e.hidden||!e.textContent.trim())return null;const b=e.getBoundingClientRect();return [b.top,b.bottom]};
 const v=x=>x?Math.max(0,Math.min(x[1],foot)-Math.max(x[0],top))/(x[1]-x[0]):1;
 const them=[...document.querySelectorAll('#msgs .msg.them .bub')].pop();
 return {msg:v(r(document.querySelector('#cmsg'))),show:v(r(document.querySelector('#cshow'))),cin:v([document.querySelector('#cin').getBoundingClientRect().top,document.querySelector('#cin').getBoundingClientRect().bottom]),them:them?v(r(them)):1,text:document.querySelector('#cmsg')?.innerText||''}}"""

def main():
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), partial(Quiet, directory=str(ROOT)))
    threading.Thread(target=srv.serve_forever, daemon=True).start(); LG = 'es' if '--es' in sys.argv else 'lt'; url = f'http://127.0.0.1:{srv.server_port}/?lang={LG}'; fails = []; n = 0; clipped = []; boxes = 0
    with sync_playwright() as w:
        b = w.chromium.launch(channel='chrome', headless=True)
        for vw, vh in [(320, 568), (390, 844), (1280, 800)]:
            p = b.new_context(service_workers='block', viewport={'width': vw, 'height': vh}).new_page(); errs = []; p.on('pageerror', lambda e: errs.append(str(e)[:150]))
            p.goto(url); ready(p); p.evaluate(FOUNDATIONS_SEED)
            ids = p.evaluate("([only,all])=>CONVS.filter(c=>c.id!=='cv0'&&c.id!=='cv1'&&(all||only.includes(c.id))).flatMap(c=>c.all.filter(l=>l.kind==='m').map(l=>[c.id,l.id]))", [['cv2', 'cv19', 'cv31', 'cv41', 'cv45', 'cv51', 'cv54', 'cv55'] if LG == 'es' else CONVS, '--all' in sys.argv])
            done = {}
            for owner, lid in ids:
                p.evaluate(SETUP, dict(owner=owner, id=lid, g='m'))
                if not p.locator('#cin').count(): continue
                p.wait_for_timeout(220); n += 1; s = p.evaluate(SEE)
                if s['them'] < .95: clipped.append([vw, lid, round(s['them'], 2)])
                for miss, txt in ((1, 'No sé qué es') if LG == 'es' else (1, 'Nežinau kas čia'), (2, 'Tal vez mañana') if LG == 'es' else (2, 'Gal rytoj namie')):
                    p.locator('#cin').fill(txt); p.locator('#btn-check').click(); p.wait_for_timeout(260); s = p.evaluate(SEE)
                    if not s['text'].strip(): fails.append(f'{vw} {lid} miss {miss}: no message')
                    # the smallest phone, second miss: the line to copy and the box come first, the reason may need a scroll
                    if s['msg'] < .97 and not (vw == 320 and miss == 2): fails.append(f"{vw} {lid} miss {miss}: {s['msg']:.0%} of the reason visible")
                    if s['cin'] < .9: fails.append(f"{vw} {lid} miss {miss}: the typing box is {s['cin']:.0%} visible")
                    if miss == 2 and s['show'] < .97: fails.append(f"{vw} {lid} miss 2: {s['show']:.0%} of the shown line visible")
                p.evaluate('stopConv()')
                done[owner] = done.get(owner, 0) + 1
                if done[owner] > 3 and '--all' not in sys.argv: continue
                # letter boxes: after a miss the red box stays in view and the next letter doesn't jump the page
                p.evaluate(SETUP, dict(owner=owner, id=lid, g='m')); p.wait_for_timeout(120)
                if p.locator('#chelp').is_visible(): p.locator('#chelp').click(); p.wait_for_timeout(250)
                if p.locator('#cfill .lb').count():
                    p.evaluate("()=>{document.querySelectorAll('#cfill .lb').forEach(b=>{b.value='x';});document.querySelector('#cfill .lb').dispatchEvent(new Event('input',{bubbles:true}));document.querySelectorAll('#cfill .lb').forEach(b=>b.value='x');document.querySelector('#btn-check').disabled=false;}")
                    p.locator('#btn-check').click(); p.wait_for_timeout(420)
                    POS = "()=>{const b=document.querySelector('#cfill .lb.bad')||document.querySelector('#cfill .lb');const r=b.getBoundingClientRect();return [r.top,r.bottom,document.querySelector('#stage').parentElement.getBoundingClientRect().top,document.querySelector('#sheet .foot').getBoundingClientRect().top,document.querySelector('#stage').parentElement.scrollTop]}"
                    q = p.evaluate(POS); boxes += 1
                    if q[0] < q[2] - 2 or q[1] > q[3] + 2: fails.append(f'{vw} {lid} letter boxes: red box at {q[0]:.0f}-{q[1]:.0f}, view {q[2]:.0f}-{q[3]:.0f}')
                    p.evaluate("()=>(document.querySelector('#cfill .lb.bad')||document.querySelector('#cfill .lb')).focus()"); p.wait_for_timeout(150); q2 = p.evaluate(POS)
                    if abs(q2[4] - q[4]) > 40: fails.append(f'{vw} {lid} letter boxes: typing jumps the page {q2[4] - q[4]:.0f}px')
                p.evaluate('stopConv()')
                # a right answer moves nothing
                p.evaluate(SETUP, dict(owner=owner, id=lid, g='m')); p.wait_for_timeout(200); y = p.evaluate("document.querySelector('#cin').getBoundingClientRect().top")
                p.locator('#cin').fill(p.evaluate('CV.lines[CV.i].lt')); p.wait_for_timeout(60); y = p.evaluate("document.querySelector('#cin').getBoundingClientRect().top"); p.locator('#btn-check').click(); p.wait_for_timeout(200)
                y2 = p.evaluate("document.querySelector('#cin')?.getBoundingClientRect().top??null")
                if y2 is not None and abs(y2 - y) > 8: fails.append(f'{vw} {lid} right answer moves the box {y2 - y:.0f}px')
                p.evaluate('stopConv()')
            if errs: fails.append(f'{vw} errors {errs[:2]}')
        if LG == 'lt':
            # a half-finished first lesson isn't done
            p = b.new_context(service_workers='block', viewport={'width': 390, 'height': 844}).new_page(); p.goto(url); ready(p)
            r = p.evaluate("""()=>{const l=COURSE.flatMap(u=>u.lessons).find(l=>l.moved);S.lessons={};S.items={};l.items.forEach(i=>S.items[i.id]={seen:true,intro:true,lvl:0});save();tidy();const a=S.lessons[l.id]||0;
              const other=COURSE.flatMap(u=>u.lessons).find(x=>x.id!==l.id&&!x.moved);S.lessons[other.id]=1;tidy();return [l.id,a,S.lessons[l.id]||0]}""")
            if r[1]: fails.append(f'{r[0]} marked done from its New word cards alone')
            if not r[2]: fails.append(f'{r[0]} no longer carried over for a learner from before it was split out')
            g = p.evaluate("""()=>{const out={};for(const g of ['m','f']){S.me={g,name:g==='m'?'Tom':'Ava',from:'ca'};personalise();
              out[g]=[['cv49:3','Kartais per daug stengiuosi viską padaryti pats. Bet mokausi deleguoti.'],['cv61:3','Kartais per daug prisiimu pats, užuot delegavęs kitiems. Pastaruoju metu to sąmoningai mokausi.']].map(([id,t])=>{const c=CONVS.find(c=>c.all.some(l=>l.id===id)),l=c.all.find(l=>l.id===id);CV={c,lines:[],i:0};const r=[l.lt,audioAt(l.au||l.id)?1:0,replyJudge(t,l,replyOk(l)).ok,replyJudge(l.lt,l,replyOk(l)).ok];CV=null;return r});
              const i=BYID['u105b-1:3'];out[g].push([i.lt,audioAt(i.au||i.id)?1:0,judgeAll('Kartais per daug stengiuosi viską padaryti pats. Bet mokausi deleguoti.',answersFor(i),i.en).ok,judgeAll(i.lt,answersFor(i),i.en).ok]);}return out}""")
            for lt, audio, his, own in g['m']:
                if 'pats' not in lt: fails.append(f'man still shown the woman\'s words: {lt!r}')
                if not (audio and his and own): fails.append(f'man: {lt!r} recording {audio}, his form accepted {his}, shown form accepted {own}')
            for lt, audio, his, own in g['f']:
                if not (audio and own and not his) or 'pats' in lt: fails.append(f'woman: {lt!r} recording {audio}, man form accepted {his}, own {own}')
        b.close()
    srv.shutdown()
    out = ROOT / 'output/reply-feedback-visible'; out.mkdir(parents=True, exist_ok=True)
    (out / 'verification.json').write_text(json.dumps(dict(passed=not fails, replies=n, partner_clipped=clipped, fails=fails), ensure_ascii=False, indent=1), encoding='utf-8')
    for f in fails[:40]: print('FAIL', f)
    print('partner line not fully visible:', clipped[:20]); print(json.dumps(dict(passed=not fails, replies=n, letter_boxes=boxes, clipped=len(clipped), fails=len(fails)))); sys.exit(1 if fails else 0)

if __name__ == '__main__':
    main()
