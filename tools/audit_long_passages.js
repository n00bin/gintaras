// Inventory only: long language samples need an authored teaching policy, not whole-text recall.
const fs=require('fs'),path=require('path');
const root=path.join(__dirname,'..'),c={};
const pre='function norm(s){return s.toLowerCase().replace(/[.,!?;:"\u0027¿¡]/g,"").replace(/\\s+/g," ").trim();}function esc(s){return s}';
new Function('c',pre+fs.readFileSync(path.join(root,'lang/lt.js'),'utf8')+';Object.assign(c,{COURSE});')(c);
const rows=c.COURSE.flatMap(u=>u.lessons.filter(l=>!l.speak).flatMap(l=>l.items.filter(i=>i.lt.trim().split(/\s+/u).length>=12).map(i=>({id:i.id,unit:u.id,title:u.en,lesson:l.id,lt:i.lt,en:i.en,words:i.lt.trim().split(/\s+/u).length}))));
const report={language:'lt',status:'candidate inventory; not approved teaching changes',criterion:'12 or more space-separated words in an ordinary non-speaking item',items:rows};
const out=path.join(root,'output/reference-loop-2026-11-29/long-passage-inventory.json');
fs.mkdirSync(path.dirname(out),{recursive:true});fs.writeFileSync(out,JSON.stringify(report,null,2)+'\n');
console.log(JSON.stringify(rows,null,2));
