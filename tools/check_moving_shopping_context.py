"""Native/context prompts, essential role goals, prepared shorter replies and credit integrity."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_quick_chat_help_resume import ready
from curriculum_fixtures import FOUNDATIONS_SEED
OUT=ROOT/('output/moving-shopping-'+RELEASE);OUT.mkdir(parents=True,exist_ok=True)
SETUP="""a=>{stopConv();S.me={g:a.g||'f',name:'Ava',from:'ca',job:'teacher'};personalise();S.sound=!!a.ear;S.autoNext=false;S.repliesSeeded=1;const now=Date.now(),base=()=>({lvl:a.ear?4:3,ok:7,bad:1,ivl:7,due:now-86400000,up:'2000-01-01',fs:{s:7,d:4,t:now-7*86400000,day:'2000-01-01'}});S.replies={[a.id]:base()};for(const i of ITEMS)S.items[i.id]={...base(),lvl:3,st:3,seen:true,intro:1};S.convs[a.owner]=a.quick?{text:true}:{};save();if(a.quick){showView('practice');renderQuick();startQuick(false);}else{const c=CONV_BY[a.owner],K=cvKeys(c),flatten=ls=>ls.flatMap(l=>{if(l.kind!=='c'||l.id===a.id)return[l];const o=l.opts.find(o=>a.id===o.line.id||a.id.startsWith(o.line.id+'-'))||l.opts[0];return[o.line,...flatten(o.then)];}),lines=flatten(c.lines);startConv(c.id,'text',null,{id:c.id,mode:'text',i:lines.findIndex(l=>l.id===a.id),lines:lines.map(l=>K.r.get(l)),mistakes:0,turns:2,heard:0,peeks:0,played:[],startedAt:now});}}"""
ALIASES=[('cv28','cv28:5','Aš galiu padėti.'),('cv28','cv28:10','Nereikia.'),('cv5','cv5:1','Ar turite obuolių?'),('cv5','cv5:12','Prašau.'),('cv12','cv12:10','Ar yra didesnis?'),('cv12','cv12:14','Ar yra nuolaida?')]
ESSENTIAL=[('cv28','cv28:10','Decline the offered taxi money in this practice.'),('cv5','cv5:5','Practice purchase: two kilograms of apples.'),('cv12','cv12:6','Practice clothing size: medium.'),('cv12','cv12:12','Practice fit: the larger jacket fits.'),('cv12','cv12:16o1','Practice choice: consider this purchase.')]
SNAP="JSON.stringify({items:S.items,replies:S.replies,logs:reviewLogSince(0)})"
def main():
    files=['index.html','sw.js','lithuanian-dialogue-context.js','lang/lt.js','lang/es.js'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files};parent=ROOT/'output/reference-snapshot-3.179';rows=[]
    for f in ['lang/lt.js','lang/es.js','activity-core.js','unit-progress.js','unit-application.js','course-path.js','learning-design.js','lithuanian-dialogue-audio.js']:assert (ROOT/f).read_bytes()==(parent/f).read_bytes(),f
    old=(parent/'index.html').read_text(encoding='utf8');new=(ROOT/'index.html').read_text(encoding='utf8')
    for start,end in [('const CAN_LVL=','let canAll=false;'),('const FW=','/* Every answer is logged'),('function grade(','/* Answers are saved'),('function replyOk(','function convTurn('),('function qcGrade(','function qcFinish(')]:assert old[old.index(start):old.index(end)]==new[new.index(start):new.index(end)],start
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{s.server_port}/'
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True);errors=[]
        for width,height in [(320,568),(390,844)]:
            c=b.new_context(service_workers='block',viewport={'width':width,'height':height});p=c.new_page();p.on('pageerror',lambda e:errors.append(str(e)));p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
            for quick in [False,True]:
                for owner,id,caption in ESSENTIAL:
                    p.evaluate(SETUP,dict(owner=owner,id=id,quick=quick));p.locator('#cin').wait_for();p.wait_for_timeout(100);panel=p.locator('#msgs .lv-essential-beat').last;goal=panel.locator('p.lv-essential');assert goal.is_visible() and caption in goal.inner_text(),dict(id=id,quick=quick,text=goal.all_text_contents());assert p.locator('#turn [data-pen]').is_hidden()
                    visual=panel.locator('.qc-role-visual') if panel.locator('.qc-role-visual').count() else panel.locator('.lv-pics img').last;pic=visual.bounding_box();cap=goal.bounding_box();field=p.locator('#cin').bounding_box();footer=p.locator('#btn-check').bounding_box();bounds=dict(id=id,quick=quick,width=width,picture=pic,caption=cap,input=field,footer=footer)
                    assert pic['y']>=0 and cap['y']>=pic['y']+pic['height']-1 and cap['y']+cap['height']<=field['y']+1 and field['y']+field['height']<=footer['y']+1,bounds
                    assert p.evaluate("document.querySelector('#stage').scrollWidth<=document.querySelector('#stage').clientWidth+1"),bounds
                    assert pic['height']>=111,bounds
                    if '16o' in id:assert panel.locator('.qc-role-visual').count()==1
                    p.screenshot(path=str(OUT/f'essential-{width}-{int(quick)}-{id.replace(":","-")}.png'));rows.append(dict(case='essential-goal-and-selected-role-visible-with-input',owner=owner,id=id,quick=quick,width=width,passed=True))
            c.close()
        c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
        # Only actual spoken/typed words can receive word credit; omitted full-model words stay unchanged.
        for quick in [False,True]:
            for owner,id,said in ALIASES:
                p.evaluate(SETUP,dict(owner=owner,id=id,quick=quick));p.locator('#cin').wait_for();before=p.evaluate("JSON.parse(JSON.stringify(S.items))");p.locator('#cin').fill(said);p.locator('#btn-check').click();p.wait_for_function('CV.played.length>0');got=p.evaluate("()=>{const r=CV.played[0];return {said:r.said,matched:r.matched,success:r.contextSuccess};}");assert got['said']==said and got['success'],dict(id=id,**got)
                changes=p.evaluate("before=>ITEMS.filter(i=>JSON.stringify(before[i.id])!==JSON.stringify(S.items[i.id])).map(i=>({id:i.id,words:ltWords(i.lt)}))",before);spoken=p.evaluate('s=>ltWords(s)',said);assert all(any(x in spoken for x in r['words']) for r in changes),dict(id=id,changes=[r['id'] for r in changes])
                omitted=p.evaluate("a=>{const canonical=ltWords(BYID[a.id].lt),actual=new Set(ltWords(a.said));return ITEMS.filter(i=>ltWords(i.lt).length&&ltWords(i.lt).every(w=>canonical.includes(w)&&!actual.has(w))).map(i=>i.id);}",dict(id=id,said=said));after=p.evaluate('ids=>Object.fromEntries(ids.map(id=>[id,S.items[id]]))',omitted);assert all(after[k]==before[k] for k in omitted),dict(id=id,changedOmitted=[k for k in omitted if after[k]!=before[k]])
                saved=p.evaluate(SNAP);p.reload();ready(p);assert p.evaluate(SNAP)==saved;rows.append(dict(case='finite-short-reply-actual-word-credit-and-reload',owner=owner,id=id,quick=quick,changed_words=[r['id'] for r in changes],passed=True))
        for owner,id,said in [('cv5','cv5:1','Ar turite sūrio?'),('cv5','cv5:5','Trys, prašau.'),('cv12','cv12:6','Mano dydis didelis.'),('cv12','cv12:10','Ar yra mažesnis?'),('cv12','cv12:18','Grynaisiais, prašau.'),('cv28','cv28:3o0','Ne, aš nemoku vairuoti.'),('cv28','cv28:1o1','Taip, aš galiu padėti.'),('cv28','cv28:5','Aš moku plaukti.')]:
            p.evaluate(SETUP,dict(owner=owner,id=id));p.locator('#cin').wait_for();words=p.evaluate('JSON.stringify(S.items)');p.locator('#cin').fill(said);p.locator('#btn-check').click();p.wait_for_timeout(400);assert p.evaluate('CV.played.length===0&&CV.mistakes===1') and p.evaluate('JSON.stringify(S.items)')==words,dict(id=id,said=said);rows.append(dict(case='wrong-number-weekday-time-duration-or-role-stays-wrong',id=id,said=said,passed=True))
        # Learner gender changes only the selected learner role, not the fixed named actors.
        for g in ['m','f','m']:
            p.evaluate('g=>{S.me={g,name:"Ava",from:"ca",job:"teacher"};personalise();}',g);assert p.evaluate("CONV_BY.cv28.cast[0].name==='Jonas'&&CONV_BY.cv5.cast[0].name==='Aldona'&&CONV_BY.cv12.cast[0].name==='Inga'")
            p.evaluate(SETUP,dict(owner='cv12',id='cv12:16o1',g=g,quick=True));p.locator('#cin').wait_for();href=p.locator('#msgs .qc-role-visual image').get_attribute('href');assert ('female' in href)==(g=='f');assert 'consider this purchase' in p.locator('#msgs .lv-essential').inner_text();rows.append(dict(case='current-gender-thinking-role-and-fixed-cast',g=g,passed=True))
        for owner,id,hidden in [('cv12','cv12:14',['100','Šimtas eurų']),('cv12','cv12:16o0',['10%','dešimt procentų']),('cv5','cv5:12',['tik grynaisiais'])]:
            p.evaluate(SETUP,dict(owner=owner,id=id,quick=True,ear=True));p.locator('#cin').wait_for();assert p.evaluate('CV.ear&&!CV.peekedEar') and p.locator('[data-ear] .earlt').is_hidden();assert not any(x in p.locator('#msgs').inner_text() for x in hidden);rows.append(dict(case='incoming-audio-transcript-and-numeric-details-stay-hidden',id=id,passed=True))
        c.close();assert not errors,errors;b.close()
    finally:s.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
    (OUT/'verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,cases=rows,limits=['Synthetic taught/profile fixtures and actual UI, not human proficiency or delayed recall.','Practice roles assign outgoing intentions. Quick preserves existing alternate-choice policy; strict role negatives are tested in story.','Picture goals are not a formal listening-comprehension test; essential context remains visible.']),ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,cases=len(rows))))
if __name__=='__main__':main()
