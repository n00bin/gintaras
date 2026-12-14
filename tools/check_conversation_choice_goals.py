"""Choice selection is not completion; a completed selected reply survives resume."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_moving_shopping_context import ROOT,Quiet,SETUP,ready,FOUNDATIONS_SEED,SNAP
OUT=ROOT/'output/train-context-3.184';OUT.mkdir(parents=True,exist_ok=True)
GOAL="id=>{const g=CV.c.live.goals.find(g=>g[1]===id);return [...document.querySelectorAll('#lv-goals [title]')].find(s=>s.title===g[0]).classList.contains('got');}"
def main():
 files=['index.html','lithuanian-dialogue-context.js','lang/lt.js'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files};rows=[]
 s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start()
 try:
  with sync_playwright() as w:
   b=w.chromium.launch(channel='chrome',headless=True);c=b.new_context(service_workers='block');p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.goto(f'http://127.0.0.1:{s.server_port}/?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
   targets=p.evaluate("CONVS.flatMap(c=>(c.live?.goals||[]).filter(g=>c.all.some(l=>l.id===g[1]&&l.kind==='c')).map(g=>({owner:c.id,id:g[1],n:c.all.find(l=>l.id===g[1]).opts.length})))")
   assert len(targets)==8,targets
   for target in targets:
    for branch in range(target['n']):
     p.evaluate(SETUP,target);p.locator('[data-ch]').first.wait_for();before=p.evaluate(SNAP);profile=p.evaluate('JSON.stringify(S.me)');assert not p.evaluate(GOAL,target['id'])
     p.locator(f'[data-ch="{branch}"]').click();p.locator('#cin').wait_for();assert not p.evaluate(GOAL,target['id']) and p.evaluate(SNAP)==before
     current=p.evaluate('CV.i');p.locator('#cin').fill(p.evaluate('CV.lines[CV.i].lt'));p.locator('#btn-check').click();p.wait_for_function("i=>CV.i>i&&(document.querySelector('#cin:not([disabled])')||document.querySelector('[data-ch]'))",arg=current)
     assert p.evaluate(GOAL,target['id']);after=p.evaluate(SNAP);p.evaluate('lvGoals();lvGoals()');assert p.evaluate(SNAP)==after and p.evaluate('JSON.stringify(S.me)')==profile
     p.reload();ready(p);p.evaluate('owner=>startConv(owner,"text",null,cvSaved())',target['owner']);p.wait_for_function("document.querySelector('#cin')||document.querySelector('[data-ch]')");assert p.evaluate(GOAL,target['id']) and p.evaluate(SNAP)==after
     rows.append(dict(case='all-authored-choice-branches-unanswered-vs-complete-and-genuine-resume',owner=target['owner'],id=target['id'],branch=branch,passed=True))
   # Historic paths and absent/future line indices cannot confer displayed completion.
   p.evaluate(SETUP,dict(owner='cv24',id='cv24:5'));p.locator('[data-ch]').first.wait_for();p.evaluate("S.convs.cv24.paths=['cv24:5o0','cv24:5o1'];lvGoals()");assert not p.evaluate(GOAL,'cv24:5');rows.append(dict(case='historic-tried-paths-never-complete-current-choice',passed=True))
   assert not errors,errors;c.close();b.close()
 finally:s.shutdown()
 assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
 (OUT/'choice-goals-verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,cases=rows,limits=['Displayed scene milestone inference only; no new course completion, memory or CEFR award.','All currently authored eight choice-goal targets and their branches; no nested choice exists in this source, so future nested authoring requires separate review.']),ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,cases=len(rows))))
if __name__=='__main__':main()
