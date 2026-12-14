/* Learner artwork only. Named cast and vocabulary pictures are not rewritten. */
(()=>{
'use strict';
const scenes=Object.freeze(Object.fromEntries([
 'cafe2-introduces','cafe2-handshake','cafe2-how-are-you','cafe2-asks-where',
 'cafe2-darius-arrives','cafe2-offers-coffee','cafe2-offers-tea','cafe2-two-cups',
 'cafe2-phone-rings','cafe2-sorry-phone','cafe2-hurry','cafe2-bye'
].map(name=>[name,name+'-female-v1'])));
const portrait=g=>'art-v2/portrait-learner'+(g==='f'?'-female-v1':'');
const scene=(name,g)=>g==='f'&&Object.prototype.hasOwnProperty.call(scenes,name)?scenes[name]:name;
function files(language){
 const names=['portrait-learner','portrait-learner-female-v1'];
 if(language==='lt')names.push(...Object.keys(scenes),...Object.values(scenes));
 if(language==='es')names.push('i-as-in-i-am','lt-i-as-in-i-am-female-v1','lt-i-m-learning-female-v1','lt-i-am-drinking-water-female-v1','lt-i-am-hungry-female-v1','lt-i-work-until-five-female-v1','lt-i-have-a-fever-female-v1','lt-i-m-coughing-female-v1','lt-i-m-hot-female-v1','lt-i-don-t-understand-female-v1','lt-i-don-t-eat-meat-female-v1','lt-semantic-i-get-dressed-female-v1','es-i-sleep-male-v1','es-i-sleep-female-v1','es-i-am-cold-female-v1','es-i-am-sad-female-v1','lt-i-am-sick-female-v1');
 return names.map(name=>'pics/art-v2/'+name+'.webp');
}
globalThis.WordamiLearnerArt=Object.freeze({portrait,scene,files});
})();
