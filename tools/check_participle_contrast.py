"""Reject solving participle reception from the noun alone, including old saved plans."""
import http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,OUT,Quiet,CURRENT
from check_reference_navigation import ready,protected
from curriculum_fixtures import FOUNDATIONS_SEED
def main():
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start()
    try:
      with sync_playwright() as w:
        browser=w.chromium.launch(channel='chrome',headless=True);c=browser.new_context(service_workers='block');p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
        p.goto(f'http://127.0.0.1:{server.server_port}/?lang=lt');ready(p);p.wait_for_function('window.WordamiPatternApplication');p.evaluate(FOUNDATIONS_SEED);baseline=protected(p)
        p.evaluate("WordamiPatternApplication.openUnit('u96')");d=p.locator('#a1-practice');d.get_by_role('button',name='Study the patterns and begin',exact=True).click();d.get_by_role('button',name='Try changed details',exact=True).click()
        original=p.evaluate(CURRENT,'u96')['visit']
        assert len(original['plan'][0]['options'])==6
        # Emulate an actual earlier four-choice saved visit, keeping its IDs and definition.
        p.evaluate("""()=>{const k='wordami.pattern-application.v1.lt',d=JSON.parse(localStorage.getItem(k)),l=Object.values(d.units.u96.versions).find(l=>l.active),v=l.visits.find(v=>v.id===l.active);for(const t of v.plan)if(t.options)t.options=t.options.filter(id=>!id.startsWith('contrast-'));localStorage.setItem(k,JSON.stringify(d));}""")
        p.reload();ready(p);p.evaluate("WordamiPatternApplication.openUnit('u96')");d.get_by_role('button',name='Continue practice',exact=True).click()
        current=p.evaluate(CURRENT,'u96');assert current['visit']['id']==original['id'] and current['visit']['attemptId']==original['attemptId'] and current['visit']['step']==0
        for t in current['visit']['plan'][:4]:assert len(t['options'])==6
        assert d.locator('[data-pattern-choice]').count()==6
        labels=d.locator('[data-pattern-choice]').evaluate_all('(nodes)=>nodes.map(n=>n.getAttribute("aria-label"))')
        for noun in ['house','bridge','book']:
            assert noun+': finished result' in labels and noun+': in progress' in labels,labels
        # Same object, wrong state is now a genuine rejected choice.
        spec=current['spec'];opposite=next(n for n in labels if n.startswith(spec['scene']['object']+':') and n.endswith('in progress' if spec['scene']['finished'] else 'finished result'))
        d.get_by_role('button',name=opposite,exact=True).click()
        attempt=p.evaluate('id=>WordamiActivities.attempt(id)',original['attemptId'])
        assert attempt['tasks']['t0']['correct'] is False
        d.locator('[data-pattern-choice="'+spec['id']+'"]').click()
        attempt=p.evaluate('id=>WordamiActivities.attempt(id)',original['attemptId'])
        assert attempt['tasks']['t0']['correct'] and attempt['tasks']['t0']['assisted']
        assert protected(p)==baseline and not errors,errors
        result={'passed':True,'same_object_opposite_states':3,'six_choices_instead_of_four':True,'legacy_plan_upgraded_without_reset':True,'wrong_state_rejected':True,'help_after_wrong_state_remains_recorded':True,'protected_course_data_unchanged':True,'page_errors':errors}
        c.close();browser.close()
    finally:server.shutdown()
    (OUT/'participle-contrast-verification.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8');print(json.dumps(result,indent=2))
if __name__=='__main__':main()
