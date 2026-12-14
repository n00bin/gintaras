"""Read-only census for triaging multi-sentence cards, not an automatic content rewrite."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_quick_chat_help_resume import ready

def main():
    files=['index.html','lang/lt.js','learning-design.js'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start()
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True);c=b.new_context(service_workers='block');p=c.new_page();p.goto(f'http://127.0.0.1:{server.server_port}/?lang=lt');ready(p)
        rows=p.evaluate("""()=>ITEMS.filter(i=>!contextualPassage(i)).map(i=>({id:i.id,lt:i.lt,en:i.en,words:ltWords(i.lt).length,sentences:(i.lt.match(/[^.!?]+[.!?]+/g)||[]).length})).filter(i=>i.words>=7&&i.sentences>=2).sort((a,b)=>b.words-a.words)""");b.close()
    finally:server.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
    out=ROOT/('output/recall-scope-'+RELEASE);out.mkdir(parents=True,exist_ok=True);(out/'triage.json').write_text(json.dumps(dict(release=RELEASE,sources_sha256=hashes,candidates=rows,limits=['Mechanical candidates only: multiple sentences can be a coherent functional reply. Native/contextual review must distinguish useful phrases from memorising a whole passage.','Read-only audit; no scheduler, progress, CEFR or language content changes.']),ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps(dict(candidates=len(rows),sample=rows[:12]),ensure_ascii=False))
if __name__=='__main__':main()
