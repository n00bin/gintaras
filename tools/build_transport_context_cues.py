"""Editable bus-ticket/taxi context cues, separate from train or running scenes."""
import argparse,json
from playwright.sync_api import sync_playwright
from build_dialogue_context_cues import r,folder,records,wrap,group,path,question,money,NAVY,TEAL,AMBER,CORAL,CREAM

def text(t,x,y,size=28):return f'<text x="{x}" y="{y}" text-anchor="middle" fill="{NAVY}" font-family="Arial,sans-serif" font-size="{size}" font-weight="700">{t}</text>'
def bus():return f'<path d="M0 18Q0 0 18 0h176q26 0 26 26v94H0Z" fill="{TEAL}" stroke="{NAVY}" stroke-width="8"/>'+''.join(f'<rect x="{x}" y="20" width="38" height="39" rx="4" fill="{CREAM}" stroke="{NAVY}" stroke-width="5"/>' for x in [15,63,111])+path('M171 18h28l5 38h-33Z',NAVY,5,CREAM)+''.join(f'<circle cx="{x}" cy="121" r="18" fill="{NAVY}"/><circle cx="{x}" cy="121" r="8" fill="{CREAM}"/>' for x in [40,180])+path('M8 87h141M177 72v36',NAVY,5)
def taxi():return path('M0 68l35-15 34-40h100l37 40 34 15v66H0Z',NAVY,8,AMBER)+path('M80 26h72l27 36H53Z',NAVY,6,CREAM)+path('M117 27v34M25 92h27M191 92h26',NAVY,6)+''.join(f'<circle cx="{x}" cy="133" r="19" fill="{NAVY}"/><circle cx="{x}" cy="133" r="8" fill="{CREAM}"/>' for x in [46,195])+f'<rect x="98" y="-13" width="44" height="24" rx="5" fill="{CREAM}" stroke="{NAVY}" stroke-width="6"/>'
def bed():return path('M0 0v104M0 65h151v39M0 42h43v23H0Z',NAVY,9,CREAM)+path('M43 65V25h78q30 0 30 30v10Z',NAVY,8,TEAL)
def time_question(arrival):
    x=347 if arrival else 47
    body=path('M89 296H421m-24-24 24 24-24 24',TEAL,13)+f'<circle cx="89" cy="296" r="12" fill="{CORAL}"/><circle cx="421" cy="296" r="12" fill="{AMBER}"/>'+group(bus(),137,340,.95)+text('Vilnius',89,270,25)+text('Kaunas',421,270,25)
    body+=f'<circle cx="{x+59}" cy="132" r="58" fill="{CREAM}" stroke="{NAVY}" stroke-width="9"/>'+path(f'M{x+59} 82v8M{x+59} 174v8M{x+9} 132h8M{x+101} 132h8',NAVY,7)+group(question(),x+30,91,.58)+path(f'M{x+59} 195V229',CORAL,9)
    return body

scenes={
 'bus-ticket-kaunas':(path('M81 120h350v183H81v-49q34-15 0-30Z',NAVY,10,CREAM)+text('Kaunas',257,198,44)+path('M128 241h253',TEAL,9)+group(bus(),151,328,.95),'A bus ticket destination is Kaunas. The native place label supplies the destination; it does not print the request or assign learner gender.'),
 'bus-departure-time':(time_question(False),'Ask about the time at the start of the Vilnius-to-Kaunas bus journey. The clock/question is at the origin, not arrival; no answer time is printed.'),
 'bus-arrival-time':(time_question(True),'Ask about the time at the Kaunas end of the same bus journey. The clock/question is at the destination, not departure; no answer time is printed.'),
 'bus-bay-question':(group(bus(),70,187,1.15)+path('M397 280V411M369 411h57',NAVY,10)+f'<rect x="355" y="203" width="84" height="77" rx="9" fill="{CREAM}" stroke="{NAVY}" stroke-width="8"/>'+question(356,89,.7),'An open location question about the bus boarding bay. No left/right answer is supplied before the clerk speaks.'),
 'bus-bay-left':(group(bus(),87,94,1.35)+path('M419 374H105m37-36-37 36 37 36',CORAL,20),'After the native direction, the bus boarding bays are to the left. This is a schematic direction cue, not a geographic station plan.'),
 'taxi-hotel-request':(group(taxi(),48,273,1.13)+group(bed(),281,78,1.05)+path('M279 268q55-24 73-69m-27 12 27-12 5 30',CORAL,13),'A taxi ride is requested toward the hotel/bed symbol. No hotel name or learner appearance is invented.'),
 'show-hotel-address':(path('M196 88h239v288H196Z',NAVY,10,CREAM)+group(bed(),236,119,.93)+path('M232 265h166M232 303h112',TEAL,10)+path('M65 390q55-8 108-68m-29 5 29-5-3 29',CORAL,13)+question(57,125,.72),'The hotel address card is available to show the driver; lines stand for an address without inventing a real personal address.'),
 'taxi-fare-question':(group(taxi(),60,85,1.1)+group(money(),74,329,1.25)+question(344,302,.75),'Ask about the price of the taxi ride before an amount is given. The banknote has no numeric answer.'),
 'taxi-start':(group(taxi(),74,133,1.48)+path('M105 407h300m-32-30 32 30-32 30',CORAL,17),'The fare has been given and the taxi is ready to begin moving. Vehicle motion, not running or catching a train.'),
 'taxi-stop-here':(group(taxi(),52,216,1.12)+f'<circle cx="409" cy="335" r="26" fill="{CORAL}" stroke="{NAVY}" stroke-width="8"/>'+path('M320 335h52',TEAL,11)+'<text x="326" y="192" font-family="Segoe UI Emoji" font-size="132">✋</text>','Ask the taxi to stop at the indicated current place. A clear open-palm stop glyph and marker do not invent a traffic sign or exact street location.')
}

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--only',nargs='+',choices=list(scenes));parser.add_argument('--version',type=int,default=1);args=parser.parse_args();assert args.version>=1
    with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True);p=b.new_page(viewport={'width':512,'height':512})
        for name,(body,meaning) in scenes.items():
            if args.only and name not in args.only:continue
            id='lt-dialogue-'+name+'-v'+str(args.version);svg=folder/(id+'.svg');png=folder/(id+'.png');record=records/(id+'.json');assert not any(f.exists() for f in [svg,png,record]),id
            code=wrap(body);svg.write_text(code,encoding='utf8');p.set_content('<style>html,body{margin:0;background:transparent}</style>'+code);p.locator('svg').screenshot(path=str(png),omit_background=True)
            record.write_text(json.dumps(dict(id=id,generator='editable native SVG',native_source=svg.relative_to(r).as_posix(),master=png.relative_to(r).as_posix(),meaning=meaning,status='authoring-preview',review_status='pending',role='Actor-free bus-ticket/taxi context cue, not geographic navigation',asset='pics/art-v2/'+id+'.webp'),indent=2)+'\n',encoding='utf8')
        b.close()
    print(json.dumps(dict(authoring_previews=len(args.only or scenes),production_bindings_changed=False)))

if __name__=='__main__':main()
