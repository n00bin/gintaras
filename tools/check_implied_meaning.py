"""Context/counterexample tasks, real audio gates and saved work; not human comprehension evidence."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_quick_chat_help_resume import ready
from curriculum_fixtures import FOUNDATIONS_SEED
KEY='wordami.implied-meaning.v1.lt'
CURRENT="""()=>{const d=WordamiImpliedMeaning.progress(),v=d.visits.find(v=>v.id===d.active),i=v.plan.findIndex((t,i)=>!v.results[i]?.correct),t=v.plan[i],g=t&&WordamiImpliedMeaningContent.groups.find(g=>g.id===t.group);return {v,i,t,label:t?(t.intent==='unknown'?'There is not enough context to choose between sincere and ironic.':t.intent==='direct'?WordamiImpliedMeaningContent.contrast.directMeaning:t.message==='short-positive'?(t.intent==='literal'?'The speaker genuinely likes the situation.':'The positive words express dissatisfaction here.'):g[t.intent]):null};}"""
def prepare(p,url):
    p.goto(url);ready(p);p.wait_for_function('window.WordamiImpliedMeaning');p.evaluate(FOUNDATIONS_SEED);p.evaluate("S.sound=true;save();WordamiImpliedMeaning.open()")

def main():
    files=['index.html','sw.js','implied-meaning-content.js','implied-meaning.js','lang/lt.js','lang/es.js','learning-design.js'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files};rows=[]
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{server.server_port}/?lang=lt'
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True)
        c=b.new_context(service_workers='block',viewport={'width':320,'height':600});c.add_init_script('const NativeAudio=Audio;window.Audio=function(...a){const p=new NativeAudio(...a);p.playbackRate=4;return p;};window.Audio.prototype=NativeAudio.prototype;');p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.goto(url);ready(p);p.evaluate('WordamiImpliedMeaning.open()');d=p.locator('#a1-practice');assert d.get_by_role('button',name='Try changing situations',exact=True).count()==0
        p.evaluate(FOUNDATIONS_SEED);p.evaluate('S.sound=true;save();WordamiImpliedMeaning.open()');baseline=p.evaluate('JSON.stringify({items:S.items,lessons:S.lessons,convs:S.convs,xp:S.xp,replies:S.replies,checks:S.checks})')
        assert d.get_by_role('button',name='Try changing situations',exact=True).count()==1,d.inner_text();d.get_by_role('button',name='Try changing situations',exact=True).click();first=p.evaluate(CURRENT)['v']['plan']
        assert len(first)==12 and sum(t['intent']=='unknown' for t in first)==1 and sum(t.get('message')=='direct' for t in first)==3 and sum(t.get('message')=='short-positive' for t in first)==2
        for g in ['solution','certificate','wait']:
            assert {t['intent'] for t in first if t['group']==g and not t.get('message') and t['intent']!='unknown'}=={'literal','ironic'}
            ironic=next(t for t in first if t['group']==g and t['intent']=='ironic' and not t.get('message'));direct=next(t for t in first if t['group']==g and t['intent']=='direct');assert direct['variant']==ironic['variant'] and direct['mode']==ironic['mode']
        for index in range(12):
            cur=p.evaluate(CURRENT);assert cur['i']==index;print('Checking task',index,cur['t']['mode'],flush=True)
            assert d.locator('.implied-scene').evaluate('(n)=>n.scrollWidth<=n.clientWidth+1')
            if cur['t']['mode']=='listening':
                assert d.locator('.implied-quote').count()==0 and all(d.locator('.implied-options button').nth(i).is_disabled() for i in range(4));d.get_by_role('button',name='Play the message',exact=True).click();p.wait_for_function("[...document.querySelectorAll('.implied-options button')].every(b=>!b.disabled)",timeout=30000)
            if index==0:
                wrong=next(t for t in d.locator('.implied-options button').all_text_contents() if t!=cur['label']);d.get_by_role('button',name=wrong,exact=True).click();assert p.evaluate(CURRENT)['v']['results']['0']['tries']==1
                p.reload();ready(p);p.evaluate('WordamiImpliedMeaning.open()');d.get_by_role('button',name='Continue this practice set',exact=True).click();assert p.evaluate(CURRENT)['v']['results']['0']['tries']==1
            if index==1:d.get_by_role('button',name='Show the message and meaning guide',exact=True).click()
            d.get_by_role('button',name=cur['label'],exact=True).click();v=p.evaluate(CURRENT)['v'];result=v['results'][str(index)];assert result['correct'] and result['firstCorrect']==(index not in [0,1])
            if index==2:
                before=dict(result);d.get_by_role('button',name='Show the message and meaning guide',exact=True).click();assert p.evaluate(CURRENT)['v']['results']['2']==before
                p.reload();ready(p);p.evaluate('WordamiImpliedMeaning.open()');d.get_by_role('button',name='Continue this practice set',exact=True).click();continue
            d.get_by_role('button',name='Continue',exact=True).click()
        done=p.evaluate('WordamiImpliedMeaning.progress()');assert done['visits'][0]['completedAt'] and not p.evaluate('WordamiImpliedMeaning.laterCheck().due');assert baseline==p.evaluate('JSON.stringify({items:S.items,lessons:S.lessons,convs:S.convs,xp:S.xp,replies:S.replies,checks:S.checks})')
        p.evaluate("k=>{const d=JSON.parse(localStorage.getItem(k));d.visits[0].completedAt=new Date(Date.now()-25*3600000).toISOString();localStorage.setItem(k,JSON.stringify(d));}",KEY);p.reload();ready(p);p.evaluate('WordamiImpliedMeaning.open()');d.get_by_role('button',name='Try the later check',exact=True).click();second=p.evaluate(CURRENT)['v']['plan']
        for g in ['solution','certificate','wait']:
            a=next(t for t in first if t['group']==g and t['mode']=='reading' and t['intent']!='unknown' and not t.get('message'));s=next(t for t in second if t['group']==g and t['mode']=='reading' and t['intent']!='unknown' and not t.get('message'));assert a['intent']!=s['intent'] and a['variant']!=s['variant']
        raw=p.evaluate('k=>localStorage.getItem(k)',KEY);p.evaluate("k=>{const x=JSON.parse(localStorage.getItem(k));x.external='newer-tab';localStorage.setItem(k,JSON.stringify(x));}",KEY);external=p.evaluate('k=>localStorage.getItem(k)',KEY);d.get_by_role('button',name='Show the message and meaning guide',exact=True).click();assert p.evaluate('k=>localStorage.getItem(k)',KEY)==external and 'another tab' in d.inner_text()
        assert not errors,errors;rows.append({'full_twelve_task_set':True,'identical_scenes_require_different_message_interpretations':True,'short_positive_and_negative_controls':True,'actual_accelerated_course_audio':True,'miss_help_receipt_reload':True,'late_help_preserves_receipt':True,'same_utterance_both_intents':True,'later_roles_and_contexts_changed':True,'cross_tab_newer_data_preserved':True,'core_unchanged':True,'page_errors':errors});c.close()
        c=b.new_context(service_workers='block');p=c.new_page();prepare(p,url);legacy={'schema':1,'version':1,'visits':[{'id':'earlier-context-set','mode':'practice','startedAt':'2026-11-30T12:00:00Z','completedAt':'2026-11-30T12:10:00Z','plan':[{**t,'options':[o for o in t['options'] if o!='direct']} for t in first if not t.get('message')],'results':{}}],'active':'earlier-context-set'};assert len(legacy['visits'][0]['plan'])==7
        for i,t in enumerate(legacy['visits'][0]['plan']):legacy['visits'][0]['results'][str(i)]={'correct':True,'tries':1,'choice':t['intent'],'audioCompleted':t['mode']=='listening','firstCorrect':True}
        p.evaluate('([k,d])=>localStorage.setItem(k,JSON.stringify(d))',[KEY,legacy]);p.reload();ready(p);p.evaluate('WordamiImpliedMeaning.open()');assert 'earlier context practice set' in p.locator('#a1-practice').inner_text() and not p.evaluate('WordamiImpliedMeaning.laterCheck().due');p.locator('#a1-practice').get_by_role('button',name='Try changing situations',exact=True).click();migrated=p.evaluate('WordamiImpliedMeaning.progress()');assert migrated['version']==2 and migrated['visits'][0]==legacy['visits'][0] and len(migrated['visits'][1]['plan'])==12;rows.append({'legacy_seven_task_history_preserved_without_new_assessment_credit':True});c.close()
        c=b.new_context(service_workers='block');p=c.new_page();prepare(p,url);p.evaluate("()=>{const set=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){if(k==='wordami.implied-meaning.v1.lt')throw new DOMException('quota','QuotaExceededError');return set.call(this,k,v);};}");p.locator('#a1-practice').get_by_role('button',name='Try changing situations',exact=True).click();assert not p.evaluate('WordamiImpliedMeaning.progress().visits.length') and 'could not be saved' in p.locator('#a1-practice').inner_text();rows.append({'quota_failure_no_false_visit':True});c.close()
        c=b.new_context(service_workers='block');p=c.new_page();p.goto(url);ready(p);p.evaluate('([k,v])=>localStorage.setItem(k,v)',[KEY,'{"schema":1,"version":1,"visits":[{}]}']);p.reload();ready(p);p.evaluate('WordamiImpliedMeaning.open()');assert 'could not be safely opened' in p.locator('#a1-practice').inner_text() and p.evaluate('k=>localStorage.getItem(k)',KEY)=='{"schema":1,"version":1,"visits":[{}]}';rows.append({'malformed_saved_work_preserved':True});c.close()
        c=b.new_context(service_workers='block');p=c.new_page();p.goto(url.replace('lang=lt','lang=es'));ready(p);assert p.evaluate("!window.WordamiImpliedMeaning&&!WordamiPracticeUI.topics().some(t=>t.title==='Read between the lines')");rows.append({'spanish_boundary':True});c.close();b.close()
    finally:server.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in hashes};out=ROOT/('output/implied-meaning-'+RELEASE);out.mkdir(parents=True,exist_ok=True);(out/'verification.json').write_text(json.dumps(dict(passed=True,release=RELEASE,sources_sha256=hashes,checks=rows,limits=['Synthetic prerequisites and source-known answers test flow, not human comprehension.','Real course recordings played at accelerated speed for gate testing; no tone, pronunciation or fluency assessment.']),ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps({'passed':True,'groups':len(rows)}))
if __name__=='__main__':main()
