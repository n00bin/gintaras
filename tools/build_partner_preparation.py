"""Extract source-listed, defined partner forms into a reviewable candidate; never award progress."""
import hashlib,http.server,json,threading
from functools import partial
from pathlib import Path
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet
from check_quick_chat_help_resume import ready
OUT=ROOT/'output/partner-preparation-candidate';OUT.mkdir(parents=True,exist_ok=True)
NAMES=['mantas','lukas','kauno','italiją','norvegija','italijoje','norvegijoje','latviją']
EXTRACT="""g=>{S.me={g,name:'',from:'us'};S.convs={};S.vocTip=true;personalise();S.items={};for(const i of ITEMS)S.items[i.id]={seen:true,intro:1,lvl:3,st:3};WORD_ITEMS=null;wordLvl('');const records=[],unknown=[];for(const k of Object.values(replyCards())){if(!k.they)continue;const c=k.c,line=k.they;CV={c};for(const token of newInLine(line.lt,c)){const w=norm(token);if(c.id==='cv10'&&line.id==='cv10:3'&&['sveikas','sveika'].includes(w))continue;const meaning=newGloss(token,c);if(!meaning||(WORD_ITEMS[w]||[]).length){unknown.push({owner:c.id,line:line.id,token,meaning,cardIds:(WORD_ITEMS[w]||[]).map(i=>i.id)});continue;}records.push({owner:c.id,line:line.id,form:w,meaning,source:WORDS[w]?'WORDS':'GLUE',profile:g});}if(c.id==='cv10'&&line.id==='cv10:3'){const w=g==='f'?'sveika':'sveikas';if(!/^Hi\\b/.test(line.en)||!norm(line.lt).split(' ').includes(w))throw Error('Greeting source changed');records.push({owner:c.id,line:line.id,form:w,meaning:g==='f'?'hi (said to a woman)':'hi (said to a man)',source:'authored greeting sense from this line’s Hi translation and saved recipient gender',profile:g,kind:'greeting'});}}CV=null;return{records,unknown};}"""

def main():
    hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in ['index.html','lang/lt.js','lang/es.js','lithuanian-dialogue-context.js']};rows=[];unknown=[]
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start()
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True);c=b.new_context(service_workers='block');p=c.new_page();p.goto(f'http://127.0.0.1:{s.server_port}/?lang=lt');ready(p)
        for g in ['m','f']:
            got=p.evaluate(EXTRACT,g);rows.extend(got['records']);unknown.extend(got['unknown'])
        c.close();b.close()
    finally:s.shutdown()
    assert not unknown,unknown
    entries={};provenance={}
    for row in rows:
        key=(row['line'],row['form']);kind=row.get('kind') or ('name' if row['form'] in NAMES else 'form');value=[row['meaning'],kind]
        if key in provenance:assert entries[row['line']][row['form']]==value,key
        entries.setdefault(row['line'],{})[row['form']]=value;provenance.setdefault(key,dict(row,kind=kind,profiles=[]))['profiles'].append(row['profile'])
    entries={k:dict(sorted(v.items())) for k,v in sorted(entries.items())};records=[dict(v,profiles=sorted(set(v['profiles']))) for _,v in sorted(provenance.items())]
    assert all(hashlib.sha256((ROOT/f).read_bytes()).hexdigest()==h for f,h in hashes.items())
    manifest=dict(schema=1,language='lt',sources_sha256=hashes,entries=records,counts=dict(entries=len(records),partner_lines=len(entries),conversations=len({r['owner'] for r in records}),forms=len({r['form'] for r in records})),review_status='candidate-awaiting-source-review',limits=['Existing WORDS/GLUE definitions are copied, not newly translated or certified.','Only the context-specific Sveikas/Sveika greeting definitions are corrected from the authored Hi line; the healthy card stays separate.','Registered source forms require completed chapter exposure and never create vocabulary records; ordinary card words retain their taught-card gate.'])
    (OUT/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    code="/* Source-bound Lithuanian partner preparation. Completed exposure is not vocabulary mastery. */\n(()=>{'use strict';\nconst entries="+json.dumps(entries,ensure_ascii=False,separators=(',',':'))+";\nfunction get(code,owner,lineId,word){if(code!=='lt'||typeof lineId!=='string'||lineId.split(':')[0]!==owner)return null;const e=entries[lineId]?.[word];return e?{meaning:e[0],kind:e[1]}:null;}\nconst records=()=>Object.entries(entries).flatMap(([line,words])=>Object.entries(words).map(([form,[meaning,kind]])=>({owner:line.split(':')[0],line,form,meaning,kind})));\nglobalThis.WordamiPartnerPreparation=Object.freeze({get,records});\n})();\n"
    (OUT/'lithuanian-partner-preparation.js').write_text(code,encoding='utf8');print(json.dumps(manifest['counts']))

if __name__=='__main__':main()
