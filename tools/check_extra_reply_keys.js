/* (3.209) WordamiExtraReplies is an object literal: a repeated key silently replaces the earlier entry. Fail on any repeat. */
const fs=require('fs'),path=require('path');
const s=fs.readFileSync(path.join(__dirname,'..','lithuanian-dialogue-context.js'),'utf8');
const i=s.indexOf('globalThis.WordamiExtraReplies=Object.freeze({'),j=s.indexOf('});',i);
if(i<0||j<0){console.error('WordamiExtraReplies not found');process.exit(1);}
const keys=[...s.slice(i,j).matchAll(/\n\s*'([^']+)':\[/g)].map(m=>m[1]),seen=new Set(),dups=keys.filter(k=>seen.has(k)||!seen.add(k));
console.log(JSON.stringify({keys:keys.length,duplicates:dups}));process.exit(dups.length?1:0);
