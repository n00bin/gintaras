"""Spanish (or, with --lang=fr, French) picture-led conversations, played from start to finish for a man and a woman at 320x568 and 390x844: every reply shows
its picture and caption, the partner's message and the box are in view, the Spanish isn't shown before the attempt, the full
line counts, the first part alone doesn't; every picture decodes. Run: python tools/check_es_pictures.py [cv17 cv18 ...]"""
import http.server, json, re, sys, threading
from functools import partial
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_moving_shopping_context import Quiet, ready, ROOT, FOUNDATIONS_SEED, SETUP
sys.stdout.reconfigure(encoding='utf-8')
SEED = """([id,g])=>{const now=Date.now(),base=()=>({lvl:3,ok:7,bad:1,ivl:7,due:now-86400000,up:'2000-01-01',fs:{s:7,d:4,t:now-7*86400000,day:'2000-01-01'}});
 S.coursePathAccess=[id];S.sound=false;S.autoNext=false;S.repliesSeeded=1;S.me={g,name:g==='f'?'Ava':'Alex',from:'ca'};personalise();S.convs=Object.fromEntries(CONVS.filter(c=>c.id!==id).map(c=>[c.id,{done:true}]));S.replies={};for(const l of CONV_BY[id].all)if(l.kind==='m')S.replies[l.id]=base();
 for(const i of ITEMS)S.items[i.id]={...base(),seen:true,intro:true,st:3};save();startConv(id,'text');}"""
VIEW = """()=>{const F=document.querySelector('#sheet .foot').getBoundingClientRect().top,T=document.querySelector('#stage').parentElement.getBoundingClientRect().top,v=e=>{if(!e)return 0;const r=e.getBoundingClientRect();return r.height<4?0:Math.max(0,Math.min(r.bottom,F)-Math.max(r.top,T))/r.height};
 const cue=[...document.querySelectorAll('#msgs .qc-cue')].pop(),img=cue?.querySelector('img'),cap=cue?.querySelector('.lv-essential');return {img:img?.getAttribute('src')||'',iv:v(img),cap:cap?.innerText||'',cv:v(cap),them:v([...document.querySelectorAll('#msgs .msg.them .bub,#msgs .qc-cue .bub')].pop()),box:v(document.querySelector('#cin')),wide:document.documentElement.scrollWidth>innerWidth+1}}"""
CODE = 'fr' if '--lang=fr' in sys.argv else 'es'
def main():
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), partial(Quiet, directory=str(ROOT))); threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = f'http://127.0.0.1:{srv.server_port}/?lang={CODE}&preview=1'; fails = []; turns = flows = partials = 0; low = []
    with sync_playwright() as w:
        b = w.chromium.launch(channel='chrome', headless=True)
        for vw, vh in [(320, 568), (390, 844)]:
            p = b.new_context(service_workers='block', viewport={'width': vw, 'height': vh}).new_page(); errs = []; p.on('pageerror', lambda e: errs.append(str(e)[:160] + ' @ ' + ' '.join(re.findall(r'([\w.-]+(?:\.js|\.html|/\?lang=\w+[^ ]*?):\d+)', e.stack or '')[:3]))); p.goto(url); ready(p); p.evaluate(FOUNDATIONS_SEED)
            ids = p.evaluate("CONVS.filter(c=>c.__dialogueContext).map(c=>c.id)"); ask = [a for a in sys.argv[1:] if a.startswith('cv')]; ids = [i for i in ids if not ask or i in ask]
            if vw == 320:
                bad = p.evaluate("async()=>{const o=[];for(const f of (LANG.code==='fr'?WordamiFrenchCues:WordamiSpanishCues).files()){try{const i=new Image();i.src=f;await i.decode();if(i.naturalWidth!==512)o.push(f)}catch(e){o.push(f)}}return o}")
                if bad: fails.append(f'pictures {bad[:5]}')
            for cid in ids:
                for g in (['m', 'f'] if vw == 320 else ['f']):
                    q = p; p = b.new_context(service_workers='block', viewport={'width': vw, 'height': vh}).new_page(); p.on('pageerror', lambda e: errs.append(str(e)[:160] + ' @ ' + ' '.join(re.findall(r'([\w.-]+(?:\.js|\.html|/\?lang=\w+[^ ]*?):\d+)', e.stack or '')[:3]))); p.goto(url); ready(p); p.evaluate(FOUNDATIONS_SEED); p.evaluate(SEED, [cid, g]); flows += 1; seen = []
                    while True:
                        try: p.wait_for_function("document.querySelector('#stage .done')||document.querySelector('[data-ch]')||document.querySelector('#cin:not(:disabled)')", timeout=20000)
                        except Exception: fails.append(f"{vw} {g} {cid}: stuck, asked {seen}: " + str(p.evaluate("()=>[!!CV,CV?.i,CV?.lines?.[CV?.i]?.id,document.querySelector('#sheet').hidden,document.body.innerText.slice(0,200)]"))); break
                        if p.locator('#stage .done').count(): break
                        if p.locator('[data-ch]').count(): p.locator('[data-ch="0"]').click(); p.wait_for_timeout(200); continue
                        p.wait_for_function("document.querySelector('#cin:not(:disabled)')&&CV.lines[CV.i]?.kind==='m'&&document.querySelector('#btn-check').textContent==='Check'", timeout=15000)
                        p.wait_for_timeout(160); l = p.evaluate('({id:CV.lines[CV.i].id,lt:CV.lines[CV.i].lt,en:CV.lines[CV.i].en})'); s = p.evaluate(VIEW); turns += 1; seen.append(l['id']); tag = f"{vw} {g} {l['id']}"
                        if not s['img'] or s['iv'] < .9: fails.append(f'{tag}: picture {s["img"]!r} {s["iv"]:.0%} in view')
                        if not s['cap'].strip() or s['cv'] < .95: fails.append(f'{tag}: caption {s["cv"]:.0%} in view')
                        if s['box'] < .95: fails.append(f'{tag}: box {s["box"]:.0%} in view')
                        # when the learner speaks first (a new scene, or two replies running) there is no message to answer
                        opens = p.evaluate("CV.lines[CV.i-1]?.kind!=='p'") or p.evaluate("()=>{const m=[...document.querySelectorAll('#msgs>*')],d=m.map(e=>e.classList.contains('divider')).lastIndexOf(true);return d>=0&&!m.slice(d).some(e=>e.matches('.msg.them')||e.querySelector('.msg.them,.bub'))}")
                        if s['them'] < .95 and not opens: (fails.append(f'{tag}: their message {s["them"]:.0%} in view') if s['them'] < .6 else low.append([tag, round(s['them'], 2)]))
                        if s['wide']: fails.append(f'{tag}: wider than the screen')
                        if l['lt'] in p.locator('#turn').inner_text() or l['lt'] in s['cap']: fails.append(f'{tag}: the line is shown before the attempt')
                        old = p.evaluate('CV.i'); p.locator('#cin').fill(l['lt']); p.locator('#btn-check').click()
                        try: p.wait_for_function('o=>CV.i>o||document.querySelector("#stage .done")', arg=old, timeout=15000)
                        except Exception: fails.append(f'{tag}: the full line does not count'); break
                    want = p.evaluate("id=>CONV_BY[id].lines.filter(l=>l.kind==='m').map(l=>l.id)", cid)
                    if [x for x in want if x not in seen]: fails.append(f'{vw} {g} {cid}: replies never asked {[x for x in want if x not in seen]}')
                    p.context.close(); p = q
                if vw == 320:
                    for lid, lt in p.evaluate("id=>CONV_BY[id].all.filter(l=>l.kind==='m').map(l=>[l.id,l.lt])", cid):
                        part = re.split(r'(?<=[.!?])\s+', lt)
                        if len(part) < 2 or len(part[0].split()) < 2: continue
                        p.evaluate(SETUP, dict(owner=cid, id=lid, g='f')); p.locator('#cin').fill(part[0]); p.locator('#btn-check').click(); p.wait_for_timeout(200); partials += 1
                        if p.locator('#cin.right').count(): fails.append(f'{lid}: only {part[0]!r} counts')
                        p.evaluate('stopConv()')
            if errs: fails.append(f'{vw} errors {errs[:2]}')
        b.close()
    srv.shutdown()
    for f in fails[:40]: print('FAIL', f)
    print('messages partly cut', low[:12]); print(json.dumps(dict(passed=not fails, conversations=len(ids), flows=flows, turns=turns, partials_refused=partials, fails=len(fails)))); sys.exit(1 if fails else 0)
if __name__ == '__main__': main()
