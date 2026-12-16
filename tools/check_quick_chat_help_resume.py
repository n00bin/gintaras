"""Resume regression with complete overdue memories and real Quick-chat controls."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from curriculum_fixtures import FOUNDATIONS_SEED
from check_teaching_pilot import frozen_source
OUT=ROOT/('output/quick-chat-help-'+RELEASE);OUT.mkdir(exist_ok=True,parents=True)
def ready(p):
    p.wait_for_function("window.gintarasReady&&(window.WordamiCoursePath||!['lt','es'].includes(LANG.code))");p.locator('#splash').wait_for(state='detached')
    p.evaluate("S.welcomed=true;S.toured=true;S.meAsked=1;S.signinAsked='qc-regression';document.querySelector('#welcome').hidden=true;")
SETUP="""ear=>{const now=Date.now();S.sound=ear;S.autoNext=false;S.repliesSeeded=1;S.replies={'cv0:9':{lvl:ear?4:3,ok:7,bad:1,ivl:7,due:now-86400000,up:'2000-01-01',fs:{s:7,d:4,t:now-7*86400000,day:'2000-01-01'}}};S.items['u1a-2:4']={seen:true,intro:true,lvl:3,ok:7,bad:1,st:3,ivl:7,due:now-86400000,up:'2000-01-01',okD:'2000-01-01',okN:0,fs:{s:7,d:4,t:now-7*86400000,day:'2000-01-01'}};save();showView('practice');renderQuick();return {word:structuredClone(S.items['u1a-2:4']),reply:structuredClone(S.replies['cv0:9'])};}"""
def turn(p):p.wait_for_function("CV?.quick&&CV.card?.id==='cv0:9'&&!!document.querySelector('#cin')");p.locator('#cin').wait_for(state='visible')
def snap(p):return p.evaluate("({word:structuredClone(S.items['u1a-2:4']),reply:structuredClone(S.replies['cv0:9']),quickSave:qcSaved(),support:CV?.support||{},peekedEar:CV?.peekedEar||false,graded:CV?.graded,off:CV?.off,practiceOnly:!!CV?.practiceOnly})")
def main():
    frozen_source();files=['index.html','lang/lt.js','lang/es.js'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files};cases=[]
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start()
    try:
      with sync_playwright() as w:
        browser=w.chromium.launch(channel='chrome',headless=True,args=['--autoplay-policy=no-user-gesture-required'])
        for mode in ['english-current','english-reload','answer-current','answer-reload','automatic-current','automatic-reload','unaided','ear-current','ear-reload','ear-unaided','legacy-resume']:
            print('Checking '+mode,flush=True)
            c=browser.new_context(service_workers='block',viewport={'width':390,'height':844});p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
            p.goto(f'http://127.0.0.1:{server.server_port}/?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED);ear=mode.startswith('ear-');before=p.evaluate(SETUP,ear)
            if mode=='legacy-resume':
                p.evaluate("localStorage.setItem(QCKEY,JSON.stringify({at:Date.now(),any:false,done:2}))");p.reload();ready(p);turn(p);assert p.evaluate('CV.off')==2
            else:p.locator('#btn-qc').click();turn(p)
            if mode.startswith('english-'):
                p.locator('[data-prompt]').click();assert p.locator('[data-pen]').is_visible();assert p.evaluate('qcSaved().support["cv0:9"].english')
            elif mode.startswith('answer-'):
                p.locator('#chelp').click();p.locator('#chelp').click();assert p.locator('#cshow').is_visible();assert p.evaluate('qcSaved().support["cv0:9"].answer')
            elif mode.startswith('automatic-'):
                for _ in range(2):p.locator('#cin').fill('nesąmonė');p.locator('#btn-check').click();p.wait_for_timeout(500)
                assert p.locator('#cshow').is_visible() and p.evaluate('qcSaved().support["cv0:9"].answer')
            elif mode in ['ear-current','ear-reload']:
                assert p.evaluate('CV.ear');p.locator('[data-ear]').click();assert p.locator('[data-ear] .earlt').is_visible();assert p.evaluate('qcSaved().transcripts["cv0:9"]&&CV.peekedEar')
            if mode.endswith('reload'):
                p.reload();ready(p);turn(p);restored=snap(p);assert restored['word']==before['word'] and restored['reply']==before['reply']
                if mode.startswith('english'):assert p.locator('[data-pen]').is_visible()
                elif mode.startswith(('answer','automatic')):assert p.locator('#cshow').is_visible()
                else:assert restored['peekedEar'] and p.locator('[data-ear] .earlt').is_visible()
            if p.locator('#cin').count():p.locator('#cin').fill('Prašau!')
            else:
                chars=p.locator('#cfill .fw').first.locator(':scope > *')
                for pos in range(chars.count()):
                    node=chars.nth(pos)
                    if node.evaluate('(n)=>n.tagName')=='INPUT':node.fill('Prašau!'[pos])
            p.locator('#btn-check').click();p.wait_for_function('CV?.played?.length>=1');after=snap(p)
            word_up=after['word']['lvl']>before['word']['lvl'] and after['word']['due']>before['word']['due'] and after['word']['fs']['t']>before['word']['fs']['t']
            reply_up=after['reply']['lvl']>before['reply']['lvl'] and after['reply']['due']>before['reply']['due'] and after['reply']['fs']['t']>before['reply']['fs']['t']
            if mode in ['unaided','ear-unaided']:assert word_up and reply_up
            elif mode=='legacy-resume':
                if p.evaluate('APP_VERSION>=220'):assert after['word']==before['word'] and not word_up
                else:assert word_up
                assert not reply_up and after['reply']==before['reply'] and after['practiceOnly']
            elif mode.startswith('ear-'):assert after['reply']==before['reply'] and not reply_up
            elif mode.startswith('automatic-') and p.evaluate('APP_VERSION>=220'):
                assert after['word']['lvl']==before['word']['lvl']-1 and after['word']['bad']==before['word']['bad']+1 and not reply_up
            else:assert after['word']==before['word'] and not reply_up, {'mode':mode,'before':before,'after':after}
            assert not errors,errors
            cases.append({'mode':mode,'word_advanced':word_up,'reply_advanced':reply_up,'word_before':before['word'],'word_after':after['word'],'reply_before':before['reply'],'reply_after':after['reply'],'scope':'Transcript exposure blocks the listening-dependent reply result; reading a partner message can still permit retrieval of the learner own written words.' if mode.startswith('ear-') else 'Existing assisted/failure scheduling policy retained; positive recall cannot be obtained by reload.'})
            c.close()
        browser.close()
    finally:server.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
    result={'passed':True,'release':RELEASE,'cases':cases,'sources_sha256':hashes,'limits':['Synthetic prerequisite/overdue-memory fixtures; actual UI and automatic reload/resume.','These controls test evidence and scheduling boundaries, not human listening comprehension or pronunciation.','Legacy sessions without recoverable round history continue as reply practice; legitimate own-word retrieval remains separate.']}
    (OUT/'verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps({'passed':True,'cases':len(cases),'outcomes':[{'mode':r['mode'],'word_advanced':r['word_advanced'],'reply_advanced':r['reply_advanced']} for r in cases]},indent=2))
if __name__=='__main__':main()
