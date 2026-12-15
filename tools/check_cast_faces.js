/* Every person in a conversation has a chosen face (CAST_LOOK or CAST_PICTURES); a missing one gets a random face picked from
   the name, which can be the wrong sex or age. Run: node tools/check_cast_faces.js [lt|es] */
const fs=require('fs'),path=require('path'),vm=require('vm');
const lang=process.argv[2]||'lt',src=fs.readFileSync(path.join(__dirname,'..','lang',lang+'.js'),'utf8');
const ctx={norm:s=>String(s).toLowerCase(),strip:s=>String(s),window:{},document:{},console,localStorage:{getItem(){return null}}};ctx.globalThis=ctx;vm.createContext(ctx);
vm.runInContext(src+'\n;globalThis.__o={CONVS,CAST_LOOK,CAST_PICTURES:typeof CAST_PICTURES==="undefined"?{}:CAST_PICTURES};',ctx);
const {CONVS,CAST_LOOK,CAST_PICTURES}=ctx.__o,names=new Set(CONVS.flatMap(c=>c.cast.map(p=>p.name)));
const missing=[...names].filter(n=>!CAST_LOOK[n]&&!CAST_PICTURES[n]);
const files=[...names].map(n=>CAST_LOOK[n]||'').filter(l=>l.startsWith('99.')).map(l=>{const a=l.split('.');return 'f'+a[1].padStart(2,'0')+'-'+['turquoise','amber','coral','navy','green'][a[2]-1]+'.webp';}).filter(f=>!fs.existsSync(path.join(__dirname,'..','pics/faces',f)));
console.log(JSON.stringify({lang,people:names.size,missing,missingFiles:files}));process.exit(missing.length||files.length?1:0);
