// Read-only inventory of existing authored grammar and productive-drill coverage.
const fs=require('fs'),path=require('path'),root=path.join(__dirname,'..'),c={};
const pre='function norm(s){return s.toLowerCase().replace(/[.,!?;:"\u0027¿¡]/g,"").replace(/\\s+/g," ").trim();}function esc(s){return s}';
new Function('c',pre+fs.readFileSync(path.join(root,'lang/lt.js'),'utf8')+';Object.assign(c,{COURSE,DRILLS,PATTERNS,GRAMMAR,PATH});')(c);
const rows=c.COURSE.map(u=>({id:u.id,title:u.en,ordinaryCards:u.lessons.filter(l=>!l.speak).flatMap(l=>l.items).length,drills:c.DRILLS.filter(d=>d.u===u.id||d.unit===u.id),pattern:c.PATTERNS[u.id]||null,tables:c.GRAMMAR.filter(g=>g.u===u.id)}));
const report={language:'lt',status:'inventory only; coverage counts do not establish teaching quality',drillCount:c.DRILLS.length,drillKeys:c.DRILLS.slice(0,2).map(d=>Object.keys(d)),authoredTables:c.GRAMMAR.length,authoredPatterns:Object.keys(c.PATTERNS).length,units:rows};
const out=path.join(root,'output/reference-loop-2026-11-29/productive-grammar-inventory.json');fs.writeFileSync(out,JSON.stringify(report,null,2)+'\n');
console.log(JSON.stringify({drills:report.drillCount,drillKeys:report.drillKeys,tables:report.authoredTables,patterns:report.authoredPatterns,samples:rows.filter(u=>['u60','u61','u96','u142','u187'].includes(u.id))},null,2));
