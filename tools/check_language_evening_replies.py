"""Authored shorter replies accept the intent, credit only supplied words, and persist."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_quick_chat_help_resume import ready
from check_river_natural_replies import SETUP as RIVER_SETUP,snap
from curriculum_fixtures import FOUNDATIONS_SEED
SETUP=RIVER_SETUP.replace('cv16','cv17')

def main():
    files=['index.html','sw.js','lithuanian-language-evening-story.js'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files};rows=[]
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start()
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True);probe=b.new_page();probe.goto(f'http://127.0.0.1:{s.server_port}/?lang=lt');ready(probe)
        cases=probe.evaluate('Object.entries(CONV_BY.cv17.live.acceptedReplies).map(([id,replies])=>[id,replies[0]])');probe.close()
        for id,text in cases+[['cv17:13',"I don't understand."],['cv17:11o1','Taip.']]:
            negative=(id=='cv17:13' and text.startswith('I ')) or (id=='cv17:11o1' and text=='Taip.')
            print('Checking Laura reply '+id+(' negative' if negative else ''),flush=True)
            c=b.new_context(service_workers='block');p=c.new_page();p.goto(f'http://127.0.0.1:{s.server_port}/?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED);p.evaluate(SETUP,dict(id=id,quick=True));p.locator('#cin').wait_for()
            before=snap(p,id);actual=p.evaluate('text=>[...new Set(replyParts(text).map(p=>p.item.id))]',text)
            copied=p.evaluate("text=>!!CV.card.they&&(' '+norm(CV.card.they.lt)+' ').includes(' '+norm(text)+' ')",text)
            p.locator('#cin').fill(text);p.locator('#btn-check').click()
            after=snap(p,id)
            if negative:
                assert p.locator('#cin').is_enabled() and after['items']==before['items'] and after['reply']==before['reply'] and after['mistakes']==1
            else:
                assert after['graded']==1 and after['right']==1 and after['reply']['lvl']==4
                changed=[k for k in before['items'] if before['items'][k]!=after['items'][k]]
                assert set(changed)==(set() if copied else set(actual)),dict(id=id,actual=actual,changed=changed,copied=copied)
                assert p.evaluate('arg=>cvReplyTranslation(BYID[arg.id],arg.text)===CONV_BY.cv17.live.replyMeanings[arg.id]',dict(id=id,text=text))
                p.reload();ready(p);restored=snap(p,id)
                assert after['items']==restored['items'] and after['reply']==restored['reply'] and after['logs']==restored['logs']
            rows.append(dict(id=id,negative=negative,passed=True));c.close()
        b.close()
    finally:s.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
    out=ROOT/('output/language-evening-'+RELEASE);out.mkdir(parents=True,exist_ok=True)
    (out/'replies-verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,cases=rows,limits=['Synthetic taught/overdue prerequisites and typed responses; no native or spontaneous learner performance claim.','Finite authored alternatives supplement the original model; no general conversational grammar certification.']),indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,cases=len(rows))))

if __name__=='__main__':main()
