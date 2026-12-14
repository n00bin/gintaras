"""Reviewed Quick situations/roles, phone bounds, hidden listening and existing result recovery."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_quick_chat_help_resume import ready
from curriculum_fixtures import FOUNDATIONS_SEED
OUT=ROOT/('output/quick-picture-context-'+RELEASE);OUT.mkdir(parents=True,exist_ok=True)
SETUP="""a=>{stopConv();S.me={g:a.g||'f',name:'Ava',from:'ca',job:'teacher'};personalise();S.sound=!!a.ear;S.autoNext=false;S.repliesSeeded=1;S.convs={};for(const c of CONVS)S.convs[c.id]={text:true};for(const i of ITEMS)S.items[i.id]={seen:true,intro:1,lvl:3,st:3,ok:7,bad:1};const now=Date.now();S.replies={[a.id]:{lvl:a.ear?4:3,ok:7,bad:1,ivl:7,due:now-86400000,up:'2000-01-01',fs:{s:7,d:4,t:now-7*86400000,day:'2000-01-01'}}};save();showView('practice');renderQuick();startQuick(false);}"""
CASES=['cv23:9','cv22:16','cv3:3o0','cv3:3o1','cv23:23o0','cv23:23o1','cv3:10o0','cv3:10o1','cv22:22o1','cv2:5','cv17:1']
def main():
    files=['index.html','sw.js','lithuanian-dialogue-context.js','lithuanian-partner-preparation.js','lang/lt.js','lang/es.js'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files};rows=[]
    old=(ROOT/'output/reference-snapshot-3.170/index.html').read_text(encoding='utf8');new=(ROOT/'index.html').read_text(encoding='utf8')
    for start,end in [('const CAN_LVL=','let canAll=false;'),('const FW=','/* Every answer is logged'),('function grade(','/* Answers are saved'),('function qcGrade(','function qcFinish('),('function replyOk(','function convTurn(')]:assert old[old.index(start):old.index(end)]==new[new.index(start):new.index(end)],start
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{s.server_port}/'
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True);errors=[]
        for width,height in [(320,568),(390,844)]:
            c=b.new_context(service_workers='block',viewport={'width':width,'height':height});p=c.new_page();p.on('pageerror',lambda e:errors.append(str(e)));p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
            for id in CASES:
                p.evaluate(SETUP,dict(id=id));p.locator('#cin').wait_for();assert p.evaluate('!!CV.pictureCue'),id
                p.locator('.qc-cue .lv-pics img').evaluate_all('(imgs)=>Promise.all(imgs.map(i=>i.decode()))');p.wait_for_timeout(100)
                panel=p.locator('.qc-cue').last.bounding_box();inp=p.locator('#cin').bounding_box();foot=p.locator('#btn-check').bounding_box();bounds=dict(id=id,width=width,panel=panel,input=inp,foot=foot)
                assert panel['x']>=0 and panel['x']+panel['width']<=width+1,bounds
                assert inp['y']>=panel['y']+panel['height']-1 and inp['y']+inp['height']<=foot['y']+1,bounds
                assert p.evaluate("document.querySelector('#stage').scrollWidth<=document.querySelector('#stage').clientWidth+1"),bounds
                visible=p.locator('.qc-cue .lv-pics').last.bounding_box();assert visible['y']>=0 and visible['y']+visible['height']<=inp['y'],bounds
                if p.locator('.qc-role-label').count():assert p.locator('.qc-role-label').is_visible(),id
                assert p.locator('#turn [data-pen]').is_hidden() and p.locator('#turn .hint.big').inner_text()=='What do you say?'
                if id=='cv23:9':assert p.locator('.qc-cue .lv-pics img').get_attribute('src').endswith('bus-arrival-time-v2.webp')
                if id=='cv22:16':assert p.locator('.qc-cue .lv-pics img').get_attribute('src').endswith('salt-request-v1.webp')
                if id.startswith('cv3:3o'):assert p.locator('.qc-role-visual').get_attribute('aria-label')==('Still water' if id.endswith('o0') else 'Sparkling water')
                p.screenshot(path=str(OUT/f'phone-{width}-{id.replace(":","-")}.png'));rows.append(dict(case='phone-native-picture-or-role',id=id,width=width,passed=True))
            c.close()
        # Real Quick submission, explicit help/transcript exposure and reload receipts.
        for mode in ['unaided','english','ear-hidden','ear-revealed']:
            c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED);p.evaluate(SETUP,dict(id='cv23:9',ear=mode.startswith('ear')));p.locator('#cin').wait_for()
            before=p.evaluate("JSON.stringify(S.replies['cv23:9'])")
            if mode=='english':p.locator('[data-prompt]').click();assert p.locator('[data-pen]').is_visible()
            if mode.startswith('ear'):
                assert p.evaluate('CV.ear') and p.locator('[data-ear] .earlt').is_hidden()
                assert p.locator('.qc-cue .lv-pics img').get_attribute('src').endswith('bus-arrival-time-v2.webp')
                if mode=='ear-revealed':p.locator('[data-ear]').click();assert p.locator('[data-ear] .earlt').is_visible()
            p.locator('#cin').fill('Kada atvyksta?');p.locator('#btn-check').click();p.wait_for_function('CV.played.length>0')
            assert p.evaluate('CV.graded===1&&CV.right==='+('0' if mode in ['english','ear-revealed'] else '1'))
            if mode=='ear-revealed':assert p.evaluate("JSON.stringify(S.replies['cv23:9'])")==before
            if mode in ['unaided','ear-hidden']:assert p.evaluate("S.replies['cv23:9'].lvl")==(5 if mode=='ear-hidden' else 4)
            state=p.evaluate('JSON.stringify({items:S.items,replies:S.replies,logs:reviewLogSince(0)})');p.reload();ready(p);assert p.evaluate('JSON.stringify({items:S.items,replies:S.replies,logs:reviewLogSince(0)})')==state
            rows.append(dict(case='actual-answer-and-reload',mode=mode,passed=True));c.close()
        assert not errors,errors;b.close()
    finally:s.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
    (OUT/'verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,cases=rows,limits=['Known-word fixtures/headless phone bounds and authored reply grading; no human learning or audio comprehension score.','Only existing reviewed live beats and immediate visual choices are reused; remaining conversations still require their own cue review.']),indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,cases=len(rows))))
if __name__=='__main__':main()

