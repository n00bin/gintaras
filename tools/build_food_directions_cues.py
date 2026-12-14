"""Actor-free, editable context diagrams for the next food/directions conversations."""
import argparse,json
from playwright.sync_api import sync_playwright
from build_dialogue_context_cues import r,folder,records,wrap,group,path,question,train,NAVY,TEAL,AMBER,CORAL,CREAM


def plate(x=0,y=0,s=1):
    return group(f'<circle cx="75" cy="75" r="68" fill="{CREAM}" stroke="{NAVY}" stroke-width="8"/><circle cx="75" cy="75" r="43" fill="{AMBER}" stroke="{NAVY}" stroke-width="6"/>',x,y,s)


def shaker():
    return f'<path d="M26 39h76l17 115H9Z" fill="{CREAM}" stroke="{NAVY}" stroke-width="8"/><path d="M26 39V15Q64-5 102 15v24Z" fill="{TEAL}" stroke="{NAVY}" stroke-width="8"/>'+''.join(f'<circle cx="{x}" cy="22" r="4" fill="{NAVY}"/>' for x in [43,64,85])


def receipt():
    return path('M0 0h133v177l-17-11-16 11-17-11-17 11-17-11-16 11-16-11L0 177Z',NAVY,8,CREAM)+path('M24 39h85M24 70h52M24 101h85M24 139h85',TEAL,9)


def left_route(detail=False):
    body=path('M370 424V100M370 235H96','#dbd5c7',46)+group(train(),49,90,.85)+f'<circle cx="370" cy="424" r="18" fill="{CORAL}" stroke="{NAVY}" stroke-width="7"/>'
    body+=path('M370 394V235H155m28-24-28 24 28 24',TEAL,15)
    if detail:body+=f'<circle cx="125" cy="235" r="17" fill="{AMBER}" stroke="{NAVY}" stroke-width="7"/>'+path('M386 424h46M108 267v38',CORAL,8)
    return body


scenes={
 'salt-request':(group(shaker(),281,113,1.15)+plate(52,295,.82)+path('M337 319Q287 375 202 375m26-23-26 23 26 23',CORAL,16), 'A salt shaker is out of reach beyond the diner’s plate; an arrow requests it toward the diner. It does not imply salt was already passed.'),
 'table-two':(plate(87,176,.8)+plate(303,176,.8)+path('M71 335h370M103 335v89M409 335v89',NAVY,11)+f'<rect x="103" y="89" width="90" height="38" rx="13" fill="{TEAL}" stroke="{NAVY}" stroke-width="8"/><rect x="319" y="89" width="90" height="38" rx="13" fill="{TEAL}" stroke="{NAVY}" stroke-width="8"/>','Two places and two chairs for the learner and Jonas; the table request is for two, without assigning learner appearance.'),
 'recommendation':(path('M63 129h228v260H63Z',NAVY,10,CREAM)+path('M92 168h170M92 204h96M92 241h142M92 277h126M92 313h166',TEAL,10)+question(343,151,.9)+path('M325 370q-13 30-53 30m16-18-16 18 23 9',CORAL,12),'The menu is open and the diner asks the waitress for a recommendation. No specific food answer is prescribed.'),
 'bill-request':(group(receipt(),291,76,1.08)+plate(59,287,.85)+path('M338 308Q285 387 202 387m25-24-25 24 25 24',CORAL,15),'The meal is finished and the diner requests the receipt toward their place; a request rather than completed payment.'),
 'food-enjoyed':(plate(78,215,1.15)+f'<path d="M326 322v-95l32-51q17-7 22 10l-5 44h48q24 0 19 24l-14 68Z" fill="{AMBER}" stroke="{NAVY}" stroke-width="9"/><path d="M298 232h28v90h-28Z" fill="{TEAL}" stroke="{NAVY}" stroke-width="8"/>','A positive reaction to the meal in the current story; a plate and approval gesture, with no answer text.'),
 'straight-left-station':(left_route(),'One illustrative junction: go forward, then left toward a railway station. Not the earlier right-turn route and not geographic navigation.'),
 'here-there-station':(left_route(True),'The same forward-then-left schematic, with separate current-position and station markers; native speech supplies here and there. Not geographic navigation.'),
 'map-request':(path('M65 163l126-45 126 45 126-45v239l-126 45-126-45-126 45Z',NAVY,10,CREAM)+path('M191 118v239M317 163v239',TEAL,8)+path('M96 302l67-34 66 28 53-47 106-20','#dbd5c7',14)+question(342,38,.66)+path('M244 372l-13-28-13 28m13-28v91',CORAL,13),'A folded map is requested for the route; no actual destination or right/left instruction is invented.'),
 'station-distance':(group(train(),57,102,1.13)+f'<circle cx="410" cy="340" r="19" fill="{CORAL}" stroke="{NAVY}" stroke-width="7"/>'+path('M103 395h302m-23-23 23 23-23 23M126 372l-23 23 23 23',TEAL,13)+question(343,105,.7),'An open question about the distance between the current position and railway station, without answering near/far or inventing a route.'),
}


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--only',nargs='+',choices=list(scenes));args=parser.parse_args()
    with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True);p=b.new_page(viewport={'width':512,'height':512})
        for name,(body,meaning) in scenes.items():
            if args.only and name not in args.only:continue
            id='lt-dialogue-'+name+'-v1';svg=folder/(id+'.svg');png=folder/(id+'.png');record=records/(id+'.json')
            assert not any(f.exists() for f in [svg,png,record]),id
            code=wrap(body);svg.write_text(code,encoding='utf8');p.set_content('<style>html,body{margin:0;background:transparent}</style>'+code);p.locator('svg').screenshot(path=str(png),omit_background=True)
            record.write_text(json.dumps(dict(id=id,generator='editable native SVG',native_source=svg.relative_to(r).as_posix(),master=png.relative_to(r).as_posix(),meaning=meaning,status='authoring-preview',review_status='pending',role='Actor-free scene/communicative-intent cue, not a universal lexical definition',asset='pics/art-v2/'+id+'.webp'),indent=2)+'\n',encoding='utf8')
        b.close()
    print(json.dumps(dict(authoring_previews=len(args.only or scenes),production_bindings_changed=False)))


if __name__=='__main__':main()
