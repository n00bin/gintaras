"""Regression checks for draft conflicts and conservative practice-record recovery."""
import http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,OUT,Quiet,CURRENT,answer
from check_reference_navigation import ready,protected
from curriculum_fixtures import FOUNDATIONS_SEED

def main():
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)))
    threading.Thread(target=server.serve_forever,daemon=True).start()
    try:
      with sync_playwright() as w:
        browser=w.chromium.launch(channel='chrome',headless=True)
        c=browser.new_context(service_workers='block');p=c.new_page();errors=[]
        p.on('pageerror',lambda e:errors.append(str(e)))
        url=f'http://127.0.0.1:{server.server_port}/?lang=lt'
        p.goto(url);ready(p);p.wait_for_function('window.WordamiPatternApplication')
        p.evaluate(FOUNDATIONS_SEED);baseline=protected(p)
        p.evaluate("WordamiPatternApplication.openUnit('u60')");d=p.locator('#a1-practice')
        d.get_by_role('button',name='Study the patterns and begin',exact=True).click()
        d.get_by_role('button',name='Try changed details',exact=True).click()
        # Seed prior results only to isolate recovery; not evidence of real listening.
        p.evaluate("""()=>{const k='wordami.pattern-application.v1.lt',data=JSON.parse(localStorage.getItem(k)),l=Object.values(data.units.u60.versions).find(l=>l.active),v=l.visits.find(v=>v.id===l.active);for(let i=0;i<4;i++){if(i>=2)WordamiActivities.record(v.attemptId,'t'+i,{type:'audio_complete'});WordamiActivities.record(v.attemptId,'t'+i,{type:'answer',correct:true,assisted:false});v.results['t'+i]=WordamiActivities.attempt(v.attemptId).tasks['t'+i];}v.step=4;localStorage.setItem(k,JSON.stringify(data));}""")
        p.reload();ready(p);p.evaluate("WordamiPatternApplication.openUnit('u60')")
        d.get_by_role('button',name='Continue practice',exact=True).click()
        cur=p.evaluate(CURRENT,'u60');old_id=cur['visit']['attemptId']
        d.get_by_role('textbox').fill('wrong response')
        d.get_by_role('button',name='Check response',exact=True).click()
        assert p.evaluate(CURRENT,'u60')['visit']['support']['t4']
        # Emulate the shared 200-attempt buffer pruning this older attempt.
        p.evaluate("""id=>{const k='wordami.activities.v1.lt',d=JSON.parse(localStorage.getItem(k));d.attempts=d.attempts.filter(a=>a.id!==id);localStorage.setItem(k,JSON.stringify(d));}""",old_id)
        p.reload();ready(p);p.evaluate("WordamiPatternApplication.openUnit('u60')")
        d.get_by_role('button',name='Continue practice',exact=True).click()
        recovered=p.evaluate(CURRENT,'u60')['visit']
        assert recovered['step']==4 and recovered['attemptId']!=old_id and recovered['recoveredAt']
        assert d.get_by_role('textbox').input_value()=='wrong response'
        a=p.evaluate('id=>WordamiActivities.attempt(id)',recovered['attemptId'])
        assert all(a['tasks']['t'+str(i)]['assisted'] for i in range(4))
        assert all(a['tasks']['t'+str(i)]['audioCompleted'] for i in (2,3))
        assert not a.get('completedAt')
        d.get_by_role('textbox').fill(answer(cur['spec']['scene'],cur['spec']))
        d.get_by_role('button',name='Check response',exact=True).click()
        a=p.evaluate('id=>WordamiActivities.attempt(id)',recovered['attemptId'])
        assert a['tasks']['t4']['correct'] and a['tasks']['t4']['assisted']
        d.get_by_role('button',name='Continue',exact=True).click()
        other=c.new_page();other.goto(url);ready(other);other.wait_for_function('window.WordamiPatternApplication')
        other.evaluate("WordamiPatternApplication.openUnit('u60')")
        od=other.locator('#a1-practice');od.get_by_role('button',name='Continue practice',exact=True).click()
        od.get_by_role('textbox').fill('Newer draft from another tab');other.wait_for_timeout(400)
        newer=other.evaluate("localStorage.getItem('wordami.pattern-application.v1.lt')")
        p.wait_for_timeout(100);d.get_by_role('textbox').fill('Stale draft must not overwrite');p.wait_for_timeout(400)
        d.get_by_role('button',name='Check response',exact=True).click()
        assert p.evaluate("localStorage.getItem('wordami.pattern-application.v1.lt')")==newer
        assert 'another tab' in d.inner_text()
        assert protected(p)==baseline and not errors,errors
        result={'passed':True,'missing_attempt_recovered_without_reset':True,'recovered_results_marked_assisted':True,'wrong_answer_support_survives_reload':True,'newer_tab_draft_preserved':True,'earned_course_data_unchanged':True,'page_errors':errors,'scope':'Synthetic prior-result fixture tests recovery only; no learning or listening claim.'}
        c.close();browser.close()
    finally:server.shutdown()
    (OUT/'recovery-verification.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8');print(json.dumps(result,indent=2))
if __name__=='__main__':main()
