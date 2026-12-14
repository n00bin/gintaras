"""Print exact source and existing live cues for the next uncovered PATH conversations."""
import http.server,json,threading
import argparse
from pathlib import Path
from playwright.sync_api import sync_playwright
from check_moving_shopping_context import ROOT,Quiet,ready

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--ids',nargs='+',default=['cv7','cv6'])
parser.add_argument('--output',default='output/next-path-lithuanian-source.json')
args=parser.parse_args()

class Handler(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),lambda *a,**kw:Handler(*a,directory=str(ROOT),**kw))
threading.Thread(target=srv.serve_forever,daemon=True).start()
try:
 with sync_playwright() as w:
  b=w.chromium.launch(channel='chrome',headless=True);p=b.new_page();p.goto(f'http://127.0.0.1:{srv.server_port}/?lang=lt');ready(p)
  data=p.evaluate("ids=>ids.map(id=>{const c=CONV_BY[id];return c&&{id,title:c.title,scene:c.scene,cast:c.cast,lines:c.all.map(l=>({id:l.id,kind:l.kind,lt:l.lt,en:l.en,hint:l.hint,choices:l.options?.map(o=>({lt:o.lt,en:o.en}))})),live:c.live||null}})",args.ids)
  out=ROOT/args.output;out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
  print(json.dumps({'saved':str(out.relative_to(ROOT)),'scenes':len(data),'line_counts':[len(x['lines']) for x in data]},ensure_ascii=False))
  b.close()
finally:srv.shutdown();srv.server_close()
