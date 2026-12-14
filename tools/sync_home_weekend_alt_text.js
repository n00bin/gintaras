const fs=require('fs'),vm=require('vm');
const source=fs.readFileSync('lithuanian-dialogue-context.js','utf8').replace('globalThis.WordamiDialogueCues=','globalThis.auditDescriptions=descriptions;globalThis.cueData=');
const context={};vm.createContext(context);vm.runInContext(source,context);
const path='tools/dialogue_cue_alt_text.json',alts=JSON.parse(fs.readFileSync(path,'utf8'));
const keys=['rain-cold-v6','flat-compliment-v6','room-layout-v6','bathroom-question-v6','tea-offer-v6','tea-accept-cold-v6','coffee-request-v6','cold-room-v6','close-window-v6','dark-room-v6','light-switch-v6','tired-happy-choice-v6','hospitality-close-v6','weekend-question-v6','basketball-like-v6','basketball-dislike-v6','hobby-options-v6','music-question-v6','music-listen-v6','music-like-v6','saturday-concert-v6','cinema-invite-v6','time-offer-v6','counter-time-v6','accept-seven-v6','cafe-meeting-v6','cinema-goodbye-v6','saturday-late-message-v6'];
for(const key of keys)alts[key]=context.auditDescriptions[key];
fs.writeFileSync(path,JSON.stringify(alts,null,2)+'\n');
console.log(`Synced ${keys.length} reviewed alternatives.`);
