"""Private actor-free SVG concepts for the next source-bound conversation batch."""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
from build_dialogue_context_cues import wrap,group,path,question,house,heart,money,NAVY,TEAL,AMBER,CORAL,CREAM
from build_number_time_routine_cues import text,price
from build_market_writing_cues import apple,cheese
ROOT=Path(__file__).resolve().parents[1];FOLDER=ROOT/'docs/art-direction/moving-shopping';OUT=ROOT/'output/moving-shopping-art-review'
FOLDER.mkdir(parents=True,exist_ok=True);OUT.mkdir(parents=True,exist_ok=True)
def jacket():
 return path('M50 0 80 16 110 0l49 40-25 51-23-18v103H49V73L26 91 1 40Z',NAVY,7,TEAL)+path('M50 0 80 45 110 0M80 45v147M59 125H49M101 125h10',NAVY,5)+path('M65 9 80 16 95 9',NAVY,5,CREAM)
def eye():return path('M0 34Q49-30 98 34 49 98 0 34Z',NAVY,7,CREAM)+f'<circle cx="49" cy="34" r="18" fill="{TEAL}" stroke="{NAVY}" stroke-width="6"/>'
def arrow(x,y,s=1):return group(path('M0 0h90m-24-24L90 0 66 24',CORAL,10),x,y,s)
def sofa():return path('M15 88V29q0-28 34-28h135q34 0 34 28v59',NAVY,8,TEAL)+path('M1 133V69q0-28 31-18v43h168V51q31-10 31 18v64ZM27 135v20M204 135v20M115 4v89',NAVY,8,AMBER)
def moving():return group(house(),312,65,.8)+path('M72 115h117v93H72Z',NAVY,7,AMBER)+path('M72 115 100 91h117l-28 24M189 115l28-24v93l-28 24M130 115v35',NAVY,6)+group(sofa(),102,274,1.2)+path('M104 257v-44m-18 18 18-18 18 18M388 257v-44m-18 18 18-18 18 18',CORAL,10)
def decline_money():return group(money(),258,297,1.2)+path('M95 354V170q0-18 17-18t17 18v70-118q0-18 17-18t17 18v118-137q0-18 17-18t17 18v137-114q0-18 17-18t17 18v150l26-38q15-20 30-6t-1 37l-54 95q-48 70-104 0Z',NAVY,8,CREAM)
def select_apple():return group(apple(),89,198,1.22)+group(apple().replace(CORAL,'#00a56a'),295,198,1.22)+path('M329 126v54m-19-19 19 19 19-19',CORAL,11)
def kg_apples():return ''.join(group(apple().replace(CORAL,'#00a56a' if i%2 else CORAL),x,248,.75) for i,x in enumerate([95,211,327]))+path('M82 346h348l-24 80H106Z',NAVY,7,AMBER)+path('M107 91h298v127H107Z',NAVY,8,CREAM)+text('2 kg',256,180,67)
def medium():return group(jacket(),109,85,1.8)+path('M277 247h119v103H277Z',NAVY,6,CREAM)+text('M',336,324,69)
def larger():return group(jacket(),59,195,1)+group(jacket(),272,141,1.2)+arrow(208,333,.6)+path('M72 416l44 35M116 416l-44 35',CORAL,9)
def card_question():return path('M87 272h233v144H87Z',NAVY,9,AMBER)+path('M91 307h225',NAVY,13)+path('M330 249h95v-75h-95ZM321 159h113v238H321Z',NAVY,8,TEAL)+path('M338 174h79v72h-79Z',NAVY,6,CREAM)+question(110,80,1.04)+path('M212 238h55m-16-16 16 16-16 16',CORAL,8)
def cash_payment():return group(money(),153,107,1.48)+path('M80 378h352M133 378v66M379 378v66M256 252v89m-24-24 24 24 24-24',NAVY,11)
SCENES={
 'move-sofa-v1':(moving(),'Help with the heavy sofa during Jonas’s flat move. House/box and lifting arrows distinguish moving house from waking up; no learner or fixed actor is drawn.'),
 'decline-money-v1':(decline_money(),'A neutral open hand declines the offered taxi money. Needs the native offer and the visible practice goal; not a shop cash prohibition or real learner finances.'),
 'select-apple-v2':(select_apple(),'Point at the green apple variety in the practice; this is choosing which kind, not the eventual kilogram quantity.'),
 'two-kg-apples-v2':(kg_apples(),'The assigned apple purchase is two kilograms. The basket contains a symbolic collection of three apples, so counting fruit does not yield the weight answer. The printed2kg label assigns weight; no actual fruit weight is claimed.'),
 'cheese-price-v1':(price(cheese()),'Ask the missing cheese price after the apples. No amount, apple unit price or calculated change is printed.'),
 'browse-jacket-v2':(group(jacket(),133,173,1.45)+group(eye(),62,70,1.3),'Browse jackets before deciding; actor-free eye/clothing context interpreted with the shop assistant’s native offer.'),
 'like-jacket-v1':(group(jacket(),103,114,1.8)+group(heart(),310,65,.8),'Express liking the jacket; no learner appearance, size or gender is drawn.'),
 'medium-jacket-v1':(medium(),'Medium is an assigned practice clothing size, shown on the M tag; not the saved learner’s actual size.'),
 'larger-jacket-v3':(larger(),'Request a larger jacket after the first does not fit. Rejected smaller jacket, smaller-to-larger arrow; no body judgement or gender is shown.'),
 'jacket-price-v2':(price(group(jacket(),0,0,.72)),'Ask the missing jacket price after finding a fit. The partner’s otherwise-hidden100-euro answer is not printed.'),
 'card-question-v1':(card_question(),'Ask whether card payment is possible. No permission or cash-only answer is exposed; actor-free card and terminal question.'),
 'cash-payment-v1':(cash_payment(),'Hand over cash in the assigned market payment role. No note value, apple price, total or change amount is invented.'),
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
 (OUT/'candidates.json').write_text(json.dumps(dict(assets=rows,approval='pending',production_bindings_changed=False,unbound_drafts=[dict(id='lt-context-'+name,reason=reason) for name,reason in [('browse-jacket-v1','Jacket extended beyond the frame.'),('jacket-price-v1','Oversized jacket extended below the frame.'),('larger-jacket-v1','Check-shaped mark on rejected smaller jacket was ambiguous.'),('larger-jacket-v2','Larger jacket touched the right frame.'),('select-apple-v1','Selected variety was turquoise rather than clearly green.'),('two-kg-apples-v1','Two fruit shapes allowed an item-count shortcut for the assigned two-kilogram weight.')]]),ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps(dict(previews=len(rows),production_bindings_changed=False)))
if __name__=='__main__':main()
