"""Product alt stays equivalent to visible cues without future-answer review notes."""
import hashlib,http.server,json,subprocess,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_luggage_family_context import ROOT,OUT,Quiet,SETUP,ready,FOUNDATIONS_SEED
CASES=[('cv12','cv12:12','jacket-price-v2',['100','hundred'],None),('cv21','cv21:14','hurry-cafe-time-question-v1',['12:30','12:00','twelve'],None),('cv25','cv25:7','family-phone-woman-name-v2',['Gintarė','Kaunas'],None),('cv11','cv11:1','wake-seven-v2',[],'Seven'),('cv5','cv5:5','two-kg-apples-v2',[],'2 kg'),('cv12','cv12:6','medium-jacket-v1',[],'M size'),('cv20','cv20:9','pay-ten-v1',[],'Ten-euro')]
def main():
 catalog=json.loads(subprocess.check_output(['node','tools/check_dialogue_alt_text.js'],cwd=ROOT).decode('utf8'));assert catalog['passed'] and catalog['cues']==118;files=['index.html','sw.js','lithuanian-dialogue-context.js','tools/dialogue_cue_alt_text.json'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files};rows=[]
 s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start()
 try:
  with sync_playwright() as w:
   b=w.chromium.launch(channel='chrome',headless=True);c=b.new_context(service_workers='block');p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.goto(f'http://127.0.0.1:{s.server_port}/?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
   for owner,id,key,hidden,wanted in CASES:
    p.evaluate(SETUP,dict(owner=owner,id=id,quick=True,ear=True));p.locator('#cin').wait_for();image=p.locator('#msgs .lv-pics img').last;alt=image.get_attribute('alt');expected=p.evaluate("key=>WordamiDialogueCues.image('dialogue:'+key,S.me.g).alt",key);assert alt==expected,dict(id=id,alt=alt,expected=expected);assert not any(x.lower() in alt.lower() for x in hidden),dict(id=id,alt=alt)
    if wanted:assert wanted.lower() in alt.lower(),dict(id=id,alt=alt)
    snapshot=p.locator('#msgs').aria_snapshot();assert alt in snapshot,dict(id=id,alt=alt,snapshot=snapshot);p.screenshot(path=str(OUT/('alt-'+id.replace(':','-')+'.png')));rows.append(dict(id=id,alt=alt,assigned_fact=wanted,passed=True))
   c.close();assert not errors,errors;b.close()
 finally:s.shutdown()
 assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
 (OUT/'alt-verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,catalog=catalog,cases=rows,limits=['Browser DOM and Playwright accessibility snapshots, not actual screen-reader speech or whole accessibility conformance.','Three future-answer leaks and four assigned-outgoing-fact controls; cue semantics retain their own art/context requirements.','Static packaging preflight enforces explicit curated alternatives for each registered cue and both gender bindings.']),ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,catalog=catalog,ui_cases=len(rows))))
if __name__=='__main__':main()
