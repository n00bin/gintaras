"""Exhaustive source-bound preparation controls and independent progress protection."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_quick_chat_help_resume import ready
OUT=ROOT/('output/partner-preparation-'+RELEASE);OUT.mkdir(parents=True,exist_ok=True)
RUN="""g=>{S.me={g,name:'',from:'us'};personalise();S.vocTip=true;S.convs={};S.items={};for(const i of ITEMS)S.items[i.id]={seen:true,intro:1,lvl:3,st:3};WORD_ITEMS=null;wordLvl('');const cards=Object.values(replyCards()),before=JSON.stringify(S),records=WordamiPartnerPreparation.records(),checked=[];
for(const e of records){const c=CONVS.find(c=>c.id===e.owner),ln=c.all.find(l=>l.id===e.line);if(!norm(ln.lt).split(' ').includes(e.form))continue;CV={c};if(!partnerPreparation(e.form,c,e.line))throw Error('Missing source '+e.line+' '+e.form);if(conversationGlossKnown(e.form,c,e.line))throw Error('Untaught exposure '+e.line);if(e.kind!=='greeting'&&WORD_ITEMS[e.form]?.length)continue;if(e.kind!=='greeting'&&newGloss(e.form,c,e.line)!==e.meaning)throw Error('Gloss '+e.form);checked.push(e);}
if(JSON.stringify(S)!==before)throw Error('Preparation lookup mutated saved state');const heldBefore=cards.filter(k=>!qcReady(k.id)).length;for(const c of CONVS)S.convs[c.id]={done:true,text:true,speak:true};const completed=JSON.stringify(S),held=cards.filter(k=>!qcReady(k.id)).map(k=>({id:k.id,unknown:newInLine(k.they.lt,k.c,k.they.id)}));for(const e of checked){const c=CONVS.find(c=>c.id===e.owner);CV={c};if(!conversationGlossKnown(e.form,c,e.line))throw Error('Completed source still held '+e.form);if(e.kind!=='greeting'&&knownWord(e.form))throw Error('Vocabulary mastery fabricated '+e.form);if(partnerPreparation(e.form,c,'cv999:0'))throw Error('Foreign line exemption');}
if(JSON.stringify(S)!==completed)throw Error('Completed lookup mutated saved state');CV=null;return{g,cards:cards.length,heldBefore,held,checked:checked.length};}"""
GREETING="""g=>{S.me={g};personalise();S.convs={};S.vocTip=true;S.items={};for(const i of ITEMS)S.items[i.id]={seen:true,intro:1,lvl:3,st:3};WORD_ITEMS=null;wordLvl('');const c=CONVS.find(c=>c.id==='cv10'),ln=c.all.find(l=>l.id==='cv10:3'),form=g==='f'?'sveika':'sveikas';CV={c};if(!newInLine(ln.lt,c,ln.id).map(norm).includes(form))throw Error('Health card bypassed greeting');const gloss=newGloss(form,c,ln.id);if(gloss!==(g==='f'?'hi (said to a woman)':'hi (said to a man)'))throw Error(gloss);if(!chatNewWords(c).some(pair=>pair[1]===gloss))throw Error('Intro greeting gloss');if(!theirLine(ln).includes(gloss))throw Error('Tapped greeting gloss');const healthy=BYID['u57e-1:3'];delete S.items[healthy.id];WORD_ITEMS=null;wordLvl('');S.convs[c.id]={text:true};if(newInLine(ln.lt,c,ln.id).map(norm).includes(form))throw Error('Completed greeting held');if(S.items[healthy.id]||knownWord('sveikas'))throw Error('Greeting taught healthy');return{g,gloss,passed:true};}"""
def main():
    files=['index.html','sw.js','lithuanian-partner-preparation.js','lang/lt.js','lang/es.js'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
    old=(ROOT/'output/reference-snapshot-3.169/index.html').read_text(encoding='utf8');new=(ROOT/'index.html').read_text(encoding='utf8')
    for start,end in [('const CAN_LVL=','let canAll=false;'),('const FW=','/* Every answer is logged'),('function grade(','/* Answers are saved')]:assert old[old.index(start):old.index(end)]==new[new.index(start):new.index(end)],start
    for f in ['lang/lt.js','lang/es.js','course-path.js','learning-design.js','lithuanian-dialogue-context.js']:assert (ROOT/f).read_bytes()==(ROOT/'output/reference-snapshot-3.169'/f).read_bytes(),f
    manifest=json.loads((ROOT/'output/partner-preparation-candidate/manifest.json').read_text(encoding='utf8'))
    assert len(manifest['entries'])==312
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start();rows=[]
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True);ctx=b.new_context(service_workers='block');p=ctx.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.goto(f'http://127.0.0.1:{s.server_port}/?lang=lt');ready(p)
        for g in ['m','f']:
            got=p.evaluate(RUN,g);assert got['cards']==505 and not got['held'],got;rows.append(got)
            rows.append(p.evaluate(GREETING,g))
        # Finite registry and card gate negatives, including a newly appended ordinary form.
        negatives=p.evaluate("""()=>{S.me={g:'m'};personalise();const c=CONVS.find(c=>c.id==='cv23'),ln=c.all.find(l=>l.id==='cv23:6');CV={c};S.convs[c.id]={done:true};WORD_ITEMS=null;wordLvl('');const was=ln.lt;try{ln.lt+=' bandymozodis';if(!newInLine(ln.lt,c,ln.id).map(norm).includes('bandymozodis'))throw Error('Unknown released');}finally{ln.lt=was;}if(conversationGlossKnown('minučių',c,'cv23:0'))throw Error('Other line released');delete S.convs[c.id];if(conversationGlossKnown('minučių',c,ln.id))throw Error('Other chapter completion released');S.items={};WORD_ITEMS=null;wordLvl('');S.convs[c.id]={text:true};if(qcReady('cv23:7'))throw Error('Untaught card words released');return{case:'unknown-other-line-other-chapter-and-untaught-card-gates',passed:true};}""")
        rows.append(negatives);assert not errors,errors;ctx.close()
        ctx=b.new_context(service_workers='block');p=ctx.new_page();p.goto(f'http://127.0.0.1:{s.server_port}/?lang=es');ready(p)
        assert p.evaluate("WordamiPartnerPreparation.get('es','cv10','cv10:3','sveikas')===null")
        rows.append(dict(case='spanish-isolation',passed=True));ctx.close();b.close()
    finally:s.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
    (OUT/'verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,cases=rows,registry=manifest['counts'],limits=['Synthetic complete-card/chapter fixtures verify preparation gates, not acquired proficiency.','Existing chapter completion counts exposure to source-listed definitions; no vocabulary or CEFR awards are created.']),ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,cases=len(rows),profiles=rows[:4])))
if __name__=='__main__':main()


