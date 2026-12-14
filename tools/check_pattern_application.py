"""Verify actual controlled practice, audio gates, saved visits and unchanged earned course data."""
import http.server,json,re,threading
from functools import partial
from pathlib import Path
from playwright.sync_api import sync_playwright
from check_reference_navigation import ready,protected
from curriculum_fixtures import FOUNDATIONS_SEED
ROOT=Path(__file__).resolve().parents[1];RELEASE=re.search(r"const APP_RELEASE='([^']+)'",(ROOT/'index.html').read_text(encoding='utf8')).group(1);OUT=ROOT/('output/pattern-application-'+RELEASE);OUT.mkdir(parents=True,exist_ok=True)
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
CURRENT="""id=>{const d=JSON.parse(localStorage.getItem('wordami.pattern-application.v1.lt')),u=WordamiPatternApplicationContent.units.find(u=>u.id===id),l=Object.values(d.units[id].versions).find(l=>l.active),v=l.visits.find(v=>v.id===l.active),p=v.plan[v.step];return {visit:v,task:p,spec:p?(p.kind==='writing'?u.produce:u.interpret).find(t=>t.id===p.source):null};}"""
def answer(scene,spec):
    kind=scene['kind']
    if kind=='call':return {'Petras':'Petrai','Jonas':'Jonai','tėtis':'Tėti'}[scene['person']]+(', žiūrėk!' if scene['action']=='look' else ', ateik čia!')
    if kind=='missing':return {'money':'Nėra pinigų.','time':'Neturiu laiko.','tea':'Nėra arbatos.'}[scene['object']]
    if kind=='place':return {'city':'Vaikai žaidžia mieste.','big-yard':'Vaikai žaidžia dideliame kieme.','live-city':'Gyvenu mieste.'}[scene['where']]
    if kind=='move':
        word=({'in':'įvažiuoti','out':'išvažiuoti','past':'pravažiuoti'} if scene['vehicle'] else {'in':'įeiti','out':'išeiti','past':'praeiti'})[scene['direction']]
        return word if spec['group']=='movement' else 'Noriu '+word+'.'
    return {('house',True):'Namas pastatytas',('house',False):'Statomas namas',('bridge',True):'Pastatytas tiltas',('bridge',False):'Statomas tiltas',('book',True):'Perskaityta knyga',('book',False):'Skaitoma knyga'}[(scene['object'],scene['finished'])]
def main():
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{server.server_port}/'
    reports=[]
    try:
      with sync_playwright() as w:
        browser=w.chromium.launch(channel='chrome',headless=True)
        c=browser.new_context(service_workers='block',viewport={'width':390,'height':844});c.add_init_script("const NativeAudio=window.Audio;window.Audio=function(...args){const a=new NativeAudio(...args);a.playbackRate=4;return a;};window.Audio.prototype=NativeAudio.prototype;")
        p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.goto(url+'?lang=lt');ready(p);p.wait_for_function('window.WordamiPatternApplication')
        assert not p.evaluate("!!localStorage.getItem('wordami.pattern-application.v1.lt')")
        p.evaluate("WordamiPatternApplication.openUnit('u60')");assert 'Finish this unit' in p.locator('#a1-practice').inner_text();assert p.evaluate("WordamiActivities.status('pattern.u60').attempts===0")
        p.get_by_role('button',name='Save & close',exact=True).click();p.evaluate(FOUNDATIONS_SEED);p.evaluate('S.sound=true;S.autoNext=false;save()');baseline=protected(p)
        for uid in ['u60','u63','u96']:
          p.evaluate('(id)=>WordamiPatternApplication.openUnit(id)',uid);d=p.locator('#a1-practice');d.get_by_role('button',name='Study the patterns and begin',exact=True).click()
          assert all(not x for x in d.locator('details').evaluate_all('(nodes)=>nodes.map(n=>n.open)'))
          d.get_by_role('button',name='Try changed details',exact=True).click();first_id=p.evaluate(CURRENT,uid)['visit']['id'];seen=[]
          for step in range(7):
            cur=p.evaluate(CURRENT,uid);assert cur['visit']['step']==step,cur
            t=cur['task'];spec=cur['spec']
            if t['kind']=='listening':
              assert d.locator('[data-pattern-choice]').first.is_disabled()
              d.locator('[data-pattern-play]').click();p.wait_for_function("document.querySelector('#a1-practice [role=status]')?.textContent.includes('Recording finished')",timeout=30000)
            if t['kind']!='writing':d.locator('[data-pattern-choice="'+spec['id']+'"]').click()
            else:
              if uid=='u60' and not seen:
                d.get_by_role('textbox').fill('A saved unfinished response');p.wait_for_timeout(300);p.reload();ready(p);p.wait_for_function('window.WordamiPatternApplication');p.evaluate('S.sound=true;WordamiPatternApplication.openUnit("u60")');d.get_by_role('button',name='Continue practice',exact=True).click();assert d.get_by_role('textbox').input_value()=='A saved unfinished response'
                d.get_by_role('button',name='Show a worked response',exact=True).click()
              d.get_by_role('textbox').fill(answer(spec['scene'],spec));d.get_by_role('button',name='Check response',exact=True).click();seen.append(spec['id'])
            assert d.get_by_role('button',name='Continue',exact=True).count(),d.inner_text()
            if step==4:d.screenshot(path=str(OUT/(uid+'-changed-message.png')))
            d.get_by_role('button',name='Continue',exact=True).click()
          result=p.evaluate('(id)=>WordamiPatternApplication.progress(id)',uid);assert result['nonspoken']==1 and result['pendingSpeaking']==1 and result['completed']==0,result
          assert p.evaluate('(id)=>WordamiActivities.status("pattern."+id).finished',uid)
          d.get_by_role('button',name='Save speaking for later',exact=True).click();assert 'no recorded completion' in d.inner_text()
          assert protected(p)==baseline
          old=p.evaluate(CURRENT,uid)['visit'];d.get_by_role('button',name='Practise with different details',exact=True).click();new=p.evaluate(CURRENT,uid)['visit'];assert old['id']!=new['id']
          assert set(t['source'] for t in old['plan'] if t['kind']=='writing').isdisjoint(t['source'] for t in new['plan'] if t['kind']=='writing')
          assert set(t['source'] for t in old['plan'] if t['kind']=='reading')==set(t['source'] for t in new['plan'] if t['kind']=='listening')
          assert p.evaluate('(id)=>WordamiPatternApplication.progress(id).nonspoken',uid)==1
          reports.append({'unit':uid,'real_nonspoken_tasks':7,'changed_writing_responses':seen,'speaking_pending_without_credit':True,'old_visit_retained':True,'earned_course_data_unchanged':True})
          d.get_by_role('button',name='Save & close',exact=True).click()
        assert not errors,errors;c.close()
        c=browser.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang=es');ready(p)
        assert p.evaluate('!window.WordamiPatternApplication&&!window.WordamiPatternApplicationContent');c.close();browser.close()
    finally:server.shutdown()
    (OUT/'verification.json').write_text(json.dumps({'passed':True,'checks':reports,'page_errors':errors,'scope':'Synthetic prerequisite fixture, real authored UI and local course recordings; no human fluency or pronunciation claim.'},indent=2)+'\n',encoding='utf8');print(json.dumps(reports,indent=2))
if __name__=='__main__':main()
