"""Committed feedback is not another trial; helped practice is not perfect unaided accuracy."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_model_situation_checks import ready,SETUP,submit
MIX=SETUP.replace('openSheet();renderStep();',"if(arg.mixed){const other=ITEMS.find(i=>norm(i.lt)==='kava');S.items[other.id]={...base,fs:{...base.fs}};Q.queue.push({type:'mc_lt_en',item:other});Q.items.push(other);Q.total=2;Q.knownBefore=learned().length;}openSheet();renderStep();")
SNAP="""id=>({word:JSON.stringify(S.items[id]),counters:{correct:Q.correct,wrong:Q.wrongOnce,shownN:Q.shownN,recall:Q.recall||0,nearly:Q.nearly||0,ups:Q.ups||0},receipt:Q.queue[0].contextReceipt,meaningLog:localStorage.getItem('gintaras.contextual.v1.lt')})"""
def main():
    files=['index.html','sw.js','model-situation-checks.js'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files};out=ROOT/('output/model-checks-'+RELEASE);out.mkdir(parents=True,exist_ok=True);rows=[]
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{server.server_port}/?lang=lt'
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True)
        for mode in ['helped-gap','helped-wrong','mixed','idk','normal']:
            print('Checking',mode,flush=True);c=b.new_context(service_workers='block',viewport={'width':390,'height':844});p=c.new_page();p.goto(url);ready(p);id='u105b-1:3' if mode!='normal' else p.evaluate("ITEMS.find(i=>norm(i.lt)==='kava').id");p.evaluate(MIX,dict(id=id,type='mc_lt_en' if mode in ['idk','normal'] else 'type',mixed=mode=='mixed',question=0));initial=p.evaluate('id=>JSON.stringify(S.items[id])',id)
            if mode in ['helped-gap','helped-wrong','mixed']:
                p.locator('[data-context-guide]').evaluate('(n)=>n.open=true');p.wait_for_function('Q.queue[0].helped');word=p.evaluate('Q.queue[0].word');p.locator('#ans').fill('zzzzzz' if mode=='helped-wrong' else word);submit(p)
            elif mode=='idk':p.locator('#btn-idk').click()
            else:p.locator('#stage .opt[data-ok="1"]').click();submit(p)
            if mode!='normal':
                before=p.evaluate(SNAP,id);assert before['word']==initial;p.reload();ready(p);p.evaluate('resumePlace()');after=p.evaluate(SNAP,id);assert before==after,(mode,before['counters'],after['counters']);assert p.locator('#btn-check').inner_text()=='Continue'
            submit(p)
            if mode=='mixed':p.locator('#stage .opt[data-ok="1"]').click();submit(p);submit(p)
            p.locator('#stage .done').wait_for();text=p.locator('#stage .done').inner_text();tile=p.locator('#stage .done .tile').first.inner_text();heads=p.locator('#stage .done .win b').all_text_contents()
            if mode in ['helped-gap','helped-wrong','mixed']:
                assert not any(h.startswith(('Perfect ','Flawless','Almost Flawless')) for h in heads),(mode,heads)
                assert 'Assisted contextual practice' in text and 'practised with help' in text
                assert (('100%' in tile and 'unaided accuracy' in tile.lower()) if mode=='mixed' else ('%' not in tile and 'assisted practice' in tile.lower())),(mode,tile)
                assert p.evaluate('S.perfects||0')==0 and p.evaluate('id=>JSON.stringify(S.items[id])',id)==initial
            elif mode=='idk':assert '0%' in tile and 'forgot ' not in text and 'They come back tomorrow' not in text
            else:assert '100%' in tile and 'Perfect review' in text
            p.locator('#stage').screenshot(path=str(out/f'finish-{mode}.png'));rows.append(dict(mode=mode,passed=True,tile=tile));c.close()
        b.close()
    finally:server.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files};(out/'feedback-integrity.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,cases=rows,limits=['Source-known fixture responses; counters/labels/storage verification, not human proficiency.']),indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,cases=len(rows))))
if __name__=='__main__':main()
