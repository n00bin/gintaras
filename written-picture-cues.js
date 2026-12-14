/* Reviewed first-person food meanings only; definitions and assessments retain their own prompts. */
(()=>{'use strict';
const cues=Object.freeze({
 'u3c-1:0':['Choosing a drink','The learner is thinking about a cup of coffee.'],
 'u3c-1:1':['At the table','The learner is eating bread.'],
 'u3c-1:2':['During a break','The learner is drinking water.'],
 'u3c-1:4':['Before the meal','The learner has an empty plate and wants food.'],
 'u3d-1:1':['Choosing a drink','The learner is thinking about a cup of tea.'],
 'u3d-1:2':['At the table','The learner is eating meat.'],
 'u3d-1:3':['At the table','The learner is eating fish.'],
 'u3d-2:1':['After the meal','The learner has finished eating and is full.'],
 'u15a-2:0':['A food role for this practice','The learner refuses meat.'],
 'u15b-1:4':['A food role for this practice','The learner has a reaction to nuts and refuses them.']
});
function get(code,id){const c=code==='lt'&&cues[id];return c?{context:c[0],description:c[1]}:null;}
globalThis.WordamiWrittenPictures=Object.freeze({get,ids:()=>Object.keys(cues)});
})();
