"""Collect short-phone layout findings before the final source matrix."""
import http.server,threading,json
from functools import partial
from playwright.sync_api import sync_playwright
from check_luggage_family_context import ROOT,Quiet,SETUP,ready,FOUNDATIONS_SEED,OUT
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start();findings=[]
try:
 with sync_playwright() as w:
  b=w.chromium.launch(channel='chrome',headless=True);p=b.new_page(viewport={'width':320,'height':568});p.goto(f'http://127.0.0.1:{s.server_port}/?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED);targets=p.evaluate("['cv24','cv25'].flatMap(owner=>CONV_BY[owner].all.filter(l=>['m','c'].includes(l.kind)).map(l=>({owner,id:l.id,kind:l.kind})))")
  for quick in [False,True]:
   for a in targets:
    if quick and a['kind']=='c':continue
    p.evaluate(SETUP,dict(**a,quick=quick));p.wait_for_function("document.querySelector('#cin')||document.querySelector('[data-ch]')");p.wait_for_timeout(100);panel=p.locator('#msgs .lv-beat').last;vis=panel.locator('.qc-role-visual') if panel.locator('.qc-role-visual').count() else panel.locator('.lv-pics img').last;box=vis.bounding_box();goal=p.locator('#lv-goals').bounding_box() if not quick else None;foot=p.locator('#btn-check').bounding_box();cap=panel.locator('.lv-essential').inner_text();bad=box['y']<(goal['y']+goal['height']-2 if goal else 0)
    if a['kind']=='c':bad=bad or any(x.bounding_box()['y']+x.bounding_box()['height']>foot['y']+1 for x in p.locator('[data-ch]').all())
    if bad:findings.append(dict(id=a['id'],quick=quick,picture=box,goals=goal,caption=cap));p.screenshot(path=str(OUT/f'layout-finding-{int(quick)}-{a["id"].replace(":","-")}.png'))
  b.close()
finally:s.shutdown()
(OUT/'layout-probe.json').write_text(json.dumps(dict(findings=findings),ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps(dict(findings=findings),ensure_ascii=False))
