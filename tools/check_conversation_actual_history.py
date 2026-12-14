"""Accepted wording, Nearly corrections and older model-only saves stay distinguishable."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_quick_chat_help_resume import ready
from curriculum_fixtures import FOUNDATIONS_SEED
OUT=ROOT/('output/river-natural-'+RELEASE);OUT.mkdir(parents=True,exist_ok=True)
SETUP="""({owner,id,empty})=>{const now=Date.now(),base=()=>({lvl:3,ok:7,bad:1,ivl:7,due:now-86400000,up:'2000-01-01',fs:{s:7,d:4,t:now-7*86400000,day:'2000-01-01'}});S.sound=false;S.autoNext=false;S.repliesSeeded=1;S.me={g:'f'};personalise();S.convs[owner]={};S.replies=empty?{}:{[id]:base()};for(const i of ITEMS)S.items[i.id]={...base(),seen:true,intro:true,st:3,okD:'2000-01-01',okN:0};save();const c=CONV_BY[owner],K=cvKeys(c);startConv(c.id,'text',null,{id:c.id,mode:'text',i:c.lines.findIndex(l=>l.id===id),lines:c.lines.map(l=>K.r.get(l)),mistakes:0,turns:2,heard:0,peeks:0,played:[],startedAt:now});}"""
def main():
    hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in ['index.html','sw.js','lithuanian-river-story.js']};reports=[]
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start()
    try:
      with sync_playwright() as w:
        browser=w.chromium.launch(channel='chrome',headless=True)
        cases=[('alternative','cv16','cv16:5','Aš truputį kalbu.'),('nearly-alternative','cv16','cv16:5','As truputi kalbu.'),('nearly-context','cv16','cv16:3','As mokausi.'),('nearly-canonical','cv0','cv0:9','Prasau!'),('legacy-model','cv16','cv16:5',None),('new-context-model','cv16','cv16:25','Iki!')]
        for mode,owner,id,text in cases:
            print('Checking history '+mode,flush=True)
            c=browser.new_context(service_workers='block',viewport={'width':390,'height':844});p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.goto(f'http://127.0.0.1:{server.server_port}/?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED);p.evaluate(SETUP,{'owner':owner,'id':id,'empty':mode=='new-context-model'});p.locator('#cin').wait_for()
            if mode=='legacy-model':
                before=p.evaluate('JSON.stringify({items:S.items,replies:S.replies})')
                p.evaluate("""id=>{const c=CV.c,K=cvKeys(c),ln=BYID[id],saved=cvSaved();saved.i=CV.i+1;saved.played=[[K.r.get(ln),true,'type']];saved.attemptVersion=2;saved.pendingAttempts={};localStorage.setItem(CVKEY,JSON.stringify(saved));}""",id)
            else:
                p.locator('#cin').fill(text);p.locator('#btn-check').click();p.wait_for_function('!!document.querySelector("#cin")?.disabled')
                saved=p.evaluate('cvSaved()');record=next(row for row in saved['played'] if row[0]=='b'+id.split(':')[1]);assert record[3]==text
                if mode.startswith('nearly'):assert record[4]=='nearly'
                if mode=='new-context-model':assert record[1] is True and record[5:7]==[True,True] and record[7]=='typed'
                words=p.evaluate('JSON.stringify(S.items)');logs=p.evaluate('reviewLogSince(0)')
            p.reload();ready(p)
            if p.evaluate('(owner)=>!!cvSaved()&&(!CV||CV.c.id!==owner)',owner):p.evaluate("owner=>startConv(owner,'text',null,cvSaved())",owner)
            if mode=='legacy-model':
                assert p.evaluate('JSON.stringify({items:S.items,replies:S.replies})')==before
                assert 'Saved model reply' in p.locator('#msgs').inner_text()
            else:
                assert p.evaluate('JSON.stringify(S.items)')==words and p.evaluate('reviewLogSince(0)')==logs
                actual=p.evaluate("id=>CV.played.find(x=>x.ln.id===id)",id);assert actual['said']==text
                if mode=='new-context-model':assert p.evaluate('S.replies["cv16:25"].lvl===3&&!S.replies["cv16:25"].fs')
                else:
                    assert text in p.locator('#msgs .msg.me .lt').all_text_contents(),'Actual wording silently expanded'
                    if mode.startswith('nearly'):
                        assert actual['tag']=='nearly' and 'Nearly' in p.locator('#msgs').inner_text()
                        bubble=p.locator('#msgs .msg.me').filter(has=p.locator('.lt',has_text=text)).last
                        if mode=='nearly-context':
                            assert 'Nieko' not in bubble.inner_text() and 'ypatingo' not in bubble.inner_text()
                            assert bubble.locator('.tr').inner_text()=="I'm learning."
                            assert p.evaluate('value=>norm(value)',actual['matched'])=='aš mokausi'
                        if mode=='nearly-alternative':
                            assert 'lietuviškai' not in bubble.inner_text().lower() and 'lithuanian' not in bubble.locator('.tr').inner_text().lower()
            assert not errors,errors;reports.append({'mode':mode,'owner':owner,'reply':id,'actual_text':text,'passed':True});c.close()
        browser.close()
    finally:server.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in hashes}
    (OUT/'history-verification.json').write_text(json.dumps({'passed':True,'release':RELEASE,'sources_sha256':hashes,'cases':reports,'limits':['Older model-only tuples cannot recover wording that was never saved; they are labelled as models.','An independently typed contextual response seeds reply practice using the existing stage rules; it does not credit omitted vocabulary.','These software fixtures do not establish language ability.']},ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps({'passed':True,'history_cases':len(reports)}))
if __name__=='__main__':main()
