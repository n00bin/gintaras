"""Freeze current literal/free-order and speech-token behavior before the meaning guard."""
import http.server,threading,json,hashlib,sys
from functools import partial
from playwright.sync_api import sync_playwright
from check_luggage_family_context import ROOT,OUT,Quiet,SETUP,ready,FOUNDATIONS_SEED
CASES=['Ne, jis mėlynas. Mano lagaminas juodas.','Ne, jis mėlynas. Mano juodas lagaminas.','Ne, jis mėlynas. Juodas mano lagaminas.','Mano lagaminas juodas. Ne, jis mėlynas.','Ne jis mėlynas mano lagaminas juodas','Ne, mėlynas jis. Mano lagaminas juodas.','Ne, jis juodas. Mano lagaminas mėlynas.','Ne, jis juodas. Mėlynas mano lagaminas.','Ne, jis juodas. Mano lagaminas mėlynsa.','Ne, jis mėlynsa. Mano lagaminas juodas.']
baseline='--baseline' in sys.argv
class CapturedMain(Quiet):
 def translate_path(self,path):
  if baseline and path.split('?')[0] in ['/','/index.html']:return str(OUT/'pre-referent-repair-index.html')
  return super().translate_path(path)
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(CapturedMain,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start()
try:
 with sync_playwright() as w:
  b=w.chromium.launch(channel='chrome',headless=True);p=b.new_page();p.goto(f'http://127.0.0.1:{s.server_port}/?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED);p.evaluate(SETUP,dict(owner='cv24',id='cv24:8'));p.locator('#cin').wait_for();rows=p.evaluate('texts=>texts.map(text=>({text,typed:judgeTyped(text,[BYID["cv24:8"].lt]),speech:matchScore(text,BYID["cv24:8"].lt)}))',CASES);b.close()
finally:s.shutdown()
source=OUT/'pre-referent-repair-index.html' if baseline else ROOT/'index.html';dest=OUT/('referent-order-baseline.json' if baseline else 'referent-order-current-probe.json')
dest.write_text(json.dumps(dict(index_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),cases=rows,limits=['Direct real judge/speech-token functions after UI setup; actual reversal-credit defect independently observed by both judges.','Baseline mode serves the captured pre-repair main page at the root URL with unchanged native/context files.']),ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps(rows,ensure_ascii=False))
