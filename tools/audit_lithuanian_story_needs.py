"""Current runtime story/action cue census; candidates are not automatic art failures."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_quick_chat_help_resume import ready

def main():
    files=['index.html','lang/lt.js','lithuanian-learner-art.js','lithuanian-stairwell-story.js','lithuanian-river-story.js','lithuanian-language-evening-story.js','lithuanian-dialogue-context.js','function-word-cues.js']
    hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start()
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True);c=b.new_context(service_workers='block');p=c.new_page();p.goto(f'http://127.0.0.1:{s.server_port}/?lang=lt');ready(p)
        data=p.evaluate("""()=>({conversations:CONVS.map(c=>({id:c.id,title:c.title,scene:c.scene,cast:c.cast,live:!!c.live,open:c.live?.open,beats:Object.keys(c.live?.beats||{}),panels:c.all.filter(l=>l.pics?.length).map(l=>({id:l.id,pics:l.pics})),actions:c.all.filter(l=>l.kind==='t'||l.kind==='a').map(l=>({id:l.id,kind:l.kind,text:l.text,options:l.opts?.map(o=>({label:o.label,then:o.then,pic:o.pic,pics:o.pics}))})),lines:c.all.filter(l=>l.kind==='m').map(l=>({id:l.id,lt:l.lt,en:l.en}))})),object_reuse:ITEMS.map(i=>({id:i.id,lt:i.lt,en:i.en,picture:picFor(i.lt)})).filter(i=>/\\b(water|passport|suitcase|telephone|ticket)\\b/.test((i.picture||'').replace(/[-/]/g,' '))&&i.lt.split(' ').length>1)})""")
        data['path_conversations']=p.evaluate("PATH.filter(id=>CONV_BY[id]).map(id=>({id,title:CONV_BY[id].title,reviewedPresentation:!!CONV_BY[id].live}))")
        data['presentation_types']=p.evaluate("Object.fromEntries(CONVS.map(c=>[c.id,c.__dialogueContext?'context-cues':c.live?'storybook':c.all.some(l=>l.pics?.length)?'illustrated-context':'plain']))")
        data['quick_picture_coverage']=p.evaluate("()=>{const all=Object.values(replyCards()),supported=all.filter(k=>qcPictureCue(k));return {total:all.length,supported:supported.length,chapters:[...new Set(supported.map(k=>k.c.id))],scope:'Metadata coverage only, not image semantics or teaching approval.'};}")
        data['generic_object_uses']=p.evaluate("""()=>Object.values(BYID).filter(i=>typeof i.lt==='string').map(i=>({id:i.id,lt:i.lt,en:i.en,kind:i.kind||'word',picture:picFor(i.lt)})).filter(i=>/^art(?:-v2)?\\/(water|passport|suitcase|telephone|ticket)$/.test(i.picture||''))""")
        c.close();b.close()
    finally:s.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
    data.update(release=RELEASE,sources_sha256=hashes,limits=['Runtime coverage census only; no new visual approval, native review or automatic image-failure classification.','A conversation without a storyboard is not by itself a defect. Review action and role distinctions against the learning goal.'])
    out=ROOT/('output/story-needs-'+RELEASE);out.mkdir(parents=True,exist_ok=True);(out/'census.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps(dict(conversations=len(data['conversations']),storybook_conversations=[id for id,kind in data['presentation_types'].items() if kind=='storybook'],context_cue_conversations=[id for id,kind in data['presentation_types'].items() if kind=='context-cues'],generic_object_uses=data['generic_object_uses']),ensure_ascii=True))

if __name__=='__main__':main()
