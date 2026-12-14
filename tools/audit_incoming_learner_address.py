"""Inventory learner-addressed native questions across the Lithuanian reference."""
import hashlib,http.server,json,re,sys,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_moving_shopping_context import ROOT,Quiet,ready

def main():
 release=re.search(r"APP_RELEASE='([^']+)'",(ROOT/'index.html').read_text(encoding='utf8')).group(1)
 files=['index.html','lang/lt.js','lithuanian-dialogue-audio.js'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
 s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start()
 try:
  with sync_playwright() as w:
   b=w.chromium.launch(channel='chrome',headless=True);c=b.new_context(service_workers='block');p=c.new_page();p.goto(f'http://127.0.0.1:{s.server_port}/?lang=lt');ready(p);profiles={}
   for g in ['m','f']:
    profiles[g]=p.evaluate("""a=>{S.me={g:a.g,name:'Ava',from:'ca',job:'teacher'};personalise();return CONVS.flatMap(c=>c.all.filter(l=>l.kind==='p'&&l.lt&&(a.all||/\\b(?:you|your)\\b/i.test(l.en||'')||l.lt.split(/[\\s.,!?;:]+/u).some(w=>['tu','jūs'].includes(w.toLowerCase())))).map(l=>({id:l.id,owner:c.id,speaker:c.cast[l.who].name,voice:castVoice(c.cast[l.who]),source:l.lt0||l.lt,lt:l.lt,en:l.en,audio:l.au||l.id,url:audioAt(l.id,castVoice(c.cast[l.who]))})));}""",dict(g=g,all='--all' in sys.argv))
   c.close();b.close()
 finally:s.shutdown()
 males={l['id']:l for l in profiles['m']};rows=[]
 for female in profiles['f']:
  male=males[female['id']];rows.append(dict(id=female['id'],owner=female['owner'],speaker=female['speaker'],voice=female['voice'],en=female['en'],male=male['lt'],female=female['lt'],male_audio=male['audio'],female_audio=female['audio'],changed=male['lt']!=female['lt']))
 assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
 stem='incoming-all-partner-lines-' if '--all' in sys.argv else 'incoming-learner-address-'
 out=ROOT/('output/'+stem+release+'.json');assert not out.exists();out.write_text(json.dumps(dict(status='INVENTORY_REQUIRES_SEMANTIC_REVIEW',release=release,sources_sha256=hashes,scope='All authored incoming partner lines under two saved-profile fixtures.' if '--all' in sys.argv else 'English you/your and explicit Lithuanian tu/jūs candidates.',lines=rows,limits=['Two profile fixtures, not proof of every country/job/name and implicit discourse combination.','A changed or unchanged line is not automatically a defect; noun agreement, named third parties, politeness and plurality require source-context review.','Source/URL comparisons do not certify spoken acoustic content.']),ensure_ascii=False,indent=2)+'\n',encoding='utf8')
 print(json.dumps(dict(lines=len(rows),changed=[r['id'] for r in rows if r['changed']],output=out.relative_to(ROOT).as_posix())))

if __name__=='__main__':main()
