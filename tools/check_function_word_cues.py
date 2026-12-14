"""Three abstract-word examples: teach before native cues, sticky help, recall and offline."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_quick_chat_help_resume import ready
from check_contextual_passages import INSTALL,submit
from check_speech_answers import FAKE_SR
IDS=['u35a-2:1','u35c-1:2','u42b-2:3']
SETUP=INSTALL.replace("arg.guided?{mode:'aloud',notNow:null}:{notNow:today()}","{mode:'mic',notNow:null}")

def install(p,id,kind='type',known=True):
    p.evaluate('S.items={};save()')
    p.evaluate(SETUP,dict(id=id,type=kind))
    p.evaluate("arg=>{if(arg.known)for(const id of WordamiFunctionWordCues.get(arg.id).sources)S.items[id]={seen:true,intro:1,lvl:3};Q.queue[Q.idx].type=arg.kind;save();renderStep();}",dict(id=id,known=known,kind=kind))
    return p.evaluate('id=>({word:JSON.stringify(S.items[id]),lt:BYID[id].lt,en:BYID[id].en,ex:Q.queue[Q.idx]})',id)

def main():
    files=['index.html','sw.js','function-word-cues.js','lang/lt.js','lang/es.js'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files};rows=[]
    out=ROOT/('output/function-words-'+RELEASE);out.mkdir(parents=True,exist_ok=True)
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start()
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True);c=b.new_context(viewport={'width':320,'height':568});c.add_init_script(FAKE_SR);p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.goto(f'http://127.0.0.1:{s.server_port}/?lang=lt');ready(p)
        for id in IDS:
            print('Checking function word '+id,flush=True)
            new=install(p,id,'intro',False)
            assert p.locator('.function-cue').count()==1 and new['lt'] in p.locator('.function-frame').inner_text()
            assert p.locator('.function-before').inner_text()
            p.locator('#sheet').screenshot(path=str(out/(id.replace(':','-')+'-intro.png')))
            unknown=install(p,id,known=False)
            assert not unknown['ex']['functionReady'] and p.locator('.function-frame').count()==0
            assert unknown['en'] in p.locator('#stage').inner_text()
            native=install(p,id)
            assert native['ex']['functionReady'] and p.locator('.function-gap').inner_text()=='____'
            assert native['en'] not in p.locator('#stage').inner_text()
            assert p.evaluate("document.querySelector('#stage').scrollWidth<=document.querySelector('#stage').clientWidth+1")
            p.locator('#sheet').screenshot(path=str(out/(id.replace(':','-')+'-recall.png')))
            p.locator('#ans').fill(native['lt']);submit(p)
            assert p.evaluate('id=>S.items[id].lvl',id)==4 and p.evaluate('Q.recall')==1
            rows.append(dict(id=id,case='intro-unknown-native-typed',passed=True))
            helped=install(p,id);p.locator('[data-function-hint]').click()
            assert p.evaluate('savedPlace().queue[0].helped')
            p.reload();ready(p);p.evaluate('resumePlace()')
            assert p.locator('[data-function-answer]').is_visible()
            p.locator('#ans').fill(helped['lt']);submit(p)
            assert helped['word']==p.evaluate('id=>JSON.stringify(S.items[id])',id)
            receipt=p.evaluate('({r:Q.queue[0].contextReceipt,c:Q.correct,n:Q.shownN})')
            p.reload();ready(p);p.evaluate('resumePlace()')
            assert receipt==p.evaluate('({r:Q.queue[0].contextReceipt,c:Q.correct,n:Q.shownN})')
            assert helped['word']==p.evaluate('id=>JSON.stringify(S.items[id])',id)
            rows.append(dict(id=id,case='help-and-receipt-reload',passed=True))
            spoken=install(p,id,'speak');assert p.locator('.function-gap').count()==1 and p.locator('#sayans').is_hidden()
            assert spoken['en'] not in p.locator('#stage').inner_text()
            p.locator('#mic').click();p.evaluate("t=>testRecognizer.onresult({results:[[{transcript:t}]]})",spoken['lt'])
            assert p.evaluate('Q.recall')==1 and p.evaluate('id=>S.items[id].lvl',id)==4
            rows.append(dict(id=id,case='native-spoken-recall',passed=True))
            spoken=install(p,id,'speak');p.locator('#saymeaning').click()
            p.reload();ready(p);p.evaluate('resumePlace()');assert p.locator('#saymeaning-text').is_visible()
            p.locator('#mic').click();p.evaluate("t=>testRecognizer.onresult({results:[[{transcript:t}]]})",spoken['lt'])
            after=p.evaluate('id=>structuredClone(S.items[id])',id);before=json.loads(spoken['word'])
            for key in ['lvl','ok','bad','fs','ivl','due','up','recD','recAt']:assert before.get(key)==after.get(key),(id,key,before,after)
            assert not p.evaluate('Q.recall||0')
            rows.append(dict(id=id,case='saved-spoken-meaning-help',passed=True))
            choice=install(p,id,'mc_en_lt')
            assert p.locator('.function-gap').count()==1,(choice,p.locator('#stage').inner_text())
            assert p.locator('[data-function-answer]').is_hidden() and p.locator('#stage .en:visible').count()==0
            p.locator('[data-function-hint]').click();p.locator('.opt[data-ok="1"]').click();submit(p)
            assert choice['word']==p.evaluate('id=>JSON.stringify(S.items[id])',id)
            rows.append(dict(id=id,case='native-choice-with-assisted-control',passed=True))
            for kind in ['listen','dictate']:
                install(p,id,kind)
                if p.evaluate('Q.queue[Q.idx].type')==kind:assert p.locator('.function-cue,.function-diagram').count()==0
            # A conversion made by the offline/listening fallback stays converted.
            assert p.evaluate("id=>{const item=BYID[id],e=WordamiFunctionWordCues.exercise({item,type:'dictate'}),f=WordamiFunctionWordCues.exercise({...e,type:'type'});return f.type==='type';}",id)
            rows.append(dict(id=id,case='listening-not-revealed-and-fallback',passed=True))
            p.evaluate("S.me={g:'m'};personalise()")
            male=p.evaluate('id=>WordamiFunctionWordCues.html(BYID[id],true)',id)
            p.evaluate("S.me={g:'f'};personalise()")
            assert male==p.evaluate('id=>WordamiFunctionWordCues.html(BYID[id],true)',id)
            rows.append(dict(id=id,case='gender-neutral-example',passed=True))
        for kind in ['type','speak']:
            native=install(p,IDS[1],kind)
            if kind=='type':p.locator('#ans').fill('jog');submit(p)
            else:p.locator('#mic').click();p.evaluate("testRecognizer.onresult({results:[[{transcript:'jog'}]]})")
            assert 'That fits the example' in p.locator('#foot').inner_text()
            assert native['word']==p.evaluate('id=>JSON.stringify(S.items[id])',IDS[1])
            assert not p.evaluate('Q.recall||0')
            assert p.evaluate('Q.queue[0].contextReceipt.variantNote')
            rows.append(dict(case='valid-complement-variant-'+kind,passed=True))
        p.wait_for_function('!!navigator.serviceWorker.controller',timeout=60000)
        cached=p.evaluate("async()=>{const r=await caches.match(new URL('function-word-cues.js',location.href));return r&&await r.text()}")
        assert cached and hashlib.sha256(cached.encode('utf8')).hexdigest()==hashes['function-word-cues.js']
        c.set_offline(True);p.reload();ready(p);native=install(p,IDS[0]);assert p.locator('.function-gap').count()==1
        p.locator('[data-function-hint]').click();p.locator('#ans').fill(native['lt']);submit(p)
        saved=p.evaluate('({r:Q.queue[0].contextReceipt,c:Q.correct,n:Q.shownN})');p.reload();ready(p);p.evaluate('resumePlace()')
        assert saved==p.evaluate('({r:Q.queue[0].contextReceipt,c:Q.correct,n:Q.shownN})')
        rows.append(dict(case='actual-offline-module-hint-result-reload',passed=True));assert not errors,errors;c.close()
        c=b.new_context(service_workers='block');p=c.new_page();p.goto(f'http://127.0.0.1:{s.server_port}/?lang=es');ready(p)
        assert p.evaluate('WordamiFunctionWordCues.get("u35a-2:1")===null')
        rows.append(dict(case='spanish-unaffected',passed=True));c.close();b.close()
    finally:s.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
    (out/'verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,cases=rows,page_errors=errors,limits=['Saved prerequisites and synthetic speech outputs; no human learning or native-language review.','Diagrams illustrate these examples; they are not universal word definitions.']),indent=2)+'\n',encoding='utf8')
    print(json.dumps(dict(passed=True,cases=len(rows))))

if __name__=='__main__':main()
