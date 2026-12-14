"""First-try round results must survive retry/reload; legacy recovery never guesses them."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from curriculum_fixtures import FOUNDATIONS_SEED
from check_quick_chat_help_resume import ready
OUT=ROOT/('output/quick-round-'+RELEASE);OUT.mkdir(exist_ok=True,parents=True)
SETUP="""count=>{const now=Date.now(),memory=()=>({lvl:3,ok:7,bad:1,ivl:7,due:now-86400000,up:'2000-01-01',fs:{s:7,d:4,t:now-7*86400000,day:'2000-01-01'}});S.sound=false;S.autoNext=false;S.repliesSeeded=1;const ids=['cv0:9','cv0:3','cv0:6'].slice(0,count);S.replies=Object.fromEntries(ids.map(id=>[id,memory()]));for(const i of ITEMS)S.items[i.id]={...memory(),seen:true,intro:true,st:3,okD:'2000-01-01',okN:0};save();showView('practice');renderQuick();}"""
def turn(p):p.wait_for_function("CV?.quick&&!!document.querySelector('#cin')&&!document.querySelector('#cin').disabled")
def answer(p,wrong=False):
    p.locator('#cin').fill('nesąmonė' if wrong else p.evaluate('CV.card.me.lt'));p.locator('#btn-check').click()
def snapshot(p):return p.evaluate("({replies:structuredClone(S.replies),saved:qcSaved(),i:CV.i,graded:CV.graded,right:CV.right,again:[...CV.again],roundGraded:[...CV.roundGraded],practiceOnly:CV.practiceOnly,counter:document.querySelector('#lcount').textContent,text:document.querySelector('#stage').innerText})")
def main():
    hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in ['index.html','sw.js']};reports=[]
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start()
    try:
      with sync_playwright() as w:
        browser=w.chromium.launch(channel='chrome',headless=True)
        for mode in ['wrong-control','wrong-reload','help-control','help-reload','wrong-reload-wrong','three-with-miss','three-all-correct','legacy-practice','legacy-fresh-review','empty-completed-resume','malformed-score','malformed-duplicate','malformed-overlap','malformed-unknown']:
            print('Checking '+mode,flush=True)
            c=browser.new_context(service_workers='block',viewport={'width':390,'height':844});p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
            p.goto(f'http://127.0.0.1:{server.server_port}/?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED);p.evaluate(SETUP,3 if mode.startswith('three-') else 1)
            if mode.startswith(('legacy-','malformed-')):
                before=p.evaluate('JSON.stringify(S.replies)');p.evaluate("localStorage.setItem(QCKEY,JSON.stringify({at:Date.now(),any:false,done:2}))")
                if mode.startswith('malformed-'):
                    p.evaluate("""mode=>{const q=qcSaved();q.round={version:APP_VERSION>=220?2:1,pendingAttempts:{},gradedIds:[],again:[],up:[],graded:3,right:3};if(mode==='malformed-duplicate')Object.assign(q.round,{gradedIds:['cv0:9','cv0:9'],graded:2,right:2});if(mode==='malformed-overlap')Object.assign(q.round,{gradedIds:['cv0:9'],again:['cv0:9'],up:['cv0:9'],graded:1,right:1});if(mode==='malformed-unknown')Object.assign(q.round,{gradedIds:['missing-card'],graded:1,right:1});localStorage.setItem(QCKEY,JSON.stringify(q));}""",mode)
                p.reload();ready(p);turn(p)
                assert p.evaluate('CV.practiceOnly') and 'Practice' in p.locator('#lcount').inner_text()
                if mode=='legacy-fresh-review':
                    p.get_by_role('button',name='Start a fresh review',exact=True).click();turn(p);assert p.evaluate('!CV.practiceOnly&&CV.off===0')
                answer(p);p.locator('#stage .done').wait_for(state='visible')
                after=p.evaluate('JSON.stringify(S.replies)')
                if mode!='legacy-fresh-review':assert before==after and 'practice replies' in p.locator('#stage').inner_text().lower() and 'right first time' not in p.locator('#stage').inner_text().lower() and 'flawless' not in p.locator('#stage').inner_text().lower()
                else:assert before!=after and p.evaluate('S.replies["cv0:9"].lvl===4')
                reports.append({'mode':mode,'passed':True,'reply_records_unchanged':before==after});c.close();continue
            p.locator('#btn-qc').click();turn(p)
            if mode=='empty-completed-resume':
                answer(p);p.wait_for_function('CV.roundGraded.has("cv0:9")')
                pending=p.evaluate('qcSaved()');assert pending and pending['round']['gradedIds']==['cv0:9']
                p.reload();ready(p);p.wait_for_function('!qcSaved()');assert p.evaluate('S.replies["cv0:9"].lvl===4')
                reports.append({'mode':mode,'passed':True,'stale_session_cleared_without_regrading':True});c.close();continue
            if mode=='three-all-correct':
                answer(p);p.wait_for_function('CV.i===1');turn(p);p.reload();ready(p);turn(p)
                assert p.evaluate('CV.graded===1&&CV.right===1')
                answer(p);turn(p);answer(p)
                p.locator('#stage .done').wait_for(state='visible');assert p.evaluate('CV.graded===3&&CV.right===3') and 'Flawless' in p.locator('#stage').inner_text()
                reports.append({'mode':mode,'passed':True,'restored_score':'3/3','earned_flawless_retained':True});c.close();continue
            first=p.evaluate('CV.card.id')
            if mode.startswith('help'):p.locator('[data-prompt]').click()
            else:answer(p,True);p.wait_for_timeout(450)
            answer(p);p.wait_for_function('CV.i===1');turn(p)
            if mode=='three-with-miss':
                for _ in range(2):answer(p);p.wait_for_timeout(450);turn(p)
                assert p.evaluate('CV.card.id')==first
            before=snapshot(p);assert before['graded']==(3 if mode=='three-with-miss' else 1)
            if 'reload' in mode or mode=='three-with-miss':
                p.reload();ready(p);turn(p);restored=snapshot(p)
                assert restored['replies']==before['replies'] and restored['graded']==before['graded'] and restored['right']==before['right']
                assert 'again' in p.locator('#lcount').inner_text().lower()
            if mode.endswith('-wrong'):answer(p,True);p.wait_for_timeout(450)
            answer(p);p.locator('#stage .done').wait_for(state='visible');after=snapshot(p)
            assert after['replies']==before['replies'] and after['graded']==before['graded'] and after['right']==before['right'],{'mode':mode,'before':before,'after':after}
            assert 'Flawless' not in after['text'] and not errors,errors
            if mode=='three-with-miss':assert after['graded']==3 and after['right']==2 and '2/3' in after['text']
            p.screenshot(path=str(OUT/(mode+'.png')));reports.append({'mode':mode,'passed':True,'reply_records_unchanged_on_retry':True,'graded':after['graded'],'right':after['right'],'no_false_flawless':True});c.close()
        browser.close()
    finally:server.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in hashes}
    (OUT/'verification.json').write_text(json.dumps({'passed':True,'release':RELEASE,'cases':reports,'sources_sha256':hashes,'scope':'Actual Quick-chat controls and reload with complete overdue fixtures; word retrieval policy/formulas unchanged, no human efficacy claim.'},indent=2)+'\n',encoding='utf8')
    print(json.dumps({'passed':True,'cases':reports},indent=2))
if __name__=='__main__':main()
