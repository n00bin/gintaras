"""Guard earned comprehension credit through optional retries; fixture is not learner evidence."""
import json,http.server,threading
from pathlib import Path
from functools import partial
from playwright.sync_api import sync_playwright
from check_reference_navigation import ready
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'output/reference-loop-2026-11-29'
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
def main():
    fixture=json.loads((ROOT/'output/skills-studio/lt-with-tables-complete-checkpoint.json').read_text(encoding='utf8'))['localStorage']
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)))
    threading.Thread(target=server.serve_forever,daemon=True).start()
    rows=[]
    try:
      with sync_playwright() as w:
        browser=w.chromium.launch(channel='chrome',headless=True)
        for kind in ['reading','listening']:
          c=browser.new_context(service_workers='block');p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
          p.goto(f'http://127.0.0.1:{server.server_port}/?lang=lt');ready(p)
          p.evaluate('(f)=>{for(const [k,v] of Object.entries(f))localStorage.setItem(k,v)}',fixture)
          p.reload();ready(p)
          assert p.evaluate("WordamiSkillsStudio.canWrite('A1')")
          p.evaluate("WordamiSkillsStudio.openUnit('A1')")
          d=p.locator('#skills-studio');d.locator('[data-all-unit-activities] > summary').click()
          d.get_by_role('button',name='Review · '+('Read and understand' if kind=='reading' else 'Listen and understand'),exact=True).click()
          d.get_by_role('button',name='Retry these questions',exact=True).click()
          assert p.evaluate("WordamiSkillsStudio.canWrite('A1')")
          if kind=='reading':
            questions=p.evaluate("WordamiSkillsContent.units.find(x=>x.id==='A1').readingQuestions")
            for q in questions:d.get_by_role('button',name=q[1][(q[2]+1)%len(q[1])],exact=True).click()
            assert '0 of 3 correct' in d.inner_text()
            state=p.evaluate("JSON.parse(localStorage.getItem('wordami.skills.v1.lt')).levels.A1.checks.reading")
            assert state['finished'] and not state['passed'] and state['previousPass']['passed']
            d.get_by_role('button',name='Retry these questions',exact=True).click()
          p.reload();ready(p)
          assert p.evaluate("WordamiSkillsStudio.canWrite('A1')")
          assert p.evaluate("WordamiSkillsStudio.catalogue().find(x=>x.id==='A1').complete")
          assert not errors,errors
          rows.append({'kind':kind,'earned_credit_preserved':True,'reload_preserved':True,'failed_retry_reported_honestly':kind=='reading','page_errors':errors})
          c.close()
        browser.close()
    finally:server.shutdown()
    OUT.mkdir(exist_ok=True,parents=True)
    (OUT/'comprehension-retry.json').write_text(json.dumps({'passed':True,'checks':rows},indent=2)+'\n',encoding='utf8')
    print(json.dumps(rows,indent=2))
if __name__=='__main__':main()
