"""Private SVG concepts: suitcase referents and fictional family roles, not new bindings."""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
from build_dialogue_context_cues import wrap,group,path,question,heart,NAVY,TEAL,AMBER,CORAL,CREAM
from build_number_time_routine_cues import text,coffee
ROOT=Path(__file__).resolve().parents[1];FOLDER=ROOT/'docs/art-direction/luggage-family';OUT=ROOT/'output/luggage-family-art-review';FOLDER.mkdir(parents=True,exist_ok=True);OUT.mkdir(parents=True,exist_ok=True)
BLACK='#222222';BLUE='#247dcc'
def bag(color=BLACK,condition=None):
 body=f'<rect x="0" y="32" width="128" height="148" rx="18" fill="{color}" stroke="#080808" stroke-width="8"/>'+path('M40 30V10h48v20M23 181v13M105 181v13','#080808',9)+path('M23 57v94M105 57v94',CREAM,5)
 if condition=='old':body+=path('M43 86h35v32H43Z',CREAM,5,'#b18c66')+path('m87 132-23 17m-8-79 19 15',CREAM,5)
 if condition=='new':body+=path('M97 4v27M83 18h28M123 41v20M113 51h20',AMBER,6)
 return body
def pointer(x,y,s=1):return group(path('M0 0v43m-17-17 17 17 17-17',CORAL,10),x,y,s)
def where_bag():return group(bag(),104,187,1.3)+question(304,79,1.05)+path('M75 133h97M83 147l-8-14 8-14',TEAL,8)
def big_black():return group(bag(),213,118,1.6)+group(bag('#b8b8b8'),76,319,.56)+path('M169 127v282m-16-16 16 16 16-16M153 143l16-16 16 16',CORAL,10)
def compare(blue=False):
 left=group(bag(BLUE if blue else '#b8b8b8'),91 if blue else 117,170 if blue else 260,1.05 if blue else .62)
 return path('M46 119h202v298H46ZM269 119h196v298H269Z',NAVY,6,CREAM)+left+group(bag(),300,170,1.05)+pointer(147,56,.9)+text('Offered',147,456,28)+text('Yours',366,456,28)
def claim():return group(bag(),151,104,1.65)+path('m303 404 28 28 54-63',TEAL,17)
def condition(new):return group(bag(condition='new' if new else 'old'),151,130,1.65)
def person(g='neutral',smile=False):
 face=f'<circle cx="50" cy="40" r="31" fill="{CREAM}" stroke="{NAVY}" stroke-width="6"/>'
 if g=='f':face=path('M14 72V31q0-45 72 0v41Z',NAVY,6,AMBER)+face
 elif g=='m':face+=path('M19 33q3-40 65-16l-4 17-25-11-36 10',NAVY,6,AMBER)
 face+=path('M10 162v-43q4-58 80 0v43Z',NAVY,7,TEAL)
 if smile:face+=path('M35 47q15 18 30 0',NAVY,4)
 return face
def phone(body):return path('M99 52h314v407H99Z',NAVY,10,CREAM)+path('M202 77h108M210 434h92',NAVY,8)+body
def photo_person(g,name=False,traits=False):
 body=group(person(g),163,155,1.72)
 if name:body+=path('M281 249h111v102H281Z',NAVY,6,CREAM)+path('M284 272h105',CORAL,13)+path('M296 310h63',NAVY,6)+path('m363 310 14-26 13 8-16 25-16 3Z',NAVY,4,AMBER)+question(325,108,.58)
 elif traits:body+=path('M302 113h87v87H302Z',NAVY,6,AMBER)+question(324,123,.52)+path('M131 133h41M140 109h23M132 110v43',CORAL,7)
 else:body+=question(315,92,.63)
 return phone(body)
def sibling(clever=False):
 body=group(person(),49,198,1.1)+group(person('f' if clever else 'm',not clever),333,198,1.1)+path('M161 298h170',TEAL,12)
 if clever:
  body+=path('M193 80h123v112H193Z',NAVY,7,AMBER)+path('M254 83v29q31-14 31 12t-31 12v54M196 136h25q-14 30 11 30t12-30h71',NAVY,5)+path('m308 172 13 13 25-29',TEAL,8)
 else:body+=f'<circle cx="255" cy="133" r="55" fill="{AMBER}" stroke="{NAVY}" stroke-width="7"/>'+path('M228 144q27 32 54 0',NAVY,7)+f'<circle cx="236" cy="118" r="5" fill="{NAVY}"/><circle cx="274" cy="118" r="5" fill="{NAVY}"/>'
 return body
def children(daughter=False,none=False):
 body=group(person(),206,63,1)+path('M256 232v48M140 280h232M140 280v26M372 280v26',NAVY,8)
 if none:return body+text('0',256,416,108)
 if daughter:return group(person(),206,63,1)+path('M256 232v54',NAVY,8)+group(person('f'),216,307,.8)
 return body+group(person(),101,307,.8)+group(person(),333,307,.8)
def parents():return phone(group(person('f'),129,196,1.2)+group(person('m'),263,196,1.2)+group(heart(),198,95,.7))
def accept_coffee():return group(coffee(),124,138,1.85)+path('M373 331v71m-22-22 22 22 22-22',CORAL,11)+path('m100 389 27 27 54-62',TEAL,14)
SCENES={
 'luggage-where-v1':(where_bag(),'Ask where your suitcase is at the lost-luggage desk. The location remains unknown; no airport directions or real baggage claim are invented.'),
 'luggage-big-black-v1':(big_black(),'The assigned owned suitcase is big and black. A small neutral reference shape supports size; no dimensions or weight are supplied.'),
 'luggage-offer-small-v1':(compare(),'The clerk offers the pointed-at small neutral suitcase on the left; the practice owner’s big black reference bag is on the right. English referent labels distinguish offered from yours, not full target replies.'),
 'luggage-offer-blue-v1':(compare(True),'The clerk now offers the pointed-at big blue suitcase on the left; the owned practice bag remains big black on the right. Size is equal, color differs; labels ground this/my.'),
 'luggage-claim-black-v1':(claim(),'Identify the big black suitcase as the assigned owner’s bag. No name, weight, new/old condition or incoming heavy description is printed.'),
 'luggage-new-v1':(condition(True),'New-looking big black suitcase assigned by the practice choice; shine is a mnemonic, not a real learner possession claim.'),
 'luggage-old-v1':(condition(False),'Worn big black suitcase with patches assigned by the practice choice; not a real learner possession or financial-status claim.'),
 'family-phone-man-who-v1':(photo_person('m'),'A man in Jonas’s family photo; ask who he is. His name/relationship/traits are not printed; visible Jonas-phone ownership context is required.'),
 'family-phone-man-traits-v1':(photo_person('m',traits=True),'Ask for a description of the same man in Jonas’s photo. The question/ruler placeholders do not supply his incoming cheerful/clever/tall answers or name.'),
 'family-phone-woman-who-v1':(photo_person('f'),'The next woman in Jonas’s family photo; ask who she is. Do not print the incoming sister relation, name or town before listening.'),
 'family-phone-woman-name-v2':(photo_person('f',name=True),'Ask the pictured woman’s name; the blank name badge and pencil do not show Gintarė, Kaunas or a learner name. Requires visible Jonas-photo context.'),
 'family-practice-brother-cheerful-v1':(sibling(),'A fictional learner sibling relation and cheerful mnemonic. Requires visible practice brother/cheerful assignment; do not infer a real person’s lasting character from a smile or confuse with Jonas’s brother.'),
 'family-practice-sister-clever-v1':(sibling(True),'A fictional learner sibling relation plus solved-puzzle mnemonic. Requires visible assigned sister/very-clever context; appearance does not prove intelligence, and this is not Jonas’s sister.'),
 'family-practice-two-children-v1':(children(),'Fictional learner parent relation with exactly two lower child nodes. Both child figures are neutral; do not invent their gender or imply real learner children.'),
 'family-practice-daughter-v1':(children(daughter=True),'Fictional learner parent relation with one lower daughter node. Requires explicit practice-daughter context; not a sister at peer level or real family disclosure.'),
 'family-practice-none-v1':(children(none=True),'Zero is an explicit no-children practice role; no crossed-out/deceased child is drawn. Do not reuse as a no-siblings graph without appropriate separate role framing.'),
 'family-phone-parents-warm-v1':(parents(),'Warm reaction to two adults in Jonas’s family photo. Requires visible owner and warm-response context; no real personality, names or learner-parent identity is established by the faces.'),
 'accept-more-coffee-v1':(accept_coffee(),'Accept more coffee offered in the native question. Cup, receiving arrow and check supply outgoing intention; not a price, real learner preference or unsupported tea/coffee discrimination test.')
}
def main():
 rows=[]
 with sync_playwright() as w:
  b=w.chromium.launch(channel='chrome',headless=True);p=b.new_page(viewport={'width':512,'height':512})
  for name,(body,meaning) in SCENES.items():
   stem='lt-context-'+name;svg=FOLDER/(stem+'.svg');png=FOLDER/(stem+'.png');code=wrap(body)
   if svg.exists() or png.exists():assert svg.exists() and png.exists() and svg.read_text(encoding='utf8')==code,stem
   else:
    svg.write_text(code,encoding='utf8');p.set_content('<style>html,body{margin:0;background:transparent}</style>'+code);p.locator('svg').screenshot(path=str(png),omit_background=True)
   rows.append(dict(id=stem,native_source=svg.relative_to(ROOT).as_posix(),master=png.relative_to(ROOT).as_posix(),meaning=meaning,candidate_asset='pics/art-v2/'+stem+'.webp',status='authoring-preview',review_status='pending',generator='editable native SVG rendered in Chrome'))
  b.close()
 (OUT/'candidates.json').write_text(json.dumps(dict(assets=rows,approval='pending',production_bindings_changed=False,unbound_drafts=[dict(id='lt-context-family-phone-woman-name-v1',reason='Question-only tag did not clearly establish a name field; v2 adds blank badge and pencil.')]),ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps(dict(previews=len(rows),production_bindings_changed=False)))
if __name__=='__main__':main()
