"""Schedule appropriate contextual responses while crediting only supplied vocabulary."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_quick_chat_help_resume import ready
from curriculum_fixtures import FOUNDATIONS_SEED
OUT=ROOT/('output/river-natural-'+RELEASE);OUT.mkdir(parents=True,exist_ok=True)
CASES=[('cv16:3','Aš mokausi.'),('cv16:7','Aš nelabai suprantu.'),('cv16:13','Taip, gerai.'),('cv16:19','Ačiū!'),('cv16:21','Ačiū!'),('cv16:25','Iki!')]
SETUP="""({id,quick})=>{const now=Date.now(),base=()=>({lvl:3,ok:7,bad:1,ivl:7,due:now-86400000,up:'2000-01-01',fs:{s:7,d:4,t:now-7*86400000,day:'2000-01-01'}});S.sound=false;S.autoNext=false;S.repliesSeeded=1;S.me={g:'f'};personalise();S.convs.cv16={};S.replies={[id]:base()};for(const i of ITEMS)S.items[i.id]={...base(),seen:true,intro:true,st:3,okD:'2000-01-01',okN:0};save();if(quick){showView('practice');renderQuick();startQuick(false);}else{const c=CONV_BY.cv16,K=cvKeys(c);startConv(c.id,'text',null,{id:c.id,mode:'text',i:c.lines.findIndex(l=>l.id===id),lines:c.lines.map(l=>K.r.get(l)),mistakes:0,turns:2,heard:0,peeks:0,played:[],startedAt:now});}}"""
def snap(p,id):return p.evaluate("""id=>({items:structuredClone(S.items),reply:structuredClone(S.replies[id]),logs:reviewLogSince(0),played:(CV?.played||[]).map(x=>({id:x.ln.id,res:x.res,said:x.said,tag:x.tag,contextReply:x.contextReply,contextSuccess:x.contextSuccess})),graded:CV?.graded,right:CV?.right,mistakes:CV?.mistakes})""",id)
def main():
    hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in ['index.html','sw.js','lithuanian-river-story.js']};reports=[]
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{server.server_port}/?lang=lt'
    try:
      with sync_playwright() as w:
        browser=w.chromium.launch(channel='chrome',headless=True)
        scenarios=[(id,text,quick,mode) for quick in [False,True] for id,text in CASES for mode in ['plain']]+[('cv16:3','Aš mokausi.',False,'shifted-slip'),('cv16:3','Aš mokausi.',True,'helped'),('cv16:3','Nieko ypatingo. Aš mokausi.',True,'canonical'),('cv16:3','Labas!',False,'negative'),('cv16:25','Labas!',True,'negative'),('cv16:3','Mokausi.',True,'elliptical'),('cv16:5','Aš truputį kalbu.',True,'elliptical'),('cv0:9','Prasau!',True,'accent')]
        for id,text,quick,mode in scenarios:
            print(f'Checking {id} '+('Quick ' if quick else 'story ')+mode,flush=True)
            c=browser.new_context(service_workers='block',viewport={'width':390,'height':844});p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.goto(url);ready(p);p.evaluate(FOUNDATIONS_SEED);p.evaluate(SETUP,{'id':id,'quick':quick});p.locator('#cin').wait_for()
            before=snap(p,id);credit_text='Prašau!' if mode=='accent' else text
            actual=p.evaluate('text=>[...new Set(replyParts(text).map(p=>p.item.id))]',credit_text)
            copied=p.evaluate("text=>{const t=CV.quick?CV.card.they:CV.prevP;return !!t&&(' '+norm(t.lt)+' ').includes(' '+norm(text)+' ');}",text)
            if mode=='shifted-slip':
                p.locator('#cin').fill('Nieko ypatingo. Aš');p.locator('#btn-check').click();assert p.evaluate('CV.mistakes')==1
                assert p.evaluate('cvSaved().pendingAttempts["cv16:3"].slips.includes(3)')
            if mode=='helped':p.locator('#turn [data-prompt]').click()
            p.locator('#cin').fill(text);p.locator('#btn-check').click()
            if mode=='negative':
                after=snap(p,id);assert p.locator('#cin').is_enabled() and after['items']==before['items'] and after['reply']==before['reply'] and after['mistakes']==1
                reports.append({'id':id,'quick':quick,'mode':mode,'passed':True});c.close();continue
            p.wait_for_function("document.querySelector('#cin')?.disabled||CV.played.length>0")
            accepted=snap(p,id)
            if quick:
                if mode=='helped':assert accepted['reply']['lvl']==2 and accepted['reply']['bad']==before['reply']['bad']+1 and accepted['right']==0
                else:assert accepted['reply']['lvl']==4 and accepted['reply']['bad']==before['reply']['bad'] and accepted['right']==1 and accepted['reply']['due']>before['reply']['due']
                assert accepted['graded']==1
            else:
                assert accepted['reply']==before['reply'],'Story reply grading should wait until completion'
                saved=p.evaluate('cvSaved()');entry=next(row for row in saved['played'] if row[0]==f'b{int(id.split(":")[1])}')
                assert entry[1]==(mode!='shifted-slip') and entry[3]==text and entry[5] is True and entry[6]==(mode=='plain') and entry[7]=='typed'
            changed=[k for k in before['items'] if before['items'][k]!=accepted['items'][k]]
            if mode=='helped' or copied:assert changed==[]
            else:
                assert set(changed)==set(actual),{'actual':actual,'changed':changed}
                for k in changed:
                    if mode=='shifted-slip':assert accepted['items'][k]['bad']==before['items'][k]['bad']+1 and accepted['items'][k]['lvl']==2
                    else:assert accepted['items'][k]['lvl']==4 and accepted['items'][k]['bad']==before['items'][k]['bad']
            # Immediate reload must preserve the actual word log/state and committed reply score.
            p.reload();ready(p)
            after=snap(p,id)
            assert after['items']==accepted['items']
            assert [x for x in after['logs'] if x[0]!=id]==[x for x in accepted['logs'] if x[0]!=id]
            if quick:
                assert after['reply']==accepted['reply'] and after['logs']==accepted['logs']
                if after.get('graded') is not None:assert after['graded']==1 and after['right']==(0 if mode=='helped' else 1)
                else:assert p.evaluate('!qcSaved()'),'Completed round receipt was not cleared'
                if mode!='helped':assert p.evaluate('id=>!dueReplies().includes(id)',id),'A valid response remains overdue solely for not copying the model'
            elif not quick:
                if p.evaluate('!!cvSaved()'):p.evaluate("startConv('cv16','text',null,cvSaved())")
                # History uses the saved actual utterance rather than the omitted model clauses.
                if p.locator('#stage .done').count():
                    assert next(x for x in after['played'] if x['id']==id)['said']==text
                    assert after['reply']['lvl']==4 and sum(x[0]==id and x[2]==3 for x in after['logs'])==1
                else:assert text in p.locator('#msgs .msg.me .lt').all_text_contents()
            assert not errors,errors;reports.append({'id':id,'quick':quick,'mode':mode,'supplied_vocabulary_ids':actual,'copied_partner_no_word_recall_credit':copied,'response_goal_scheduled':quick and mode!='helped' or id=='cv16:25','passed':True});c.close()
        browser.close()
    finally:server.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in hashes}
    (OUT/'verification.json').write_text(json.dumps({'passed':True,'release':RELEASE,'sources_sha256':hashes,'cases':reports,'limits':['Six authored context-specific shorter forms and existing elliptical/diacritic paths; not a general free-conversation evaluator.','Complete overdue-memory fixtures verify credit boundaries, not human language ability.','Reply scheduling tracks an appropriate response to the situation. Vocabulary review credits supplied tokens and withholds copied/omitted words.']},ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps({'passed':True,'cases':len(reports)}))
if __name__=='__main__':main()
