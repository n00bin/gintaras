"""Meaning-preserving orders pass; suitcase-role reversals cannot earn recall credit."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_luggage_family_context import ROOT,OUT,Quiet,SETUP,ready,FOUNDATIONS_SEED
from check_speech_recovery import SETUP as SPEAK_BASE,snap
from check_speech_answers import FAKE_SR
SPEAK=SPEAK_BASE.replace('cv16','cv24')
GOOD=['Ne, jis mėlynas. Mano lagaminas juodas.','Ne, jis mėlynas. Mano juodas lagaminas.','Ne, jis mėlynas. Juodas mano lagaminas.','Mano lagaminas juodas. Ne, jis mėlynas.','Ne jis mėlynas mano lagaminas juodas']
BAD=['Ne, jis juodas. Mano lagaminas mėlynas.','Ne, jis juodas. Mėlynas mano lagaminas.']
TYPO_GOOD='Ne, jis mėlynaz. Mano lagaminas juodas.'
TYPO_BAD='Ne, jis juodas. Mano lagaminas mėlynaz.'
TYPO_GOOD2='Mano lagaminas juodaz. Ne, jis mėlynas.'
TYPO_BAD2='Ne, jis juodaz. Mano lagaminas mėlynas.'
def main():
 files=['index.html','sw.js','lithuanian-dialogue-context.js','lang/lt.js','lang/es.js'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files};rows=[];old=(OUT/'pre-referent-repair-index.html').read_text(encoding='utf8');old_fixed=old[old.index('function fixedOk(g,t)'):old.index('function judgeTyped(')]
 s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{s.server_port}/'
 try:
  with sync_playwright() as w:
   b=w.chromium.launch(channel='chrome',headless=True)
   for lang in ['lt','es']:
    c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang='+lang);ready(p);p.evaluate(FOUNDATIONS_SEED)
    data=p.evaluate("""code=>{const current=fixedOk,previous=eval('('+code+')'),unique=xs=>[...new Map(xs.map(i=>[norm(i.lt),i])).values()],sources=unique(ITEMS.filter(i=>i.lt.split(' ').length>=3&&i.lt.split(' ').length<=12).slice(0,160).concat(CONVS.flatMap(c=>c.all.filter(l=>l.kind==='m'&&l.lt.split(' ').length>=3&&l.lt.split(' ').length<=12)).slice(0,160))).filter(i=>norm(i.lt)!==norm('Ne, jis mėlynas. Mano lagaminas juodas.')),cases=sources.flatMap(i=>{const a=i.lt.split(/\s+/);return [{id:i.id,target:i.lt,said:a.slice().reverse().join(' ')},{id:i.id,target:i.lt,said:a.slice(1).concat(a[0]).join(' ')}];});try{fixedOk=previous;const before=cases.map(x=>judgeTyped(x.said,[x.target]).ok);fixedOk=current;const after=cases.map(x=>judgeTyped(x.said,[x.target]).ok);return {samples:cases.length,changes:cases.flatMap((x,i)=>before[i]===after[i]?[]:[{id:x.id,before:before[i],after:after[i]}])};}finally{fixedOk=current;}}""",old_fixed);assert data['samples']>100 and not data['changes'],dict(lang=lang,**data);rows.append(dict(case='unrelated-existing-free-order-results-preserved',lang=lang,**data,passed=True));c.close()
   c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
   for quick in [False,True]:
    for text in GOOD+BAD+[TYPO_GOOD,TYPO_BAD,TYPO_GOOD2,TYPO_BAD2]:
     good=text in GOOD or text in [TYPO_GOOD,TYPO_GOOD2];p.evaluate(SETUP,dict(owner='cv24',id='cv24:8',quick=quick));p.locator('#cin').wait_for();before=p.evaluate('JSON.stringify(S.items)');reply=p.evaluate('JSON.stringify(S.replies)');score=p.evaluate('t=>matchScore(t,BYID["cv24:8"].lt)',text)
     if text in GOOD+BAD:assert (score>=.75)==good,dict(text=text,score=score)
     p.locator('#cin').fill(text);p.locator('#btn-check').click()
     if good:p.wait_for_function('CV.played.length>0');assert p.evaluate('CV.played[0].res===true')
     else:
      p.wait_for_timeout(400);assert p.evaluate('CV.played.length===0&&CV.mistakes===1');assert p.evaluate('JSON.stringify(S.items)')==before and p.evaluate('JSON.stringify(S.replies)')==reply;feedback=p.locator('#cmsg').inner_text();assert 'Keep each colour with its suitcase' in feedback and "part of it" not in feedback;p.screenshot(path=str(OUT/f'referent-rejected-{int(quick)}-{(BAD+[TYPO_BAD,TYPO_BAD2]).index(text)}.png'))
     rows.append(dict(case='meaning-preserving-order-or-reversed-role',quick=quick,text=text,expected=good,speech_token_score=score,passed=True))
   c.close()
   for mode,text,good in [('canonical',GOOD[0],True),('within-clause',GOOD[2],True),('reversed',BAD[0],False),('assisted',GOOD[0],False)]:
    c=b.new_context(service_workers='block');c.add_init_script(FAKE_SR);p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED);p.evaluate(SPEAK,dict(id='cv24:8',help=mode=='assisted'));p.locator('#mic').wait_for();before=snap(p);p.locator('#mic').click();p.evaluate('t=>testRecognizer.onresult({results:[[{transcript:t}]]})',text)
    if mode=='reversed':
     after=snap(p);assert before['items']==after['items'] and before['logs']==after['logs'] and before['i']==after['i'] and p.evaluate('CV.played.length')==0
    else:
     p.wait_for_function('CV.played.length>0');assert p.evaluate('CV.played[0].res')==good
     if not good:assert snap(p)['items']==before['items']
    rows.append(dict(case='actual-speech-callback-meaning-and-assistance',mode=mode,passed=True));c.close()
   b.close()
 finally:s.shutdown()
 assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
 (OUT/'referent-verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,cases=rows,limits=['Controlled source-bound semantic blocks; not a general natural-language meaning parser.','Synthetic recognizer callbacks exercise real speech scoring/UI, not human acoustic accuracy.','Differential short-phrase permutations check unchanged old grading outcomes elsewhere; they are not native approval of those permutations.']),ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,cases=len(rows))))
if __name__=='__main__':main()
