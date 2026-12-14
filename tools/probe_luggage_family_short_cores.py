"""Additional source-contiguous sister/daughter cores before metadata changes."""
import http.server,json,threading,hashlib
from functools import partial
from playwright.sync_api import sync_playwright
from check_moving_shopping_context import ROOT,Quiet,SETUP,ready,FOUNDATIONS_SEED
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start();rows=[]
files=['index.html','lithuanian-dialogue-context.js','lang/lt.js'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
try:
 with sync_playwright() as w:
  b=w.chromium.launch(channel='chrome',headless=True);p=b.new_page();p.goto(f'http://127.0.0.1:{s.server_port}/?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
  for id,text in [('cv25:10o1','Aš turiu seserį.'),('cv25:12o1','Aš turiu dukrą.'),('cv25:14','Labai mieli.')]:
   p.evaluate(SETUP,dict(owner='cv25',id=id));p.locator('#cin').wait_for();canonical=p.evaluate('CV.lines[CV.i].lt');assert p.evaluate('a=>norm(a.full).includes(norm(a.core))',dict(full=canonical,core=text));before=p.evaluate('JSON.stringify(S.items)');p.locator('#cin').fill(text);p.locator('#btn-check').click();p.wait_for_function('CV.played.length>0||CV.mistakes>0');accepted=p.evaluate('CV.played.length>0');assert not accepted and p.evaluate('JSON.stringify(S.items)')==before;rows.append(dict(id=id,canonical=canonical,candidate=text,accepted=accepted,passed=True))
  b.close()
finally:s.shutdown()
assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
(ROOT/'output/luggage-family-extra-short-baseline-3.181.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,cases=rows,limits=['Two source-contiguous candidate rejections; not approval of new app bindings or fluency.']),ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,cases=len(rows))))
