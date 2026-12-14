"""Five source models: authored meaning questions, bounded recall and saved attempt integrity."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_quick_chat_help_resume import ready
from check_contextual_passages import INSTALL,submit
IDS=['u105b-1:1','u105b-1:2','u105b-1:3','u105d-1:2','u179f-1:1']
SETUP=INSTALL.replace("{type:arg.type||'type',item:it}","{type:arg.type||'type',item:it,modelQuestion:arg.question}")
def main():
    files=['index.html','sw.js','model-situation-checks.js','lang/lt.js','lang/es.js','learning-design.js'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files};out=ROOT/('output/model-checks-'+RELEASE);out.mkdir(parents=True,exist_ok=True);rows=[]
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{server.server_port}/?lang=lt'
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True)
        for id in IDS:
          for question in [0,1]:
            print('Checking',id,question,flush=True);c=b.new_context(service_workers='block',viewport={'width':390,'height':844});p=c.new_page();p.goto(url);ready(p);p.evaluate(SETUP,dict(id=id,type='mc_lt_en',question=question));before=p.evaluate('id=>JSON.stringify(S.items[id])',id);spec=p.evaluate('([id,q])=>WordamiModelChecks.get(id,q)',[id,question]);original=p.evaluate('id=>BYID[id].en',id)
            assert p.evaluate('Q.queue[0].method')=='contextual_meaning';assert p.locator('#stage [data-model-context]').count()==1 and spec['ask'] in p.locator('#stage').inner_text() and original not in p.locator('#stage').inner_text();assert set(p.locator('#stage .opt .ot>span').all_text_contents())==set(spec['choices'])
            p.locator('#stage .opt[data-ok="1"]').click();submit(p);assert before==p.evaluate('id=>JSON.stringify(S.items[id])',id);assert spec['why'] in p.locator('#foot').inner_text();rows.append(dict(id=id,question=question,meaning_practice_no_scheduling=True));c.close()
        c=b.new_context(service_workers='block');p=c.new_page();p.goto(url);ready(p);id=IDS[1];p.evaluate(SETUP,dict(id=id,type='mc_lt_en'));q=p.evaluate('Q.queue[0].modelQuestion');assert p.evaluate('savedPlace().queue[0].modelQuestion')==q
        p.locator('#stage .opt:not([data-ok])').first.click();submit(p);wrong=p.evaluate('({wrong:Q.wrongOnce,correct:Q.correct,saved:savedPlace().wrongOnce})');p.reload();ready(p);p.evaluate('resumePlace()');restored=p.evaluate('({wrong:Q.wrongOnce,correct:Q.correct,question:Q.queue[0].modelQuestion})');evidence={'sources_sha256':hashes,'before_reload':wrong,'after_reload':restored};baseline=out/'recovery-baseline.json'
        if not baseline.exists():baseline.write_text(json.dumps(evidence,indent=2)+'\n',encoding='utf8')
        assert restored['wrong'].get(id),'Reload erased the previous unsuccessful meaning check';assert restored['question']==q and p.locator('#btn-check').inner_text()=='Continue' and p.locator('#stage .opt').count()==0
        submit(p);p.wait_for_function('!Q||Q.idx>0');c.close()
        c=b.new_context(service_workers='block');p=c.new_page();p.goto(url);ready(p);p.evaluate(SETUP,dict(id=id,type='mc_lt_en',question=1));p.locator('#stage .opt[data-ok="1"]').click();submit(p);score=p.evaluate('Q.correct');p.reload();ready(p);p.evaluate('resumePlace()');assert p.evaluate('Q.correct')==score and p.locator('#btn-check').inner_text()=='Continue' and p.locator('#stage .opt').count()==0,'Accepted meaning result was replayed instead of restored';rows.append({'wrong_and_accepted_feedback_receipts_survive':True});c.close()
        c=b.new_context(service_workers='block');p=c.new_page();p.goto(url);ready(p)
        routes=p.evaluate("""ids=>{Q={mode:'review'};return ids.map(id=>{const item=BYID[id],out=['type','tiles','build','speak'].map(type=>contextualExercise({type,item}));return {id,bounded:out.every(e=>e.method==='contextual_gap'||e.method==='contextual_meaning'),unique:Array.from({length:40},()=>clozePick(item)).every(g=>g&&item.lt.split(' ').filter(w=>norm(w.replace(/[.,!?¿¡…–]/g,''))===norm(g.word)).length===1)};});}""",IDS);assert all(r['bounded'] and r['unique'] for r in routes);rows.append({'bounded_routes':routes});c.close()
        c=b.new_context(service_workers='block');p=c.new_page();p.goto(url.replace('lang=lt','lang=es'));ready(p);assert p.evaluate('ids=>ids.every(id=>!WordamiModelChecks.context(id)&&!WordamiModelChecks.count(id))',IDS);rows.append({'spanish_boundary':True});c.close();b.close()
    finally:server.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files};(out/'verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,checks=rows,limits=['Synthetic due memories and source-known answers; not human comprehension or writing evidence.','Meaning choices are practice only; completing one gap does not establish ability to produce a full explanation.']),ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,checks=len(rows))))
if __name__=='__main__':main()
