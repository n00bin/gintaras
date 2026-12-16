/* A small authored teaching sequence. Published course cards remain the source. */
(()=>{
'use strict';
const lt=LANG.code==='lt',fr=LANG.code==='fr';if(!lt&&!fr&&LANG.code!=='es')return;
window.WordamiTeachingPilotContent=Object.freeze({
 id:'first-meeting',version:3,unit:'u1',title:'Your first meeting',
 goal:'Start and end a short meeting, understand the other person and respond somewhere new.',
 cards:lt?{hello:'u1a-1:0',morning:'u1a-1:2',day:'u1a-1:3',evening:'u1a-1:4',bye:'u1a-2:2'}:fr?{hello:'u1a-1:2',day:'u1a-1:0',evening:'u1a-1:1',meet:'u1b-2:3',bye:'u1a-1:3'}:{hello:'u1a-1:0',morning:'u1a-1:1',day:'u1a-1:2',evening:'u1a-1:3',bye:'u1a-1:4'},
 farewellAlternatives:lt?['u1a-2:1']:fr?['u1a-1:4','u1a-2:0']:['u1a-2:0','u1a-2:1'],
 // French says bonjour all day until evening, so the third situation is meeting someone for the first time
 times:fr?[{id:'day',picture:'day',description:'It is daytime; the sun is high in the sky.'},{id:'evening',picture:'evening',description:'The sun is setting.'},{id:'meet',picture:'cafe2-handshake',description:'You are being introduced to someone for the first time.'}]:[{id:'morning',picture:'morning',description:'The sun is rising.'},{id:'day',picture:'day',description:lt?'The sun is high in the sky.':'It is afternoon; the sun is high in the sky.'},{id:'evening',picture:'evening',description:'The sun is setting.'}],
 places:[{picture:'cafe',description:'At a café'},{picture:'station',description:'At a station'},{picture:lt?'a1x-parkas':'es-park',description:'In a park'}],
 partners:lt?['portrait-ruta','portrait-jonas']:fr?['portrait-egle','portrait-darius']:['portrait-mariana','portrait-diego'],
 partnerNames:lt?['Rūta','Jonas']:fr?['Léa','Hugo']:['Mariana','Diego'],
 listeningKinds:fr?['day','evening','meet','bye']:['morning','day','evening','bye'],
 // Each phase has a different purpose, rather than another surface form of recall.
 phases:[['observe','Observe and listen'],['listen','Understand what you hear'],['read','Read for meaning'],['build','Build a greeting'],['interact','Respond to someone'],['speak','Say it yourself'],['transfer','Use it somewhere new']],
 sources:['https://www.coe.int/en/web/common-european-framework-reference-languages/action-orientation-in-the-classroom','https://ies.ed.gov/ncee/WWC/PracticeGuide/1/Published']
});
})();
