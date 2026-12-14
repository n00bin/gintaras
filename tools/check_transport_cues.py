"""Bus/taxi native cues, six finite replies, role branches and supplied-word credit."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_dialogue_context import ROOT,Quiet,RELEASE,ready,FOUNDATIONS_SEED,SETUP as BASE,snap
OUT=ROOT/('output/transport-cues-'+RELEASE);OUT.mkdir(parents=True,exist_ok=True)
FILES=['index.html','sw.js','lithuanian-dialogue-context.js','lang/lt.js','lang/es.js']
SETUP=BASE.replace("const c=CONV_BY[arg.owner],K=cvKeys(c);","const c=CONV_BY[arg.owner],K=cvKeys(c),lines=arg.id.includes('o0')?c.lines.flatMap(l=>l.kind==='c'?[l.opts[0].line,...l.opts[0].then]:[l]):c.lines;").replace("i:c.lines.findIndex(l=>l.id===arg.id)","i:lines.findIndex(l=>l.id===arg.id)").replace("lines:c.lines.map(l=>K.r.get(l))","lines:lines.map(l=>K.r.get(l))").replace("if(arg.quick){showView", "if(arg.quick){S.convs[arg.owner]={text:'2000-01-01'};save();showView")
CASES=[('cv23','cv23:1','Bilietą į Kauną, prašau.'),('cv23','cv23:9','Kada atvyksta?'),('cv23','cv23:14','Nuvežkite mane į viešbutį.'),('cv23','cv23:16','Čia.'),('cv23','cv23:20','Važiuojam!'),('cv23','cv23:23o0','Taip.')]

def main():
    hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in FILES};rows=[];parent=ROOT/'output/reference-snapshot-3.168'
    # Engine delta: release text and one authored, completed-conversation gloss-exposure predicate only.
    clean=lambda s:'\n'.join(l for l in s.replace('&&!conversationGlossKnown(w,c)','').splitlines() if not l.startswith(('const APP_RELEASE=','const APP_VERSION=','const WHATS_NEW=','function conversationGlossKnown(')))
    assert clean((parent/'index.html').read_text(encoding='utf8'))==clean((ROOT/'index.html').read_text(encoding='utf8'))
    for f in ['lang/lt.js','lang/es.js','course-path.js','learning-design.js','written-picture-cues.js']:assert (ROOT/f).read_bytes()==(parent/f).read_bytes(),f
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{s.server_port}/'
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True);c=b.new_context(service_workers='block');p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
        checkpoints=p.evaluate("CONV_BY.cv23.lines.filter(l=>['m','c'].includes(l.kind)).map(l=>({owner:'cv23',id:l.id,kind:l.kind}))");assert len(checkpoints)==14
        for arg in checkpoints:
            p.evaluate(SETUP,arg);p.wait_for_function("document.querySelector('#cin')||document.querySelector('[data-ch]')")
            p.locator('#msgs .lv-pics img').evaluate_all('(imgs)=>Promise.all(imgs.map(i=>i.decode()))')
            if arg['kind']=='m':assert p.locator('#turn [data-pen]').is_hidden() and p.locator('#turn .hint.big').inner_text()=='What do you say?'
            else:assert p.locator('.choice-visual svg').count()==2 and all(t.strip().replace('✓','') in ['','1'] for t in p.locator('[data-ch]').all_text_contents())
            rows.append(dict(case='native-primary',id=arg['id'],passed=True));p.evaluate('stopConv()')
        assert p.evaluate("CONV_BY.cv23.live.beats['cv23:4'][0][0]==='dialogue:bus-departure-time-v2'&&CONV_BY.cv23.live.beats['cv23:8'][0][0]==='dialogue:bus-arrival-time-v2'&&CONV_BY.cv23.live.beats['cv23:6'][0][0]==='dialogue:bus-bay-question-v1'&&CONV_BY.cv23.live.beats['cv23:24'][0][0]==='dialogue:taxi-stop-here-v2'")
        assert p.evaluate("!JSON.stringify(CONV_BY.cv23.live).match(/train|hurry|running/)&&CONV_BY.cv23.all.filter(l=>l.kind==='t').every(l=>l.pics?.length===1)")
        for g in ['m','f']:
            p.evaluate(SETUP,dict(owner='cv23',id='cv23:23',g=g));me=p.evaluate('JSON.stringify(S.me)');p.locator('[data-ch="0"]').click();p.locator('#cin').wait_for();assert 'Kanados' in p.evaluate('CV.lines[CV.i].lt') and me==p.evaluate('JSON.stringify(S.me)')
            assert p.evaluate("CONV_BY.cv23.cast[0].name==='Irena'&&CONV_BY.cv23.cast[1].name==='Mindaugas'&&WordamiDialogueCues.image('dialogue:irena',S.me.g).file.endsWith('portrait-irena.webp')&&WordamiDialogueCues.image('dialogue:mindaugas',S.me.g).file.endsWith('portrait-mindaugas.webp')")
            rows.append(dict(case='profile-country-and-fixed-named-cast',g=g,passed=True));p.evaluate('stopConv()')
        p.evaluate("S.convs.cv23={}");assert p.evaluate("!qcReady('cv23:1')&&!qcReady('cv23:23o0')&&chatNewWords(CONV_BY.cv23).some(w=>norm(w[0])==='važiuojate')&&chatNewWords(CONV_BY.cv23).some(w=>norm(w[0])==='pirmą')")
        rows.append(dict(case='gloss-only-forms-listed-before-chapter-and-not-prepared-yet',passed=True))
        p.evaluate("S.convs.cv23={text:'2000-01-01'}");before=p.evaluate("JSON.stringify({items:S.items,replies:S.replies,convs:S.convs,logs:reviewLogSince(0)})");assert p.evaluate("qcReady('cv23:1')&&qcReady('cv23:23o0')&&!knownWord('važiuojate')&&!knownWord('pirmą')&&wordLvl('važiuojate')===null&&wordLvl('pirmą')===null");assert before==p.evaluate("JSON.stringify({items:S.items,replies:S.replies,convs:S.convs,logs:reviewLogSince(0)})")
        rows.append(dict(case='completed-chapter-prepares-two-authored-forms-without-word-memory-credit',passed=True))
        assert p.evaluate("()=>{const l=BYID['cv23:0'],was=l.lt;try{l.lt+=' sėskitės';return !qcReady('cv23:1');}finally{l.lt=was;}}")
        rows.append(dict(case='defined-but-unlisted-ordinary-form-still-gates',passed=True))
        p.evaluate("S.items={}");assert p.evaluate("!qcReady('cv23:1')&&!qcReady('cv23:23o0')")
        rows.append(dict(case='completed-chapter-does-not-bypass-unseen-card-words',passed=True))
        assert not errors,errors;c.close()
        for owner,id,text in CASES:
          for quick in [False,True]:
            print('Checking transport short '+id+' '+str(quick),flush=True);c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED);p.evaluate(SETUP,dict(owner=owner,id=id,quick=quick));p.locator('#cin').wait_for();before=snap(p,id);actual=p.evaluate('t=>[...new Set(replyParts(t).map(p=>p.item.id))]',text)
            p.locator('#cin').fill(text);p.locator('#btn-check').click();p.wait_for_function('CV.played.length>0');after=snap(p,id)
            if quick:assert after['graded']==1 and after['right']==1 and after['reply']['lvl']==4,(id,after['reply'])
            else:assert after['reply']==before['reply'] and after['played'][-1]['contextSuccess'] is True
            changed=[i for i in before['items'] if before['items'][i]!=after['items'][i]];assert set(changed)==set(actual),(id,changed,actual);assert after['played'][-1]['said']==text
            p.reload();ready(p);restored=snap(p,id);assert restored['items']==after['items'] and restored['logs']==after['logs'] and restored['reply']==after['reply'];rows.append(dict(case='short-reply-actual-words-history-reload',id=id,quick=quick,passed=True));c.close()
        for id,text in [('cv23:5','Kada atvyksta?'),('cv23:9','Kada išvyksta?'),('cv23:1','Bilietą į Vilnių, prašau.'),('cv23:14','Nuvežkite mane į oro uostą.'),('cv23:1','A ticket to Kaunas, please.')]:
            c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED);p.evaluate(SETUP,dict(owner='cv23',id=id));p.locator('#cin').wait_for();before=snap(p,id);p.locator('#cin').fill(text);p.locator('#btn-check').click();after=snap(p,id);assert after['items']==before['items'] and after['reply']==before['reply'] and after['mistakes']==1,(id,text,after['mistakes']);rows.append(dict(case='wrong-time-destination-or-English-negative',id=id,text=text,passed=True));c.close()
        c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED);p.evaluate(SETUP,dict(owner='cv23',id='cv23:9'));p.locator('#cin').wait_for();p.locator('[data-prompt]').click();p.locator('#cin').fill('Pending arrival question');before=snap(p,'cv23:9');p.reload();ready(p);p.evaluate("startConv('cv23','text',null,cvSaved())");p.locator('#cin').wait_for();assert p.locator('#cin').input_value()=='Pending arrival question' and p.locator('[data-pen]').is_visible();p.locator('#cin').fill('Kada atvyksta?');p.locator('#btn-check').click();p.wait_for_function('CV.played.length>0');after=snap(p,'cv23:9');assert after['items']==before['items'] and after['reply']==before['reply'];rows.append(dict(case='saved-English-help-draft-no-word-boost',passed=True));c.close();b.close()
    finally:s.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in FILES}
    (OUT/'verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,cases=rows,protected_engine_and_course_sources=True,limits=['Native/context upgrades and controlled known-word replies; not general open conversation or learner efficacy.','The two new extra short responses have a separate root3.168 baseline; the independent baseline covered four other candidates.']),indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,cases=len(rows))))

if __name__=='__main__':main()
