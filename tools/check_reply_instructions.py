"""3.220 every conversation reply without a picture caption shows its own instruction ("Ask her to say it one more time"),
visible at 320x568 and 390x844, never only "What do you say?"."""
import sys,http.server,threading,json
from functools import partial
from pathlib import Path
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'tools'))
from check_moving_shopping_context import Quiet, ready, FOUNDATIONS_SEED, SETUP
from playwright.sync_api import sync_playwright
sys.stdout.reconfigure(encoding='utf-8');fails=0
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(R)));threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as w:
    b=w.chromium.launch(channel='chrome',headless=True)
    for vw,vh in [(320,568),(390,844)]:
        p=b.new_context(service_workers='block',viewport={'width':vw,'height':vh}).new_page();p.goto(f'http://127.0.0.1:{srv.server_port}/?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
        ids=p.evaluate("()=>CONVS.filter(c=>c.live&&c.id!=='cv0'&&c.id!=='cv1').flatMap(c=>c.all.filter(l=>l.kind==='m'&&!c.live.replyBeats?.[l.id]).map(l=>[c.id,l.id,l.hintLv||l.hint]))")
        bad={};n=0
        for o,l,h in ids:
            p.evaluate(SETUP,dict(owner=o,id=l,g='m'))
            if not p.locator('#cin').count(): continue
            n+=1;vis=p.evaluate("""()=>{const e=document.querySelector('#turn .hint.big');if(!e)return [false,''];const r=e.getBoundingClientRect();return [r.height>10&&r.width>40&&getComputedStyle(e).clipPath==='none',e.innerText]}""")
            if not vis[0] or vis[1].strip() in('','What do you say?'): bad.setdefault(o,[]).append([l,vis,h])
            p.evaluate('stopConv()')
        fails+=sum(map(len,bad.values()));print(vw,n,'turns; instruction not visible:',{k:len(v) for k,v in bad.items()});print([v[0] for v in bad.values()][:4])
    b.close()

sys.exit(1 if fails else 0)
