"""Read full next-in-path source and personalized roles before proposing new cues."""
import hashlib,http.server,json,re,sys,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_moving_shopping_context import ROOT,Quiet,ready

def main():
 release=re.search(r"APP_RELEASE='([^']+)'",(ROOT/'index.html').read_text(encoding='utf8')).group(1)
 files=['index.html','lang/lt.js','course-path.js','lithuanian-dialogue-context.js','lithuanian-dialogue-audio.js']
 hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
 s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start()
 try:
  with sync_playwright() as w:
   b=w.chromium.launch(channel='chrome',headless=True);c=b.new_context(service_workers='block');p=c.new_page();p.goto(f'http://127.0.0.1:{s.server_port}/?lang=lt');ready(p)
   given=sys.argv[1:];assert all(re.fullmatch(r'cv\d+',i) for i in given)
   data=p.evaluate("""given=>{const ids=given.length?given:PATH.filter(id=>CONV_BY[id]&&!CONV_BY[id].live).slice(0,3);return {ids,scenes:ids.map(id=>{const c=CONV_BY[id];return {id,title:c.title,scene:c.scene,pathIndex:PATH.indexOf(id),cast:c.cast.map(w=>({...w,actualVoice:castVoice(w)})),all:c.all.map(l=>({id:l.id,kind:l.kind,lt:l.lt0||l.lt,en:l.en0||l.en,hint:l.hint,text:l.text,speaker:l.kind==='p'?c.cast[l.who]?.name:null,voice:l.kind==='p'?castVoice(c.cast[l.who]):null,options:l.opts?.map(o=>({id:o.line.id,lt:o.line.lt0||o.line.lt,en:o.line.en0||o.line.en,then:o.then.map(t=>t.id)}))}))};})};}""",given)
   data['profiles']=[]
   for g in ['m','f']:
    data['profiles'].append(p.evaluate("a=>{S.me={g:a.g,name:'Ava',from:'ca',job:'teacher'};personalise();return {g:a.g,lines:a.ids.flatMap(id=>CONV_BY[id].all.filter(l=>l.kind==='m'||l.kind==='p').map(l=>({id:l.id,lt:l.lt,en:l.en,audio:l.au||l.id})))}}",dict(g=g,ids=data['ids'])))
   c.close();b.close()
 finally:s.shutdown()
 assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
 data.update(status='SOURCE_BASELINE_ONLY',release=release,sources_sha256=hashes,limits=['Full runtime/source inventory and two saved-profile variants, not app/art/native/acoustic approval.','No production bindings, new target translations or grading changes.'])
 stem='context-source-'+'-'.join(given)+'-' if given else 'next-context-source-'
 out=ROOT/('output/'+stem+release+'.json');assert not out.exists();out.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps(dict(ids=data['ids'],path=str(out.relative_to(ROOT))),ensure_ascii=False))

if __name__=='__main__':main()
