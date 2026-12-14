"""Author four actor-free, editable market question diagrams; no app bindings."""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
from build_dialogue_context_cues import wrap,group,path,question,money,NAVY,TEAL,AMBER,CORAL,CREAM
ROOT=Path(__file__).resolve().parents[1];FOLDER=ROOT/'docs/art-direction/market-writing';FOLDER.mkdir(parents=True,exist_ok=True)
OUT=ROOT/'output/market-writing-art-review';OUT.mkdir(parents=True,exist_ok=True)
def apple():
    return path('M57 29C26 4-8 35 5 75c9 27 25 33 47 25 25 10 44 0 52-31 9-34-19-61-47-40Z',NAVY,6,CORAL)+path('M56 29Q53 12 64 0',NAVY,6)+path('M65 15Q79-3 96 6 88 26 65 15Z',NAVY,5,TEAL)
def cheese():
    return path('M0 45 94 0l25 42v54H0Z',NAVY,7,AMBER)+path('M0 45h119M94 0 81 45',NAVY,5)+''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{CREAM}" stroke="{NAVY}" stroke-width="4"/>' for x,y,r in [(28,68,10),(64,74,8),(97,64,9)])
def stall():
    return path('M82 300v151M430 300v151M65 352h382v95H65Z',NAVY,9,AMBER)+path('M52 302 85 255h342l33 47Z',NAVY,8,TEAL)+''.join(path(f'M{x} 255v47',NAVY,5) for x in [143,201,259,317,375])+path('M90 402h332',TEAL,9)
def bubble(body):
    return path('M93 61h326v152H176l-63 47 15-47H93Z',NAVY,8,CREAM)+body
def stock(item):
    crate=path('M195 333h156v55H195Z',NAVY,7,'#e5ba73')+path('M195 333l20-25h116l20 25Z',NAVY,6,CREAM)+''.join(path(f'M{x} 338v44',NAVY,5) for x in [221,247,273,299,325])
    return stall()+crate+bubble(group(item,151,91,.9)+question(300,80,.9))+path('M119 260q-8 56 71 87m-16-25 16 25-29 0',CORAL,10)
def price():
    tag=path('M279 83h105l38 51-38 51H279Z',NAVY,7,AMBER)+'<circle cx="392" cy="134" r="6" fill="'+CREAM+'"/>'+question(285,101,.5)+f'<text x="362" y="157" text-anchor="middle" font-family="Arial,sans-serif" font-size="57" font-weight="700" fill="{NAVY}">€</text>'
    return stall()+group(apple(),197,309,.73)+group(apple(),280,319,.65)+bubble(group(apple(),140,94,.82)+tag)+path('M341 224 303 302m-4-27 4 27 23-15',CORAL,10)
def cash_only():
    notice=path('M185 163h237v172H185Z',NAVY,8,CREAM)+group(money(),204,186,.63)+path('m226 267 17 17 30-37',TEAL,10)
    notice+=path('M326 191h77v48h-77Z',NAVY,6,AMBER)+path('M330 204h69',NAVY,6)+path('M337 258l45 45M382 258l-45 45',CORAL,10)
    return stall()+notice+path('M65 64h127v113h-20l30 40-61-40H65Z',NAVY,8,CREAM)+question(91,80,.75)+path('M121 230q-12 56 45 68m-15-23 15 23-27 3',CORAL,10)
SCENES={
 'stock-apples-v2':dict(body=stock(apple()),card='u16c-1:0',goal='Check stock.',description='A shopper question about apples is directed toward the stall’s covered wooden stock crate. No price or availability answer is supplied.'),
 'stock-cheese-v2':dict(body=stock(cheese()),card='u16c-1:1',goal='Check stock.',description='A shopper question about cheese is directed toward the stall’s covered wooden stock crate. No price or availability answer is supplied.'),
 'apple-price-v1':dict(body=price(),card='u16c-1:2',goal='Ask for the missing price.',description='Apples are on the stall. The shopper asks about their tag marked with a question and euro symbol; no amount or weight is supplied.'),
 'cash-only-confirmation-v1':dict(body=cash_only(),card='u16c-1:4',goal='Confirm the payment notice.',description='A shopper question points toward a notice allowing banknotes and crossing out a payment card. Confirm the restriction; the learner is not declaring a shop policy.')
}
def main():
    manifest=[]
    with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True);p=b.new_page(viewport={'width':512,'height':512})
        for name,entry in SCENES.items():
            stem='lt-market-'+name;svg=FOLDER/(stem+'.svg');png=FOLDER/(stem+'.png');code=wrap(entry['body'])
            if svg.exists() or png.exists():assert svg.exists() and png.exists() and svg.read_text(encoding='utf8')==code,stem
            else:
                svg.write_text(code,encoding='utf8');p.set_content('<style>html,body{margin:0;background:transparent}</style>'+code);p.locator('svg').screenshot(path=str(png),omit_background=True)
            manifest.append(dict(id=stem,card=entry['card'],goal=entry['goal'],description=entry['description'],native_source=svg.relative_to(ROOT).as_posix(),master=png.relative_to(ROOT).as_posix(),candidate_asset='pics/art-v2/'+stem+'.webp',status='authoring-preview',review_status='pending',learner='Outside the frame; no learner gender or personal trait is invented.',generator='editable native SVG; rendered with Chrome'))
        b.close()
    (OUT/'candidates.json').write_text(json.dumps(dict(assets=manifest,production_bindings_changed=False,approval='pending',unbound_drafts=[dict(ids=['lt-market-stock-apples-v1','lt-market-stock-cheese-v1'],reason='Plain white stock container resembled a checkout register; v2 uses a covered slatted wooden crate.')]),ensure_ascii=False,indent=2)+'\n',encoding='utf8');print('Created four authoring previews; no production bindings.')
if __name__=='__main__':main()
