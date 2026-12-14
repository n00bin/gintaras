"""Native-led checkpoint cues, explicit practice roles, finite shorter replies and recovery."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_quick_chat_help_resume import ready
from check_teaching_pilot import frozen_source
from curriculum_fixtures import FOUNDATIONS_SEED
from check_river_natural_replies import snap
OUT=ROOT/('output/dialogue-context-'+RELEASE);OUT.mkdir(parents=True,exist_ok=True)
SETUP="""arg=>{const now=Date.now(),base=()=>({lvl:3,ok:7,bad:1,ivl:7,due:now-86400000,up:'2000-01-01',fs:{s:7,d:4,t:now-7*86400000,day:'2000-01-01'}});S.sound=false;S.autoNext=false;S.repliesSeeded=1;S.me={g:arg.g||'f',name:'Ava',from:'ca',job:arg.job||'teacher'};personalise();S.convs[arg.owner]={};S.replies={[arg.id]:base()};for(const i of ITEMS)S.items[i.id]={...base(),seen:true,intro:true,st:3,okD:'2000-01-01',okN:0};save();if(arg.quick){showView('practice');renderQuick();startQuick(false);}else{const c=CONV_BY[arg.owner],K=cvKeys(c);startConv(c.id,'text',null,{id:c.id,mode:'text',i:c.lines.findIndex(l=>l.id===arg.id),lines:c.lines.map(l=>K.r.get(l)),mistakes:0,turns:2,heard:0,peeks:0,played:[],startedAt:now});}}"""
CASES=[('cv18','cv18:14','Ačiū!'),('cv18','cv18:18','Einame!'),('cv19','cv19:3','Ar galite padėti?'),('cv19','cv19:16','Dar kartą, prašau.'),('cv2','cv2:3','Iš Kanados. O tu?'),('cv2','cv2:5','Gyvenu Vilniuje. O tu?')]

def main():
    frozen_source();files=['index.html','sw.js','lithuanian-dialogue-context.js','lithuanian-language-evening-story.js','lang/lt.js','lang/es.js'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files};rows=[]
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{s.server_port}/'
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True);c=b.new_context(service_workers='block',viewport={'width':390,'height':844});p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
        checkpoints=p.evaluate("['cv18','cv19','cv2'].flatMap(owner=>CONV_BY[owner].lines.filter(l=>['m','c'].includes(l.kind)).map(l=>({owner,id:l.id,kind:l.kind})))")
        assert len(checkpoints)==28
        for arg in checkpoints:
            p.evaluate(SETUP,arg);p.wait_for_function("document.querySelector('#cin')||document.querySelector('[data-ch]')")
            p.locator('#msgs .lv-pics img').evaluate_all('(imgs)=>Promise.all(imgs.map(i=>i.decode()))')
            if arg['kind']=='m':
                assert p.locator('#turn [data-pen]').is_hidden()
                assert p.locator('#turn .hint.big').inner_text()=='What do you say?'
            else:
                assert p.locator('.choice-visual svg').count()==2
                assert not any(t.strip().replace('✓','') for t in p.locator('[data-ch]').all_text_contents())
            assert not p.evaluate("[...document.images].some(i=>i.src.includes('dialogue:'))")
            rows.append(dict(case='native-primary',**arg,passed=True));p.evaluate('stopConv()')
        assert p.evaluate("BYID['cv2:11o0'].lt==='Aš esu studentė.'&&BYID['cv2:8'].lt==='Aš esu mokytojas.'")
        assert p.evaluate("['cv19:7','cv19:11','cv19:15'].every(id=>!/(Her dog|She points|She says)/.test(BYID[id].en))")
        p.evaluate(SETUP,dict(owner='cv2',id='cv2:5'))
        assert p.evaluate("qcReady('cv2:5')"),'Authored city name must not hide an otherwise prepared reply forever'
        assert p.evaluate("()=>{const line=replyCards()['cv2:5'].they,was=line.lt;try{line.lt+=' bandymozodis';return !qcReady('cv2:5');}finally{line.lt=was;}}"),'Ordinary unprepared words must still hold the reply out'
        rows.append(dict(case='scoped-context-names-preserve-ordinary-word-guard',passed=True))
        for g in ['m','f']:
            for id,expected in [('cv18:1','buying-bread'),('cv18:5','looking-for-the-station')]:
                p.evaluate(SETUP,dict(owner='cv18',id=id,g=g));img=p.locator('#msgs .lv-pics img').last.get_attribute('src');assert expected in img and (('female' in img)==(g=='f'))
            p.evaluate(SETUP,dict(owner='cv19',id='cv19:6',g=g));assert p.locator('#msgs .lv-pics img').last.get_attribute('src').endswith('/es-dog.webp')
        rows.append(dict(case='learner-action-gender-and-fixed-named-roles',passed=True));c.close()
        for owner,id,text in CASES:
            print('Checking dialogue shorter '+id,flush=True)
            c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED);p.evaluate(SETUP,dict(owner=owner,id=id,quick=True));p.locator('#cin').wait_for();before=snap(p,id)
            actual=p.evaluate('t=>[...new Set(replyParts(t).map(p=>p.item.id))]',text);copied=p.evaluate("t=>!!CV.card.they&&(' '+norm(CV.card.they.lt)+' ').includes(' '+norm(t)+' ')",text)
            p.locator('#cin').fill(text);p.locator('#btn-check').click();after=snap(p,id)
            assert after['graded']==1 and after['right']==1 and after['reply']['lvl']==4,(id,after.get('mistakes'))
            changed=[id for id in before['items'] if before['items'][id]!=after['items'][id]];assert set(changed)==(set() if copied else set(actual)),dict(id=id,changed=changed,actual=actual)
            p.reload();ready(p);restored=snap(p,id);assert restored['items']==after['items'] and restored['logs']==after['logs'] and restored['reply']==after['reply']
            rows.append(dict(case='shorter-reply-supplied-words-and-reload',id=id,passed=True));c.close()
        c=b.new_context(service_workers='block',viewport={'width':390,'height':844});p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
        for branch in [0,1]:
            p.evaluate(SETUP,dict(owner='cv2',id='cv2:11',g='f',job='teacher'));p.locator('[data-ch]').first.wait_for();assert 'role for this practice' in p.locator('#turn').inner_text();p.locator(f'[data-ch="{branch}"]').click();p.locator('#cin').wait_for()
            target=p.evaluate('CV.lines[CV.i].lt');assert target==('Aš esu studentė.' if branch==0 else 'Aš dirbu iš namų.'),target
            saved=p.evaluate('cvSaved().lines');p.reload();ready(p);p.evaluate("startConv('cv2','text',null,cvSaved())");p.locator('#cin').wait_for();assert p.evaluate('cvSaved().lines')==saved
            old=p.evaluate('CV.i');p.locator('#cin').fill(target);p.locator('#btn-check').click();p.wait_for_function('old=>CV.i>old',arg=old);p.locator('#cin').wait_for()
            assert p.evaluate('CV.lines[CV.i].id')==f'cv2:11o{branch}-1'
            assert ('Ką tu studijuoji?' if branch==0 else 'Ar tau patinka?') in p.locator('#msgs').inner_text()
            rows.append(dict(case='female-teacher-explicit-practice-role-and-branch-reload',branch=branch,passed=True))
        p.evaluate(SETUP,dict(owner='cv19',id='cv19:16'));p.locator('#cin').wait_for();p.locator('#turn [data-prompt]').click();p.locator('#cin').fill('Pending draft')
        before=p.evaluate('JSON.stringify(S.items)');p.reload();ready(p);p.evaluate("startConv('cv19','text',null,cvSaved())");p.locator('#cin').wait_for();assert p.locator('#cin').input_value()=='Pending draft' and p.locator('#turn [data-pen]').is_visible()
        old=p.evaluate('CV.i');p.locator('#cin').fill('Dar kartą, prašau.');p.locator('#btn-check').click();p.wait_for_function('old=>CV.i>old',arg=old)
        assert before==p.evaluate('JSON.stringify(S.items)') and p.evaluate('CV.played.at(-1).res===false')
        rows.append(dict(case='requested-help-and-draft-sticky-no-word-boost',passed=True));assert not errors,errors;c.close();b.close()
    finally:s.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
    (OUT/'verification.json').write_text(json.dumps(dict(passed=True,release=RELEASE,sources_sha256=hashes,cases=rows,page_errors=errors,limits=['Known-word/overdue and profile fixtures with actual typed UI; no spontaneous human or native-speaker assessment.','Code diagrams support these tasks; they are not real street directions or universal lexical definitions.']),indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,cases=len(rows))))

if __name__=='__main__':main()
