/* Laura's language evening: scenes support the dialogue; published words/IDs remain intact. */
(()=>{'use strict';
const names=['arrival','chat','drinks','cups','reading','goodbye'];
const panel=name=>'lt-language-evening-'+name+'-v1';
const files=()=>names.map(name=>'pics/art-v2/'+panel(name)+'.webp');
function activityIcon(kind){return '<svg viewBox="0 0 100 80" aria-hidden="true" focusable="false">'+(kind==='work'?'<rect x="12" y="25" width="76" height="47" rx="8" fill="#ffb900" stroke="#14264e" stroke-width="4"/><path d="M34 25V12h32v13M12 42q38 21 76 0M45 49h10v10H45z" fill="none" stroke="#14264e" stroke-width="4"/>':'<path d="M50 21Q30 9 8 16v52q24-7 42 5 18-12 42-5V16Q70 9 50 21z" fill="#fff8ee" stroke="#14264e" stroke-width="4"/><path d="M50 21v52M19 30l22 4M19 43l22 4M59 34l22-4M59 47l22-4" fill="none" stroke="#008f89" stroke-width="3"/>')+'</svg>';}
function apply(conversations){
 const c=conversations?.cv17;if(!c||c.__languageEveningStory)return;
 const beat=(name,caption)=>[[panel(name)],caption];
 c.live={compact:true,pics:[panel('arrival')],open:'At the language evening, Laura joins your table.',
  goals:[['Meet Laura','cv17:3'],['Join the language practice','cv17:7'],['Repair a misunderstanding','cv17:13'],['Talk about the book','cv17:18'],['Close the conversation','cv17:24']],
  say:Object.fromEntries(c.all.filter(l=>l.kind==='m').map(l=>[l.id,'What do you say?'])),
  acceptedReplies:{'cv17:1':['Taip.'],'cv17:3':['Truputį.'],'cv17:7':['Aš mokausi lietuvių kalbos.'],'cv17:9':['Taip.'],'cv17:11o0':['Taip.'],'cv17:11o1':['Aš mokausi.'],'cv17:13':['Nesuprantu.'],'cv17:15':['Taip, prašau.'],'cv17:20':['Nežinau.'],'cv17:22':['Iki pasimatymo!'],'cv17:24':['Labanakt!']},
  replyMeanings:{'cv17:1':'Yes.','cv17:3':'A little.','cv17:7':"I'm learning Lithuanian.",'cv17:9':'Yes.','cv17:11o0':'Yes.','cv17:11o1':"I'm learning.",'cv17:13':"I don't understand.",'cv17:15':'Yes, please.','cv17:20':"I don't know.",'cv17:22':'See you later!','cv17:24':'Good night!'},
  choiceVisuals:{'cv17:11':{prompt:'Choose what is true for you.',options:[{label:'Work',html:activityIcon('work')},{label:'Study',html:activityIcon('study')}]}},
  beats:{'cv17:0':beat('arrival','Laura greets you at the table.'),'cv17:2':beat('chat','She sits down and listens.'),'cv17:4':beat('chat','The conversation continues at the table.'),'cv17:6':beat('chat','She smiles and turns back to you.'),'cv17:8':beat('chat','She asks about you.'),'cv17:10':beat('chat','She is interested in what you do.'),'cv17:11o0-0':beat('chat','You continue chatting.'),'cv17:11o1-0':beat('chat','You continue chatting.'),'cv17:12':beat('drinks','She gestures towards the drinks.'),'cv17:14':beat('drinks','She pauses and repeats the offer.'),'cv17:17':beat('reading','The two cups are on the table beside your book.'),'cv17:19':beat('reading','Laura looks up from the table.'),'cv17:21':beat('goodbye','She gets up to leave.'),'cv17:23':beat('goodbye','She waves as she leaves.')}
 };
 const cups=c.lines.find(l=>l.kind==='t');if(cups)cups.pics=[panel('cups')];
 c.__languageEveningStory=true;
}
globalThis.WordamiLanguageEveningStory=Object.freeze({apply,files});
if(typeof LANG!=='undefined'&&LANG.code==='lt'&&typeof CONV_BY!=='undefined')apply(CONV_BY);
})();
