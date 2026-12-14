"""Independently select prepared messages in the three introductory Lithuanian visits."""
from pathlib import Path
R=Path(__file__).resolve().parents[1];p=R/'unit-application-content.js';s=p.read_text(encoding='utf8')
marker='];\n})();\n\n(()=>{';assert s.count(marker)==1
addition='''
// New visits vary reception targets independently; no-plan visits retain their exact authored tasks.
const introSelection=Object.freeze({create:()=>Array.from({length:4},()=>Math.random()<.5?0:1),valid:p=>Array.isArray(p)&&p.length===4&&p.every(v=>v===0||v===1)});
const introTasks={
 'first-meeting':p=>[
  read('What does this greeting mean?',[p[0]?'evening':'morning'],[choice('morning','Good morning'),choice('evening','Good evening')],p[0]?'evening':'morning'),
  read('What does the speaker communicate?',[p[1]?'bye':'name'],[choice('name','Their name'),choice('bye','They are leaving')],p[1]?'bye':'name'),
  listen('What does the speaker do?',p[2]?'bye':'ask',[choice('ask','Ask your name'),choice('bye','Say goodbye')],p[2]?'bye':'ask'),
  listen('Is the speaker greeting you or saying goodbye?',p[3]?'bye':'hello',[choice('hello','Greeting you'),choice('bye','Saying goodbye')],p[3]?'bye':'hello'),
  write('You meet a new friend. Write the informal word for “Hello”.',['hello']),
  write('They ask your name. Introduce yourself with “My name is …”, using the name in your course.',['name'])
 ],
 'small-talk':p=>[
  read('What does this reply mean?',[p[0]?'so':'fine'],[choice('fine','Fine, thanks'),choice('so','So-so')],p[0]?'so':'fine'),
  read('What does this reply mean?',[p[1]?'got':'nothing'],[choice('nothing','Nothing special'),choice('got','I understood')],p[1]?'got':'nothing'),
  listen('What does the speaker communicate?',p[2]?'nothing':'upto',[choice('upto','Ask what you are up to'),choice('nothing','Nothing special')],p[2]?'nothing':'upto'),
  listen('What does the speaker communicate now?',p[3]?'got':'repeat',[choice('repeat','Ask you to repeat something'),choice('got','They understood')],p[3]?'got':'repeat'),
  write('Tell your friend “I don’t quite understand”, using the phrase you learned.',['understand']),
  write('Ask your friend “Can you repeat that?”, using the phrase you learned.',['repeat'])
 ],
 'food-order':p=>[
  read('Which of these menu words means '+(p[0]?'coffee':'tea')+'?',['menu','coffee','tea'],[choice('coffee','kava'),choice('tea','arbata')],p[0]?'coffee':'tea'),
  read('Which drink does the customer want?',[p[1]?'teaOrder':'coffeeOrder'],[choice('coffee','Coffee'),choice('tea','Tea')],p[1]?'tea':'coffee'),
  listen('Which drink does the customer want?',p[2]?'teaOrder':'coffeeOrder',[choice('coffee','Coffee'),choice('tea','Tea')],p[2]?'tea':'coffee'),
  listen('What is the customer asking for?',p[3]?'teaOrder':'bill',[choice('bill','The bill'),choice('tea','Tea')],p[3]?'tea':'bill'),
  write('Order '+(p[0]?'tea':'coffee')+' using the “I want …” phrase you learned.',[p[0]?'teaOrder':'coffeeOrder']),
  write('You have finished your drink. Ask for the bill, please.',['bill'])
 ]
};
for(const topic of WordamiUnitApplicationContent){const legacy=topic.build;topic.selection=introSelection;topic.build=(variant,plan)=>introSelection.valid(plan)?introTasks[topic.id](plan):legacy(variant);}
'''
s=s.replace(marker,'];\n'+addition+'})();\n\n(()=>{');p.write_text(s,encoding='utf8')
p=R/'index.html';s=p.read_text(encoding='utf8');assert "APP_RELEASE='3.173'" in s;s=s.replace("APP_RELEASE='3.173'", "APP_RELEASE='3.174'").replace('const APP_VERSION=245;', 'const APP_VERSION=246;');a=s.index("const WHATS_NEW='");b=s.index('\n',a);s=s[:a]+"const WHATS_NEW='New introductory unit visits now vary listening messages independently too. Readings no longer predict which message you will hear; saved visits and writing drafts keep their place.';"+s[b:];p.write_text(s,encoding='utf8')
p=R/'sw.js';s=p.read_text(encoding='utf8').replace('gintaras-shell-v245','gintaras-shell-v246');p.write_text(s,encoding='utf8')
