/* Every authored cue needs reviewed product alt text, separate from private art notes. */
const fs=require('fs'),path=require('path'),vm=require('vm'),assert=require('assert/strict');
const root=path.resolve(__dirname,'..'),alts=JSON.parse(fs.readFileSync(path.join(__dirname,'dialogue_cue_alt_text.json'),'utf8'));
const raw=fs.readFileSync(path.join(root,'lithuanian-dialogue-context.js'),'utf8');
const marker='globalThis.WordamiDialogueCues=';assert.equal(raw.split(marker).length,2);
const context={};vm.createContext(context);vm.runInContext(raw.replace(marker,'globalThis.auditAltKeys=Object.keys(descriptions);'+marker),context);
assert.deepEqual([...context.auditAltKeys].sort(),Object.keys(alts).sort(),'New cues need explicit product alternatives in tools/dialogue_cue_alt_text.json');
const reviewNotes=/otherwise.hidden|FSRS|canonical|private.art|approval|incoming|export.sha|full.native.reply/i;
for(const [key,text] of Object.entries(alts)){
 assert.equal(typeof text,'string');assert(text.length>0&&text.length<=150,key+' needs concise visual alt');assert(!reviewNotes.test(text),key+' exposes private audit prose');
 for(const g of ['m','f']){const image=context.WordamiDialogueCues.image('dialogue:'+key,g);assert(image,key+' is not registered');assert.equal(image.alt,text,key+' bypasses product alternatives');assert(fs.existsSync(path.join(root,image.file)),key+' has no published image');}
}
for(const [key,pattern] of [['jacket-price-v2',/100|hundred/i],['hurry-cafe-time-question-v1',/12:30|12:00|twelve|dvylik/i],['family-phone-woman-name-v2',/Gintarė|Kaun|Mantas/i],['family-phone-man-traits-v1',/cheerful|clever|tall|Mantas/i],['lukas-age-question-v2',/five|\b5\b|penker/i],['personal-name',/Tomas/i]])assert(!pattern.test(alts[key]),key+' reveals an unpictured answer');
assert(/seven/i.test(alts['wake-seven-v2']));assert(/2 kg/.test(alts['two-kg-apples-v2']));assert(/M size/.test(alts['medium-jacket-v1']));assert(/ten.euro/i.test(alts['pay-ten-v1']));
console.log(JSON.stringify({passed:true,cues:Object.keys(alts).length,genderBindings:Object.keys(alts).length*2}));
