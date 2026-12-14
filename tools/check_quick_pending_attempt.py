"""Incomplete misses survive refresh, with the same correction outcome as the real UI control."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from curriculum_fixtures import FOUNDATIONS_SEED
from check_quick_chat_help_resume import ready
OUT=ROOT/('output/quick-pending-'+RELEASE);OUT.mkdir(exist_ok=True,parents=True)
SETUP="""({stage,id})=>{const now=Date.now(),base=()=>({lvl:3,ok:7,bad:1,ivl:7,due:now-86400000,up:'2000-01-01',fs:{s:7,d:4,t:now-7*86400000,day:'2000-01-01'}});S.sound=false;S.autoNext=false;S.repliesSeeded=1;S.replies={[id]:{...base(),lvl:{type:3,pick:0,tap:1,fill:2}[stage]}};for(const i of ITEMS)S.items[i.id]={...base(),seen:true,intro:true,st:3,okD:'2000-01-01',okN:0};if(stage!=='type')for(const i of ITEMS)if(norm(i.lt0||i.lt).split(' ').includes('prašau')){S.items[i.id]={seen:false,intro:false,lvl:0,ok:0,bad:0,due:0};S.lessons[i.lesson.id]=0;}save();showView('practice');renderQuick();}"""
def turn(p):
    p.wait_for_function("CV?.quick&&!!document.querySelector('#cin,#cfill,[data-pick]')")
    p.wait_for_timeout(100)
def answer(p,wrong=False):
    stage=p.evaluate('CV.stage');text=p.evaluate('CV.card.me.lt')
    if stage=='type':p.locator('#cin').fill('nesąmonė' if wrong else text)
    elif stage=='pick':
        options=p.locator('[data-pick]');chosen=next(options.nth(k) for k in range(options.count()) if (options.nth(k).text_content().strip()!=text)==wrong)
        chosen.click();return
    elif stage=='tap':
        words=p.evaluate("CV.card.me.lt.replace(/[.,!?]/g,'').split(/\\s+/)")
        if wrong:
            chips=p.locator('#cbank .chip');next(chips.nth(k) for k in range(chips.count()) if chips.nth(k).text_content() not in words).click()
        else:
            for word in words:
                chips=p.locator('#cbank .chip')
                next(chips.nth(k) for k in range(chips.count()) if chips.nth(k).text_content()==word and chips.nth(k).is_enabled()).click()
    else:
        first=True
        for ti,word in enumerate(text.split()):
            nodes=p.locator('#cfill .fw').nth(ti).locator(':scope > *')
            for ci in range(nodes.count()):
                node=nodes.nth(ci)
                if node.evaluate('(n)=>n.tagName')=='INPUT':
                    node.fill('x' if wrong and first else word[ci]);first=False
    p.locator('#btn-check').click()
def snap(p,id):
    return p.evaluate("""id=>({reply:structuredClone(S.replies[id]),words:replyParts(CV.card.me.lt).map(p=>[p.item.id,structuredClone(S.items[p.item.id])]),mistakes:CV.mistakes,right:CV.right,graded:CV.graded,stage:CV.stage,practiceOnly:CV.practiceOnly,pending:qcSaved()?.round?.pendingAttempts?.[id]||null})""",id)
def main():
    hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in ['index.html','sw.js']};reports=[]
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start()
    try:
      with sync_playwright() as w:
        browser=w.chromium.launch(channel='chrome',headless=True)
        cases=[(stage,reload,'cv0:9') for stage in ['type','pick','tap','fill'] for reload in [False,True]]+[('type',True,'cv0:6'),('draft',True,'cv0:9')]
        for stage,reload,id in cases:
            print('Checking '+stage+(' reload' if reload else ' control')+' '+id,flush=True)
            c=browser.new_context(service_workers='block',viewport={'width':390,'height':844});p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
            p.goto(f'http://127.0.0.1:{server.server_port}/?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED);p.evaluate(SETUP,{'stage':'type' if stage=='draft' else stage,'id':id});p.locator('#btn-qc').click();turn(p)
            expected='type' if stage=='draft' else stage;assert p.evaluate('CV.stage')==expected
            before=snap(p,id)
            if stage=='draft':p.locator('#cin').fill('An unfinished reply');assert p.evaluate('qcSaved().round.pendingAttempts[CV.card.id].tries===0')
            else:
                answer(p,True);p.wait_for_timeout(150);miss=snap(p,id)
                assert miss['reply']==before['reply'] and miss['graded']==0 and miss['mistakes']==1 and miss['pending']['tries']==1
                assert p.evaluate('qcSaved().round.mistakes===1')
            if reload:
                p.reload();ready(p);turn(p);restored=snap(p,id)
                assert not restored['practiceOnly'] and restored['reply']==before['reply']
                assert restored['mistakes']==(0 if stage=='draft' else 1)
                assert restored['pending']['tries']==(0 if stage=='draft' else 1)
                if stage in ['type','draft']:assert p.locator('#cin').input_value()==('An unfinished reply' if stage=='draft' else 'nesąmonė')
                if id=='cv0:6':assert restored['pending']['slips']==[0,1]
            answer(p)
            try:p.wait_for_function('CV.graded===1')
            except Exception:
                print(json.dumps({'stage':stage,'reload':reload,'snapshot':snap(p,id),'status':p.locator('#cmsg').inner_text() if p.locator('#cmsg').count() else None,'input':p.locator('#cin').input_value() if p.locator('#cin').count() else None}));raise
            after=snap(p,id)
            if stage=='draft':assert after['right']==1 and after['reply']['lvl']==before['reply']['lvl']+1
            else:
                assert after['right']==0 and after['reply']['lvl']==max(0,before['reply']['lvl']-1) and after['reply']['bad']==before['reply']['bad']+1
                if stage=='type':
                    for (_,word_before),(_,word_after) in zip(before['words'],after['words']):
                        assert word_after['lvl']<=word_before['lvl'] and word_after['bad']==word_before['bad']+1
            assert after['pending'] is None and not errors,errors
            reports.append({'stage':stage,'reload':reload,'reply':id,'passed':True,'right':after['right'],'level_before':before['reply']['lvl'],'level_after':after['reply']['lvl'],'scope':'Complete overdue typed word/reply control' if stage in ['type','draft'] else 'Explicit stage fixture with the learner own word not yet introduced; verifies real choice/tile/letter UI error persistence, not learning gains.'})
            c.close()
        browser.close()
    finally:server.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in hashes}
    (OUT/'verification.json').write_text(json.dumps({'passed':True,'release':RELEASE,'cases':reports,'sources_sha256':hashes,'limits':['Synthetic prerequisite/stage fixtures; real submission and automatic reload.','Typed drafts are restored; tile/letter masks may be reconstructed, with error/slip evidence retained.','Native accuracy, real learner retention and spontaneous language use are not established.']},indent=2)+'\n',encoding='utf8');print(json.dumps({'passed':True,'cases':len(reports)}))
if __name__=='__main__':main()
