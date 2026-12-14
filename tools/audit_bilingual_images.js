// Snapshot current mappings and scene coverage. This is evidence, not visual approval.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const root=path.resolve(__dirname,'..'),out=path.join(root,'output/bilingual-image-audit-3.193');
fs.mkdirSync(out,{recursive:true});
require(path.join(root,'learner-art.js'));
const assets=new Map(),languages={};
function add(file,use){
  if(!assets.has(file))assets.set(file,{file,exists:fs.existsSync(path.join(root,file)),uses:[]});
  assets.get(file).uses.push(use);
}
for(const lang of ['lt','es']){
  const c={};
  new Function('c','function esc(s){return s};function norm(s){return s.toLowerCase().trim()};'+fs.readFileSync(path.join(root,'lang',lang+'.js'),'utf8')+';Object.assign(c,{LANG,CONVS,CONV_BY,ITEMS,picFor,PICTURE_ASSETS,CAST_PICTURES,LEARNER_PICTURE,SPANISH_FEMALE_SELF_ART:typeof SPANISH_FEMALE_SELF_ART==="undefined"?{}:SPANISH_FEMALE_SELF_ART,SPANISH_MALE_SELF_ART:typeof SPANISH_MALE_SELF_ART==="undefined"?{}:SPANISH_MALE_SELF_ART});if(c.LANG.code==="lt"){globalThis.LANG=c.LANG;globalThis.CONV_BY=c.CONV_BY;}')(c);
  if(lang==='lt'){
    require(path.join(root,'lithuanian-dialogue-context.js'));
    for(const k of ['LANG','CONV_BY'])delete globalThis[k];
  }
  const items=c.ITEMS.map(i=>({id:i.id,word:i.lt,en:i.en,unit:i.unit.id,picture:c.picFor(i.lt)||''}));
  for(const i of items)if(i.picture.startsWith('art'))add('pics/'+i.picture+'.webp',{lang,type:'vocabulary',...i});
  for(const [word,picture] of Object.entries(c.PICTURE_ASSETS))if(!items.some(i=>i.word===word))add('pics/'+picture+'.webp',{lang,type:'mapping-only',word});
  for(const [name,picture] of Object.entries({...c.CAST_PICTURES,'Default learner':c.LEARNER_PICTURE}))add('pics/'+picture+'.webp',{lang,type:'portrait',word:name});
  for(const [word,picture] of Object.entries(c.SPANISH_FEMALE_SELF_ART||{}))add('pics/'+picture+'.webp',{lang,type:'learner-profile-variant',profile:'f',word});
  for(const [word,picture] of Object.entries(c.SPANISH_MALE_SELF_ART||{}))add('pics/'+picture+'.webp',{lang,type:'learner-profile-variant',profile:'m',word});
  const conversations=c.CONVS.map(conv=>{
    const lines=conv.all.map(l=>({id:l.id,kind:l.kind,text:l.text||l.en||'',word:l.lt,pics:l.pics,options:l.kind==='a'?l.opts:undefined}));
    function picture(n,where,g='m'){
      const resolved=globalThis.WordamiDialogueCues?.image(n,g);
      const scene=typeof n==='string'&&n.startsWith('dialogue:')?n.slice(9):n;
      const learner=globalThis.WordamiLearnerArt?.scene(scene,g)||scene;
      const file=resolved?.file||('pics/art-v2/'+learner+'.webp');
      add(file,{lang,type:'conversation',conversation:conv.id,profile:g,alt:resolved?.alt,...where});
    }
    for(const g of ['m','f'])for(const n of conv.live?.pics||[])picture(n,{text:conv.live.open},g);
    for(const g of ['m','f'])for(const [id,beat] of Object.entries(conv.live?.beats||{}))for(const n of beat[0])picture(n,{id,text:beat[1]},g);
    for(const g of ['m','f'])for(const [id,beat] of Object.entries(conv.live?.replyBeats||{}))for(const n of beat[0])picture(n,{id,text:beat[1],stage:'reply-hint'},g);
    for(const g of ['m','f'])for(const [id,beat] of Object.entries(conv.live?.storyReplyBeats||{}))for(const n of beat[0])picture(n,{id,text:beat[1],stage:'story-reply-hint'},g);
    for(const [id,choice] of Object.entries(conv.live?.choiceVisuals||{}))for(const option of choice.options||[]){
      for(const match of option.html.matchAll(/href=["']([^"']+\.webp)["']/g)){
        const file=match[1].startsWith('pics/')?match[1]:'pics/art-v2/'+match[1];
        if(file.startsWith('pics/art-v2/'))add(file,{lang,type:'image-choice',conversation:conv.id,id,alt:option.label,goal:option.context});
      }
    }
    for(const l of lines)for(const g of ['m','f']){for(const n of l.pics||[])picture(n,{id:l.id,text:l.text},g);for(const op of l.options||[]){picture(op.pic,{id:l.id,text:op.label},g);for(const n of op.pics||[])picture(n,{id:l.id,text:op.then},g);}}
    return {id:conv.id,title:conv.title,scene:conv.scene,cast:conv.cast,live:!!conv.live,beatCount:Object.keys(conv.live?.beats||{}).length,lines,picturePanels:lines.filter(l=>l.pics?.length).length};
  });
  const coverage={};for(const i of items){const kind=i.picture.startsWith('art')?'raster':i.picture.startsWith('#')?'text-tile':i.picture?'emoji-or-code':'no-picture';coverage[kind]=(coverage[kind]||0)+1;}
  languages[lang]={coverage,items,conversations};
}
// Literal references in application modules, including optional activities and offline lists.
const names=new Set(fs.readdirSync(path.join(root,'pics/art-v2')).filter(n=>n.endsWith('.webp')).map(n=>n.slice(0,-5)));
for(const file of fs.readdirSync(root).filter(n=>n.endsWith('.js')||n==='index.html')){
  if(file==='avatars.js')continue;
  const source=fs.readFileSync(path.join(root,file),'utf8');
  for(const match of source.matchAll(/['"]([^'"\r\n]+)['"]/g)){
    const value=match[1];
    if(names.has(value))add('pics/art-v2/'+value+'.webp',{type:'application-literal',source:file});
    else if(/^pics\/(?:art-v2|ami)\/[\w-]+\.webp$/.test(value))add(value,{type:'application-literal',source:file});
  }
}
for(const dir of ['faces','ami'])for(const name of fs.readdirSync(path.join(root,'pics',dir)).filter(n=>n.endsWith('.webp')))add('pics/'+dir+'/'+name,{type:dir==='faces'?'selectable-avatar':'mascot'});
for(const a of assets.values())if(a.exists){const bytes=fs.readFileSync(path.join(root,a.file));a.sha256=crypto.createHash('sha256').update(bytes).digest('hex');}
const result={date:'2026-12-13',scope:'Runtime language mappings and conversation context for lt/es, choice and reply cues, vocabulary, portraits, application literals, selectable raster avatars and mascot poses. Historic unreferenced files excluded.',languages,assets:[...assets.values()]};
fs.writeFileSync(path.join(out,'inventory.json'),JSON.stringify(result,null,2)+'\n');
console.log(JSON.stringify({languages:Object.fromEntries(Object.entries(languages).map(([l,d])=>[l,{coverage:d.coverage,conversations:d.conversations.length,illustratedConversations:d.conversations.filter(c=>c.live||c.picturePanels).map(c=>c.id)}])),assets:assets.size,missing:result.assets.filter(a=>!a.exists).map(a=>a.file)},null,2));
