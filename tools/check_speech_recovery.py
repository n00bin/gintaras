"""Real story speaking controls with injected recognition; reload at accepted feedback."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_quick_chat_help_resume import ready
from curriculum_fixtures import FOUNDATIONS_SEED
from check_speech_answers import FAKE_SR

SETUP="""({id,help})=>{const now=Date.now(),c=CONV_BY.cv16,K=cvKeys(c),base=()=>({lvl:3,ok:7,bad:1,ivl:7,due:now-86400000,up:'2000-01-01',fs:{s:7,d:4,t:now-7*86400000,day:'2000-01-01'}});S.sound=false;S.autoNext=false;S.me={g:'f'};personalise();S.convs.cv16={done:'2000-01-01',text:'2000-01-01'};S.replies={[id]:base()};for(const i of ITEMS)S.items[i.id]={...base(),seen:true,intro:true,st:3,okD:'2000-01-01',okN:0};spkPrefSet({mode:'mic',notNow:null});save();startConv(c.id,'speak',null,{id:c.id,mode:'speak',i:c.lines.findIndex(l=>l.id===id),lines:c.lines.map(l=>K.r.get(l)),turns:2,heard:2,checked:1,proved:1,selfR:0,played:[],support:help?{[id]:{english:true}}:{},startedAt:now});}"""
def snap(p):return p.evaluate("({items:structuredClone(S.items),logs:reviewLogSince(0),saved:cvSaved(),i:CV.i,heard:CV.heard,checked:CV.checked,proved:CV.proved,selfR:CV.selfR})")
def main():
    hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in ['index.html','sw.js']};rows=[]
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start()
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True)
        for mode in ['english','negation','elision','helped','accepted-window','after-feedback']:
            print('Checking '+mode,flush=True);c=b.new_context(service_workers='block',viewport={'width':390,'height':844});c.add_init_script(FAKE_SR);p=c.new_page();p.goto(f'http://127.0.0.1:{server.server_port}/?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
            id='cv16:7' if mode=='negation' else 'cv16:3';p.evaluate(SETUP,dict(id=id,help=mode=='helped'));p.locator('#mic').wait_for();before=snap(p)
            said='I am learning.' if mode=='english' else 'Aš labai suprantu.' if mode=='negation' else 'Mokausi.'
            p.locator('#mic').click();p.evaluate("said=>testRecognizer.onresult({results:[[{transcript:said}]]})",said);accepted=snap(p)
            if mode in ['english','negation']:
                assert accepted['items']==before['items'] and accepted['logs']==before['logs'];assert accepted['checked']==1 and accepted['saved']['i']==before['i'];rows.append(dict(mode=mode,passed=True));c.close();continue
            assert accepted['saved']['i']==before['i']+1 and accepted['saved']['heard']==3 and accepted['saved']['checked']==2 and accepted['saved']['proved']==1
            row=accepted['saved']['played'][-1];assert row[3]==said and row[7]=='recognised' and row[1]==(mode!='helped')
            actual=p.evaluate('s=>[...new Set(replyParts(s).map(p=>p.item.id))]',said)
            changed=[k for k in before['items'] if before['items'][k]!=accepted['items'][k]]
            assert set(changed)==set([] if mode=='helped' else actual),dict(actual=actual,changed=changed)
            if mode=='after-feedback':p.wait_for_timeout(950)
            p.reload();ready(p);p.evaluate("startConv('cv16','speak',null,cvSaved())");after=snap(p)
            assert after['i']>before['i'] and after['heard']==3 and after['checked']==2 and after['proved']==1
            assert after['items']==accepted['items'] and after['logs']==accepted['logs'];assert said in p.locator('#msgs .msg.me .lt').all_text_contents()
            rows.append(dict(mode=mode,passed=True,raw_history=said));c.close()
        b.close()
    finally:server.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in hashes}
    out=ROOT/('output/speech-recovery-'+RELEASE);out.mkdir(parents=True,exist_ok=True);(out/'verification.json').write_text(json.dumps(dict(passed=True,release=RELEASE,sources_sha256=hashes,cases=rows,limits=['Synthetic recognition; isolated contexts; no real microphone, recorded-comparison or native accuracy claim.']),ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,cases=len(rows))))
if __name__=='__main__':main()
