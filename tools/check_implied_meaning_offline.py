"""Actual cached scripts/audio plus bounded routing of the three source examples."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_quick_chat_help_resume import ready
from check_implied_meaning import CURRENT
from curriculum_fixtures import FOUNDATIONS_SEED
IDS=['u221a-1:1','u221a-1:2','u221a-2:4']
def main():
    files=['index.html','sw.js','implied-meaning-content.js','implied-meaning.js'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files};out=ROOT/('output/implied-meaning-'+RELEASE);out.mkdir(parents=True,exist_ok=True)
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start()
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True);c=b.new_context(viewport={'width':390,'height':844});p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.goto(f'http://127.0.0.1:{server.server_port}/?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED);p.evaluate('S.sound=true;save()');p.wait_for_function('!!navigator.serviceWorker.controller',timeout=60000)
        cached=p.evaluate("""async()=>{await navigator.serviceWorker.ready;const fs=['implied-meaning-content.js','implied-meaning.js'],rows=[];for(const f of fs){const r=await caches.match(new URL(f,location.href));if(!r)throw Error('missing script '+f);rows.push({file:f,text:await r.text()});}const ids=[...WordamiImpliedMeaningContent.groups.map(g=>g.cardId),WordamiImpliedMeaningContent.contrast.directCardId,WordamiImpliedMeaningContent.contrast.positiveCardId],urls=[...new Set(ids.map(id=>audioUrl('ona',unitOf(BYID[id].au||id))))];for(const u of urls){const r=await fetch(u);if(!r.ok)throw Error('audio '+r.status);await r.arrayBuffer();}return {scripts:rows,audioUrls:urls};}""")
        for row in cached['scripts']:assert hashlib.sha256(row['text'].encode('utf8')).hexdigest()==hashes[row['file']]
        p.wait_for_function('async urls=>(await Promise.all(urls.map(u=>caches.match(u)))).every(Boolean)',arg=cached['audioUrls'])
        protected=p.evaluate('JSON.stringify({items:S.items,lessons:S.lessons,convs:S.convs,xp:S.xp,replies:S.replies})');c.set_offline(True);p.reload();ready(p);p.evaluate('WordamiImpliedMeaning.open()');d=p.locator('#a1-practice');d.get_by_role('button',name='Try changing situations',exact=True).click()
        # Exercise the first genuine listening task while fully offline.
        for _ in range(12):
            cur=p.evaluate(CURRENT)
            if cur['t']['mode']=='listening':
                d.get_by_role('button',name='Play the message',exact=True).click();p.wait_for_function("[...document.querySelectorAll('.implied-options button')].every(b=>!b.disabled)",timeout=30000);d.get_by_role('button',name=cur['label'],exact=True).click();break
            d.get_by_role('button',name=cur['label'],exact=True).click();d.get_by_role('button',name='Continue',exact=True).click()
        assert protected==p.evaluate('JSON.stringify({items:S.items,lessons:S.lessons,convs:S.convs,xp:S.xp,replies:S.replies})')
        routing=p.evaluate("""ids=>{Q={mode:'review'};return ids.map(id=>{const item=BYID[id],converted=['type','build','tiles','speak','dictate'].map(type=>contextualExercise({type,item})),gaps=Array.from({length:40},()=>clozePick(item));const reading=contextualExercise({type:'mc_lt_en',item});Q={mode:'later'};const spoken=contextualExercise({type:'speak',item},true);Q={mode:'review'};return {id,contextual:contextualPassage(item),bounded:converted.every(e=>['contextual_gap','contextual_meaning'].includes(e.method)),uniqueGaps:gaps.every(g=>g&&item.lt.split(' ').filter(w=>norm(w.replace(/[.,!?¿¡…–]/g,''))===norm(g.word)).length===1),reading:reading.method,spoken:spoken.method};});}""",IDS)
        assert all(r['contextual'] and r['bounded'] and r['uniqueGaps'] and r['reading']=='contextual_meaning' and r['spoken']=='contextual_read_aloud' for r in routing),routing
        d.screenshot(path=str(out/'offline-context-message.png'));assert not errors,errors;c.close();b.close()
    finally:server.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
    (out/'offline-verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,cached_scripts=[r['file'] for r in cached['scripts']],cached_audio_urls=cached['audioUrls'],real_offline_listening_completed=True,bounded_source_routes=routing,core_unchanged=True,limits=['Synthetic prerequisites and source-known answers; not human comprehension or pronunciation evidence.','All old CEFR and memory data remain unchanged; bounded source practice does not itself verify implied meaning.']),ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,cached_scripts=2,audio_units=len(cached['audioUrls']),bounded_sources=3)))
if __name__=='__main__':main()
