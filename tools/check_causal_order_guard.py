"""Live regression checks for cause/effect order in the Lithuanian u35 application."""
from pathlib import Path
import hashlib, http.server, json, sys, threading
from functools import partial
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
from check_moving_shopping_context import Quiet,ready,FOUNDATIONS_SEED
OUT=ROOT/'output/causal-order-3.194';OUT.mkdir(parents=True,exist_ok=True)
FILES=['index.html','unit-application.js','market-writing-cues.js','lithuanian-learner-art.js','pics/art-v2/it-s-raining-so-i-m-staying-home.webp','pics/art-v2/lt-it-s-raining-so-i-m-staying-home-female-v1.webp','lang/lt.js','activity-core.js','unit-progress.js']
hashes=lambda:{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in FILES}
initial=hashes();report={'source_sha256':initial,'live_cases':[],'shared_judge':[],'errors':[]}
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)))
threading.Thread(target=server.serve_forever,daemon=True).start()
state="JSON.parse(localStorage.getItem('wordami.topic.v1.lt.unit-u35'))"
task="()=>{const s="+state+";return WordamiUnitApplicationContent.find(t=>t.id==='unit-u35').build(s.variant,s.plan)[s.step];}"
def run_live(browser,name,answer,expect_advance,gender='m'):
    context=browser.new_context(service_workers='block',viewport={'width':390,'height':844})
    page=context.new_page();page.on('pageerror',lambda e:report['errors'].append(str(e)))
    page.goto(f'http://127.0.0.1:{server.server_port}/?lang=lt');ready(page);page.evaluate(FOUNDATIONS_SEED);page.evaluate('g=>{S.me=Object.assign({},S.me||{},{g});personalise();}',gender);page.evaluate('Math.random=()=>0.8')
    page.evaluate("WordamiPracticeUI.openActivity('a1.unit-u35')")
    dialog=page.locator('#a1-practice');dialog.get_by_role('button',name='Start activity',exact=True).click()
    for _ in range(4):
        q=page.evaluate(task)
        if q['skill']=='listening':
            dialog.get_by_role('button',name='Play recording',exact=True).click()
            page.wait_for_function("[...document.querySelectorAll('#a1-practice [data-topic-choice]')].every(b=>!b.disabled)",timeout=20000)
        dialog.locator('[data-topic-choice="'+q['answer']+'"]').click()
    q=page.evaluate(task);before=page.evaluate(state)
    figure=dialog.locator('figure.market-writing-cue');assert figure.count()==1,(name,dialog.inner_text())
    image=figure.locator('img');image.evaluate('(i)=>i.decode()');picture={'src':image.get_attribute('src'),'alt':image.get_attribute('alt'),'goal':figure.locator('figcaption').inner_text(),'prompt':dialog.locator('.market-writing-instruction').inner_text()}
    assert picture['alt'] and picture['goal'] and picture['prompt'] and "It's raining, so I'm staying home" not in dialog.inner_text(),(name,picture,dialog.inner_text())
    assert picture['src'].endswith('lt-it-s-raining-so-i-m-staying-home-female-v1.webp' if gender=='f' else 'it-s-raining-so-i-m-staying-home.webp'),(name,picture)
    dialog.locator('input[aria-label="Your Lithuanian reply"]').fill(answer)
    dialog.get_by_role('button',name='Check reply',exact=True).click()
    after=page.evaluate(state);row={'name':name,'gender':gender,'picture':picture,'answer':answer,'before_step':before['step'],'after_step':after['step'],'advanced':after['step']>before['step'],'status':dialog.inner_text()}
    assert q['skill']=='writing' and row['advanced']==expect_advance,row
    if name=='reversed-cause':assert 'reason before' in row['status'],row
    report['live_cases'].append(row);context.close()

try:
  with sync_playwright() as playwright:
    browser=playwright.chromium.launch(channel='chrome',headless=True)
    run_live(browser,'canonical','Lyja, todėl aš lieku namie',True)
    run_live(browser,'within-clause-order','Lyja, todėl namie aš lieku',True)
    run_live(browser,'reversed-cause','Aš lieku namie, todėl lyja',False)
    run_live(browser,'reversed-cause-no-diacritics','As lieku namie, todel lyja',False)
    run_live(browser,'picture-first-male','Lyja, todėl aš lieku namie',True,'m')
    run_live(browser,'picture-first-female','Lyja, todėl aš lieku namie',True,'f')
    for answer,target_id,expected,hint in [
      ('Aš neinu, nes lyja','u35b-1:3',True,''),('Neinu aš, nes lyja','u35b-1:3',True,''),
      ('Lyja, nes aš neinu','u35b-1:3',False,'result before the reason'),
      ('Aš lieku namie, todėl lyja','u35b-1:4',False,'reason before'),
      ('Lyja, todel aš lieku namie','u35b-1:4',True,'')]:
        result=browser.new_page();result.goto(f'http://127.0.0.1:{server.server_port}/?lang=lt');ready(result)
        value=result.evaluate("([text,id])=>{const item=BYID[id];return judgeAll(text,answersFor(item),item.en).ok}",[answer,target_id])
        why=result.evaluate("([text,id])=>whyWrong(text,BYID[id].lt)?.html||''",[answer,target_id])
        report['shared_judge'].append({'answer':answer,'target_id':target_id,'accepted':value,'expected':expected,'why':why});assert value==expected,(answer,value,expected)
        if hint:assert hint in why and 'suitcase' not in why,(answer,why)
        result.context.close()
    # The image-led route keeps both forms of support available only on request.
    context=browser.new_context(service_workers='block',viewport={'width':390,'height':844})
    page=context.new_page();page.goto(f'http://127.0.0.1:{server.server_port}/?lang=lt');ready(page);page.evaluate(FOUNDATIONS_SEED);page.evaluate("S.me=Object.assign({},S.me||{},{g:'f'});personalise();Math.random=()=>0.8")
    page.evaluate("WordamiPracticeUI.openActivity('a1.unit-u35')")
    dialog=page.locator('#a1-practice');dialog.get_by_role('button',name='Start activity',exact=True).click()
    for _ in range(4):
        q=page.evaluate(task)
        if q['skill']=='listening':
            dialog.get_by_role('button',name='Play recording',exact=True).click()
            page.wait_for_function("[...document.querySelectorAll('#a1-practice [data-topic-choice]')].every(b=>!b.disabled)",timeout=20000)
        dialog.locator('[data-topic-choice="'+q['answer']+'"]').click()
    assert dialog.locator('[data-market-meaning]').is_hidden() and dialog.locator('[data-market-model]').is_hidden()
    dialog.get_by_role('button',name='Meaning hint',exact=True).click()
    assert dialog.locator('[data-market-meaning]').is_visible() and dialog.locator('[data-market-model]').is_hidden()
    assert dialog.locator('[data-market-meaning]').inner_text()==page.evaluate("BYID['u35b-1:4'].en")
    dialog.get_by_role('button',name='Course example',exact=True).click()
    assert dialog.locator('[data-market-model]').is_visible() and dialog.locator('[data-market-model]').inner_text()==page.evaluate("BYID['u35b-1:4'].lt")
    saved=page.evaluate(state);page.reload();ready(page);dialog=page.locator('#a1-practice');dialog.get_by_role('textbox').wait_for()
    assert page.evaluate(state)==saved and dialog.locator('[data-market-meaning]').is_visible() and dialog.locator('[data-market-model]').is_visible()
    report['live_cases'].append({'name':'picture-first-optional-saved-support','gender':'f','step':4,'meaning_revealed_on_request':True,'model_revealed_on_request':True,'draft_route_progress_preserved':True})
    context.close()
    browser.close()
finally:
  server.shutdown();report['source_stable']=initial==hashes();(OUT/'verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
assert report['source_stable'] and not report['errors']
print(json.dumps({'passed':True,'live_cases':len(report['live_cases']),'shared_judge_cases':len(report['shared_judge'])},ensure_ascii=False))
