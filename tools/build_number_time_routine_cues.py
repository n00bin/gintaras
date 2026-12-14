"""Editable source-bound number, scheduling and routine cue previews; no production bindings."""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
from build_dialogue_context_cues import wrap,group,path,question,briefcase,house,NAVY,TEAL,AMBER,CORAL,CREAM
ROOT=Path(__file__).resolve().parents[1];FOLDER=ROOT/'docs/art-direction/number-time-routine';FOLDER.mkdir(parents=True,exist_ok=True);OUT=ROOT/'output/number-time-routine-art-review';OUT.mkdir(parents=True,exist_ok=True)
def text(t,x,y,size=38):return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Arial,sans-serif" font-size="{size}" font-weight="700" fill="{NAVY}">{t}</text>'
def coffee():return path('M0 31h112v72q-56 48-112 0Z',NAVY,8,TEAL)+path('M112 44h23q40 41-23 44M-8 131h146M26 0q-11 12 0 20M61 0q-11 12 0 20M93 0q-11 12 0 20',NAVY,7)
def cake():return path('M0 51 113 15v98H0Z',NAVY,8,AMBER)+path('M0 51h113v27H0Z',NAVY,6,CREAM)+path('M0 102h113',CORAL,9)+f'<circle cx="76" cy="19" r="15" fill="{CORAL}" stroke="{NAVY}" stroke-width="5"/>'+path('M78 6q0-17 14-17',NAVY,5)
def euro_question():return question(0,0,.9)+text('€',120,89,86)
def price(icon):return group(icon,74,250,1.45)+group(euro_question(),289,82,.9)+path('M300 252q37 64 8 126m-8-29 8 29 27-16',CORAL,12)
def clock(seven=False,plain=False):
    body=f'<circle cx="90" cy="90" r="84" fill="{CREAM}" stroke="{NAVY}" stroke-width="9"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="4" fill="{NAVY}"/>' for x,y in [(90,19),(161,90),(90,161),(19,90)])
    return body+(path('M90 30v60l-23 40',NAVY,10) if seven else path('M90 90 54 56M90 90l35-25',NAVY,9) if plain else group(question(),55,35,.7))
def bed():return path('M0 0v104M0 65h151v39M0 42h43v23H0Z',NAVY,9,CREAM)+path('M43 65V25h78q30 0 30 30v10Z',NAVY,8,TEAL)
def book():return path('M75 17Q44 0 0 10v112q45-15 75 8 31-23 75-8V10Q107 0 75 17Z',NAVY,7,CREAM)+path('M75 18v111',NAVY,6)+f'<path d="M91 37h46v12H91Z" fill="{AMBER}"/><path d="M91 49h46v12H91Z" fill="#00a56a"/><path d="M91 61h46v12H91Z" fill="{CORAL}"/>'+path('M14 40h44M14 61h44M14 82h44',TEAL,6)
def page(x,active,icon):
    return f'<rect x="{x}" y="112" width="176" height="250" rx="18" fill="{CREAM}" stroke="{CORAL if active else NAVY}" stroke-width="{12 if active else 7}"/>'+path(f'M{x} 162h176M{x+42} 96v34M{x+132} 96v34',NAVY,8)+group(icon,x+30,205,.75)
def work_days(next_day):
    return page(58,not next_day,briefcase())+page(283,next_day,briefcase())+f'<circle cx="146" cy="411" r="14" fill="{CORAL}"/>'+path('M170 411h177m-24-22 24 22-24 22',TEAL,10)+path(('M146 388v-14' if not next_day else 'M371 388v-14'),CORAL,10)
def study_today():return page(58,True,book())+page(283,False,briefcase())+group(briefcase(),80,389,.35)+group(book(),170,389,.35)+f'<circle cx="146" cy="411" r="10" fill="{CORAL}"/>'+path('M226 411h124m-22-20 22 20-22 20',TEAL,9)
def birthday():return path('M0 45h128v64H0Z',NAVY,7,AMBER)+path('M0 63h128',CORAL,8)+question(43,-10,.4)
def lukas():
    boy=f'<circle cx="76" cy="69" r="52" fill="{CREAM}" stroke="{NAVY}" stroke-width="8"/>'+path('M24 59q2-68 87-34l17 34-43-24-61 24',NAVY,7,AMBER)+f'<circle cx="58" cy="71" r="4" fill="{NAVY}"/><circle cx="94" cy="71" r="4" fill="{NAVY}"/>'+path('M61 94q15 13 30 0',NAVY,5)+path('M9 224v-47q7-73 134 0v47Z',NAVY,8,TEAL)
    return group(boy,56,116,1)+text('Lukas',132,416,35)+group(birthday(),281,275,1)+question(297,91,1.03)
def place_question():return path('M256 436C121 279 151 126 256 126s135 153 0 310Z',NAVY,10,TEAL)+f'<circle cx="256" cy="230" r="69" fill="{CREAM}" stroke="{NAVY}" stroke-width="8"/>'+question(211,176,.85)+path('M67 111h98M347 111h98',CORAL,11)
def hurry_cafe():
    cafe=group(house(),233,233,1.13)+group(coffee(),272,236,.55)
    feet=''.join(group(path('M0 0q24-24 32 9l-5 26-20-3Z',NAVY,5,TEAL),x,y,.7) for x,y in [(77,414),(121,378),(149,336)])
    return cafe+feet+group(clock(),56,77,.9)+path('M68 334q51-84 148-51m-26-19 26 19-30 10',CORAL,12)+path('M55 380l16-8M93 343l16-8',CORAL,8)
def wash():return path('M0 35h57V5h46v33h29v28H74V51H0Z',NAVY,7,TEAL)+path('M99 83v14M57 92v15M128 94v15',TEAL,7)+f'<ellipse cx="88" cy="151" rx="36" ry="42" fill="{CREAM}" stroke="{NAVY}" stroke-width="6"/>'+path('M65 141q7-5 14 0M97 141q7-5 14 0M87 148v15M76 176q12 7 24 0',NAVY,4)+path('M50 128l-12 18M129 127l12 18',TEAL,6)
def wash_coffee():return group(wash(),65,126,1.15)+group(coffee(),309,191,1)+path('M224 333h87m-22-23 22 23-22 23',CORAL,11)
def wake_seven():return group(clock(True),66,71,1.1)+text('7:00',165,337,43)+group(bed(),253,278,1.15)+path('M334 256v-65m-23 22 23-22 23 22',CORAL,11)+f'<circle cx="375" cy="112" r="27" fill="{AMBER}" stroke="{NAVY}" stroke-width="6"/>'+path('M375 65V49M415 81l12-11M330 83l-12-11',AMBER,8)
def pot():return path('M0 45h153v86q-77 24-153 0Z',NAVY,8,TEAL)+path('M-15 43h183M23 13h106M65 13V0h23v13M-26 67h26M153 67h26',NAVY,8)+path('M38-25q-12-13 0-24M77-25q-12-13 0-24M116-25q-12-13 0-24',CORAL,7)
def home_dinner():return group(house(),61,97,1.1)+group(pot(),276,306,.95)+path('M202 348h67m-22-22 22 22-22 22',CORAL,10)+path('M401 82q-32 26 3 54-58-1-52-42 7-22 49-12Z',NAVY,6,AMBER)
def never_late():
    body=''
    for x in [59,207,355]:body+=group(clock(plain=True),x,98,.52)+path(f'm{x+18} 229 22 22 42-49',TEAL,12)
    body+=text('∞',255,407,156)+path('m188 443 35 28 77-67',TEAL,13)
    return body
SCENES={
 'coffee-price-v1':(price(coffee()),'Ask about the coffee price; no amount or full native reply is printed.'),
 'cake-price-v1':(price(cake()),'Ask about cake after coffee. The tag is an open euro price question, not an availability question.'),
 'three-cakes-coffee-v1':(group(coffee(),188,65,.9)+''.join(group(cake(),x,281,.95) for x in [67,202,337]),'The assigned order contains three cakes and one coffee; count the cakes, not thirty or three coffees.'),
 'clarify-money-v1':(group(euro_question(),149,102,1.25)+path('M115 362q135 105 282-25m-27 0 27 0-7 27',CORAL,12),'Ask for the amount again. The amount spoken by the partner is not exposed visually.'),
 'pay-ten-v1':(path('M96 86h320v167H96Z',NAVY,9,TEAL)+text('10',256,199,83)+path('M77 402h358M133 403v47M383 403v47M256 277v98m-27-27 27 27 27-27',NAVY,12),'The shopper offers a ten-euro note toward the counter. This is assigned payment, not the change received or the partner’s spoken total.'),
 'lukas-age-question-v2':(lukas(),'Fixed boy Lukas and a cake marked with an unknown-age question, not counted candles, an actual birthday event or the learner’s age. Birutė remains the narrator/recorded voice; no numeric child age is exposed.'),
 'work-now-v1':(work_days(False),'In the assigned practice schedule, the currently marked day is highlighted for working now; another work day follows. No full-day exclusivity or specific hours are implied.'),
 'work-next-day-v1':(work_days(True),'The same practice schedule highlights the next work day, relative to the marked current day. No real date or hours are invented.'),
 'study-today-lt-v1':(study_today(),'The current practice day includes Lithuanian study as well as work. The language flag is a course-language cue, not learner nationality; no full target words are printed.'),
 'meeting-place-question-v1':(place_question(),'Ask where the meeting will be. No incoming proposed time or place answer is exposed.'),
 'hurry-cafe-time-question-v1':(hurry_cafe(),'The source explicitly has the learner hurry to the café. An open clock question supplies the response goal without exposing the incoming 12:30 or proposed 12:00.'),
 'wake-seven-v2':(wake_seven(),'An assigned seven-o’clock wake-up routine, with correct short hour hand, numeric7:00, rising arrow and morning sun. This is a response goal, not a real learner habit or bedtime.'),
 'wash-coffee-v2':(wash_coffee(),'A neutral face-washing symbol followed by coffee in the assigned morning routine; no learner identity or gender trait is drawn.'),
 'home-cook-dinner-v1':(home_dinner(),'Return home and then cook the evening meal in the assigned routine; no exact home address or meal preference is invented.'),
 'never-late-v2':(never_late(),'The assigned arrival record is consistently on time: checked clock symbols and an always marker. It is interpreted with the native question about lateness; no real learner record or specific appointment time is claimed.')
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
    (OUT/'candidates.json').write_text(json.dumps(dict(assets=rows,approval='pending',production_bindings_changed=False,unbound_drafts=[dict(id='lt-context-lukas-age-question-v1',reason='Three decorative candles could imply a false child age; v2 uses an unknown-age question.'),dict(id='lt-context-never-late-v1',reason='A slashed question clock could mean no clock/time rather than punctuality; v2 uses checked arrival clocks with an always marker.'),dict(id='lt-context-wake-seven-v1',reason='Hour hand was longer than the minute hand; v2 fixes their lengths and adds the assigned numeric7:00.'),dict(id='lt-context-wash-coffee-v1',reason='Tap and soap alone did not specify self-washing; v2 adds a neutral face-washing symbol.')]),ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps(dict(previews=len(rows),production_bindings_changed=False)))
if __name__=='__main__':main()
