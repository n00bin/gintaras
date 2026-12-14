"""Word-readiness milestones retain their mechanics and history without claiming task performance."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_quick_chat_help_resume import ready
from check_contextual_passages import INSTALL,submit
OUT=ROOT/('output/readiness-'+RELEASE);OUT.mkdir(parents=True,exist_ok=True)
SEED="""arg=>{S.items={};S.cando={};S.lessons={};S.convs={};S.checks={};S.xp=0;S.sound=false;S.autoNext=false;const goal=CANDO[0],now=Date.now();for(const i of CAN_ITEMS[goal[0]])S.items[i.id]={seen:true,intro:1,lvl:arg.ready?4:3,ok:6,bad:0,st:3,due:now+86400000,up:'2000-01-01',fs:{s:20,d:4,t:now-8*86400000,day:'2000-01-01'}};if(arg.earned)S.cando[goal[0]]='2026-11-20';save();return {id:goal[0],goal:goal[2],last:CAN_ITEMS[goal[0]].at(-1).id,words:CAN_ITEMS[goal[0]].length};}"""
CORE="JSON.stringify({items:S.items,lessons:S.lessons,convs:S.convs,checks:S.checks,cando:S.cando,xp:S.xp,activities:WordamiActivities.summary()})"

def main():
    before=(ROOT/'output/reference-snapshot-3.163/index.html').read_text(encoding='utf8');after=(ROOT/'index.html').read_text(encoding='utf8')
    for start,end in [('const CAN_LVL=','let canAll=false;'),('const FW=','/* Every answer is logged'),('function grade(','/* Answers are saved')]:assert before[before.index(start):before.index(end)]==after[after.index(start):after.index(end)],start
    hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in ['index.html','sw.js','lang/lt.js','lang/es.js']};rows=[]
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{s.server_port}/'
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True)
        for lang in ['lt','es']:
          for mode in ['growing','ready','retained-lapse']:
            c=b.new_context(service_workers='block',viewport={'width':320,'height':568});p=c.new_page();p.goto(url+'?lang='+lang);ready(p)
            goal=p.evaluate(SEED,dict(ready=mode!='growing',earned=mode=='retained-lapse'))
            if mode=='retained-lapse':p.evaluate('id=>S.items[id].lvl=3',goal['last'])
            got=p.evaluate('checkCando().map(c=>c[0])');assert got==([goal['id']] if mode=='ready' else [])
            state=p.evaluate(CORE);p.evaluate("showView('practice');renderCando()")
            assert p.evaluate(CORE)==state,'Rendering changed words,goals,activities or rewards'
            card=p.locator('#can-card');text=card.inner_text();assert 'Vocabulary milestones' in text and 'Goal: I can '+goal['goal'] in text and 'does not assess your ability' in text
            assert 'Things I can do' not in text
            if mode=='growing':assert card.locator('li.got').count()==0
            else:assert card.locator('li.got').count()==1
            if mode=='retained-lapse':assert p.evaluate('id=>S.cando[id]',goal['id'])=='2026-11-20' and 'needs a refresh' in text
            assert p.evaluate('Object.keys(S.convs).length===0&&Object.keys(S.lessons).length===0&&Object.keys(S.checks).length===0&&S.xp===0')
            card.scroll_into_view_if_needed();card.screenshot(path=str(OUT/f'{lang}-{mode}.png'));rows.append(dict(lang=lang,mode=mode,words=goal['words'],passed=True));c.close()
        # A real one-card review should retain exactly the same milestone/reward outcome as the parent build.
        outcomes=[]
        for prefix in ['output/reference-snapshot-3.163/','']:
            c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+prefix+'?lang=lt');ready(p);goal=p.evaluate(SEED,dict(ready=True,earned=False))
            p.evaluate(INSTALL,dict(id=goal['last'],type='type'))
            p.locator('#ans').fill(p.evaluate('Q.queue[Q.idx].item.lt'));submit(p);submit(p)
            p.locator('#stage .done').wait_for();result=p.evaluate('({cando:S.cando,xp:S.xp,lessons:S.lessons,convs:S.convs,checks:S.checks})');outcomes.append(result)
            if not prefix:
                assert 'Vocabulary milestone' in p.locator('#stage').inner_text() and 'New in real life' not in p.locator('#stage').inner_text()
                p.locator('#stage').screenshot(path=str(OUT/'review-milestone-celebration.png'))
            c.close()
        assert outcomes[0]==outcomes[1],outcomes
        rows.append(dict(mode='actual-review-parent-comparison',same_rewards_dates_and_records=True,passed=True));b.close()
    finally:s.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in hashes}
    (OUT/'verification.json').write_text(json.dumps(dict(passed=True,release=RELEASE,sources_sha256=hashes,cases=rows,protected_milestone_and_srs_code_unchanged=True,limits=['Synthetic Strong/overdue fixtures and an actual typed review; no real-world task performance or learner efficacy claim.','No progress,goal,threshold or reward migration is introduced.']),indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,cases=len(rows))))

if __name__=='__main__':main()
