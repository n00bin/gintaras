"""Time-bound retrieval checks using explicit historical fixtures and real task UI/audio."""
import http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,CURRENT,answer
from check_reference_navigation import ready,protected
from curriculum_fixtures import FOUNDATIONS_SEED
OUT=ROOT/'output/pattern-application-3.144';OUT.mkdir(parents=True,exist_ok=True)
AGE="""hours=>{const k='wordami.pattern-application.v1.lt',d=JSON.parse(localStorage.getItem(k)),l=Object.values(d.units.u60.versions).find(l=>l.active),v=l.visits.find(v=>v.id===l.active);v.step=7;v.nonspokenCompletedAt=new Date(Date.now()-hours*3600000).toISOString();v.fixture='Historical completion timestamp for scheduling test only';localStorage.setItem(k,JSON.stringify(d));}"""
def main():
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start()
    try:
      with sync_playwright() as w:
        browser=w.chromium.launch(channel='chrome',headless=True)
        c=browser.new_context(service_workers='block',viewport={'width':390,'height':844})
        c.add_init_script('const NativeAudio=Audio;window.Audio=function(...a){const p=new NativeAudio(...a);p.playbackRate=4;return p;};window.Audio.prototype=NativeAudio.prototype;')
        p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
        p.goto(f'http://127.0.0.1:{server.server_port}/?lang=lt');ready(p);p.wait_for_function('window.WordamiPatternApplication');p.evaluate(FOUNDATIONS_SEED);baseline=protected(p)
        p.evaluate("WordamiPatternApplication.openUnit('u60')");d=p.locator('#a1-practice')
        d.get_by_role('button',name='Study the patterns and begin',exact=True).click()
        d.get_by_role('button',name='Try changed details',exact=True).click()
        for hours in (0,23.99):
            p.evaluate(AGE,hours);p.reload();ready(p);p.evaluate("WordamiPatternApplication.openUnit('u60')")
            assert not d.get_by_role('button',name='Try the later check',exact=True).count()
            assert not p.evaluate("WordamiPatternApplication.progress('u60').laterCheck.due")
        p.evaluate(AGE,25);p.reload();ready(p);p.evaluate("S.sound=true;WordamiPatternApplication.openUnit('u60')")
        previous=p.evaluate(CURRENT,'u60')['visit']
        assert p.evaluate("WordamiPatternApplication.progress('u60').laterCheck.due")
        d.get_by_role('button',name='Try the later check',exact=True).click()
        cur=p.evaluate(CURRENT,'u60');visit=cur['visit']
        assert visit['mode']=='later' and visit['studied'] and not d.locator('.pattern-models').count()
        assert set(t['source'] for t in visit['plan'] if t['kind']=='writing').isdisjoint(t['source'] for t in previous['plan'] if t['kind']=='writing')
        assert set(t['source'] for t in visit['plan'] if t['kind']=='reading')==set(t['source'] for t in previous['plan'] if t['kind']=='listening')
        for step in range(7):
            cur=p.evaluate(CURRENT,'u60');assert cur['visit']['step']==step
            spec=cur['spec']
            if step==1:
                # Reviewing exposes the entire model bank: all remaining results must be assisted.
                d.get_by_role('button',name='Review source examples',exact=True).click()
                assert d.locator('.pattern-models').count()
                assert all(p.evaluate(CURRENT,'u60')['visit']['support']['t'+str(i)] for i in range(1,7))
                d.get_by_role('button',name='Back to practice',exact=True).click()
            if cur['task']['kind']=='listening':
                assert d.locator('[data-pattern-choice]').first.is_disabled()
                d.locator('[data-pattern-play]').click();p.wait_for_function("document.querySelector('#a1-practice [role=status]')?.textContent.includes('Recording finished')")
            if cur['task']['kind']=='writing':
                if step==4:
                    d.get_by_role('textbox').fill('saved later response');p.wait_for_timeout(350)
                    p.reload();ready(p);p.evaluate("S.sound=true;WordamiPatternApplication.openUnit('u60')")
                    d.get_by_role('button',name='Continue practice',exact=True).click()
                    assert d.get_by_role('textbox').input_value()=='saved later response'
                    assert p.evaluate(CURRENT,'u60')['visit']['mode']=='later'
                d.get_by_role('textbox').fill(answer(spec['scene'],spec));d.get_by_role('button',name='Check response',exact=True).click()
            else:d.locator('[data-pattern-choice="'+spec['id']+'"]').click()
            result=p.evaluate('id=>WordamiActivities.attempt(id)',visit['attemptId'])['tasks']['t'+str(step)]
            assert result['correct'] and result['assisted']==(step>0),result
            d.get_by_role('button',name='Continue',exact=True).click()
        done=p.evaluate("WordamiPatternApplication.progress('u60')")
        assert done['nonspoken']==2 and done['pendingSpeaking']==2 and done['completed']==0 and not done['laterCheck']['due'],done
        assert not d.get_by_role('button',name='Try the later check',exact=True).count()
        assert protected(p)==baseline and not errors,errors
        d.screenshot(path=str(OUT/'later-check-complete-speaking-pending.png'))
        result={'passed':True,'not_available_before_24_hours':True,'starts_without_revealing_models':True,'new_details_and_swapped_input_roles':True,'real_tasks_completed':7,'real_recordings_played':2,'reviewing_models_marks_remaining_tasks_assisted':True,'draft_and_support_survive_reload':True,'next_later_check_waits_another_day':True,'pending_speaking_and_earned_course_data_preserved':True,'page_errors':errors,'scope':'Synthetic prerequisite and aged completion fixtures; real task UI and local MP3s. This verifies scheduling and evidence boundaries, not human retention or language accuracy.'}
        c.close();browser.close()
    finally:server.shutdown()
    (OUT/'later-verification.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8');print(json.dumps(result,indent=2))
if __name__=='__main__':main()
