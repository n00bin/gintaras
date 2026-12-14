"""Isolate per-visit speaking credit with real Chrome capture/replay and synthetic prerequisites."""
import http.server,json,threading
from functools import partial
from pathlib import Path
from playwright.sync_api import sync_playwright
from check_reference_navigation import ready,protected
from curriculum_fixtures import FOUNDATIONS_SEED
from check_pattern_application import CURRENT,ROOT,OUT
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
SEED='''()=>{const k='wordami.pattern-application.v1.lt',d=JSON.parse(localStorage.getItem(k)),l=Object.values(d.units.u60.versions).find(l=>l.active),v=l.visits.find(v=>v.id===l.active);for(let i=0;i<7;i++){if(i===2||i===3)WordamiActivities.record(v.attemptId,'t'+i,{type:'audio_complete'});WordamiActivities.record(v.attemptId,'t'+i,{type:'answer',correct:true,assisted:true});}WordamiActivities.finish(v.attemptId);v.step=7;v.nonspokenCompletedAt=new Date().toISOString();v.fixture='Synthetic nonspoken prerequisite data, not human learning evidence';localStorage.setItem(k,JSON.stringify(d));}'''
def main():
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start()
    try:
      with sync_playwright() as w:
        browser=w.chromium.launch(channel='chrome',headless=True,args=['--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream']);c=browser.new_context(service_workers='block',permissions=['microphone'],viewport={'width':390,'height':844});p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
        p.goto(f'http://127.0.0.1:{server.server_port}/?lang=lt');ready(p);p.wait_for_function('window.WordamiPatternApplication');p.evaluate(FOUNDATIONS_SEED);p.evaluate('S.sound=true;save()');baseline=protected(p)
        p.evaluate("WordamiPatternApplication.openUnit('u60')");d=p.locator('#a1-practice');d.get_by_role('button',name='Study the patterns and begin',exact=True).click();d.get_by_role('button',name='Try changed details',exact=True).click();p.evaluate(SEED)
        p.reload();ready(p);p.evaluate("S.sound=true;WordamiPatternApplication.openUnit('u60')");d.get_by_role('button',name='Record the spoken reply',exact=True).click()
        visit=p.evaluate(CURRENT,'u60')['visit'];assert visit['speechAttemptId']
        assert p.evaluate('id=>WordamiActivities.attempt(id).activityId',visit['speechAttemptId'])=='pattern.u60-speaking'
        done=d.get_by_role('button',name='I compared my recording',exact=True);assert done.is_disabled()
        d.locator('#recb').click();p.wait_for_function('!!recNow');p.wait_for_timeout(1200);d.locator('#recb').click();d.locator('#mine').wait_for(state='visible')
        d.get_by_role('button',name='Hear course example',exact=True).click()
        p.wait_for_function("[...document.querySelectorAll('#a1-practice [role=status]')].some(n=>n.textContent.includes('Example finished'))")
        assert done.is_disabled()
        d.locator('#mine').click();p.wait_for_timeout(100)
        assert not p.evaluate('recAudio.ended') and done.is_disabled()
        p.wait_for_function('!!recAudio?.ended')
        try:p.wait_for_function("[...document.querySelectorAll('#a1-practice button')].some(b=>b.textContent==='I compared my recording'&&!b.disabled)",timeout=30000)
        except Exception:
          print(json.dumps({'dialog':d.inner_text(),'errors':errors,'recording':p.evaluate('({recNow,recUrl:!!recUrl,sound:S.sound})')},ensure_ascii=False));raise
        done.click()
        completed=p.evaluate("WordamiPatternApplication.progress('u60')");assert completed['completed']==1 and completed['pendingSpeaking']==0,completed
        speech=p.evaluate('id=>WordamiActivities.attempt(id)',visit['speechAttemptId']);assert speech['completedAt'] and speech['tasks']['say']['assisted']
        assert protected(p)==baseline
        d.screenshot(path=str(OUT/'recorded-practice-complete.png'))
        d.get_by_role('button',name='Practise with different details',exact=True).click();d.get_by_role('button',name='Try changed details',exact=True).click();p.evaluate(SEED);p.reload();ready(p);p.evaluate("S.sound=true;WordamiPatternApplication.openUnit('u60')")
        later=p.evaluate("WordamiPatternApplication.progress('u60')");assert later['completed']==1 and later['nonspoken']==2 and later['pendingSpeaking']==1,later
        assert p.evaluate("WordamiActivities.status('pattern.u60-speaking').finished")
        assert not p.evaluate(CURRENT,'u60')['visit'].get('spokenCompletedAt')
        assert protected(p)==baseline and not errors,errors
        result={'passed':True,'completed_visit':completed,'new_visit':later,'full_own_recording_replay_required':True,'historical_spoken_result_not_reused_for_new_visit':True,'old_course_data_unchanged':True,'page_errors':errors,'scope':'Synthetic nonspoken prerequisites; actual Chromium MediaRecorder, captured fake-microphone blob replay and real course MP3. Self-comparison practice only; no human speech accuracy or fluency evidence.'}
        c.close();browser.close()
    finally:server.shutdown()
    OUT.mkdir(exist_ok=True,parents=True);(OUT/'recording-verification.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8');print(json.dumps(result,indent=2))
if __name__=='__main__':main()
