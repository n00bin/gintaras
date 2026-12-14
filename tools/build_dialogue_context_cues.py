"""Editable actor-free dialogue diagrams; authoring previews only until reviewed/exported."""
import argparse,json
from pathlib import Path
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parents[1];folder=r/'docs/art-direction/dialogue-context';folder.mkdir(parents=True,exist_ok=True)
records=r/'docs/art-direction/dialogue-context-records';records.mkdir(parents=True,exist_ok=True)
NAVY='#14264e';TEAL='#00b9b0';AMBER='#ffb900';CORAL='#ff6657';CREAM='#fff8ee'
def wrap(body):return '<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512"><rect x="18" y="18" width="476" height="476" rx="52" fill="'+CREAM+'" stroke="'+TEAL+'" stroke-width="12"/>'+body+'</svg>'
def group(body,x=0,y=0,s=1):return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def path(d,color=NAVY,width=12,fill='none'):return f'<path d="{d}" stroke="{color}" stroke-width="{width}" fill="{fill}" stroke-linecap="round" stroke-linejoin="round"/>'
def question(x=0,y=0,s=1):return group(path('M20 30C20-7 84-10 84 28c0 22-32 24-32 48',NAVY,13)+'<circle cx="52" cy="101" r="8" fill="'+NAVY+'"/>',x,y,s)
def briefcase():return '<rect x="0" y="38" width="160" height="112" rx="17" fill="'+AMBER+'" stroke="'+NAVY+'" stroke-width="10"/>'+path('M52 38V10h56v28M3 76q77 48 154 0',NAVY,10)+'<rect x="67" y="80" width="26" height="29" rx="4" fill="'+CREAM+'" stroke="'+NAVY+'" stroke-width="7"/>'
def heart():return path('M80 119C-24 51 15-24 80 19c65-43 104 32 0 100Z',CORAL,6,CORAL)
def head():return '<circle cx="45" cy="28" r="24" fill="'+AMBER+'" stroke="'+NAVY+'" stroke-width="7"/><path d="M5 110V87c0-46 80-46 80 0v23Z" fill="'+TEAL+'" stroke="'+NAVY+'" stroke-width="7"/>'
def house():return path('M0 60L80 0l80 60v96H0Z',NAVY,9,AMBER)+path('M57 154V84h46v70',NAVY,8,CREAM)
def globe():return '<circle cx="80" cy="80" r="75" fill="'+CREAM+'" stroke="'+NAVY+'" stroke-width="8"/><ellipse cx="80" cy="80" rx="36" ry="75" fill="none" stroke="'+TEAL+'" stroke-width="7"/>'+path('M8 80h144M22 38h116M22 122h116',TEAL,7)
def reciprocal(icon):return group(icon,177,166,1)+group(head(),58,185,.85)+group(head(),381,185,.85)+path('M89 138C170 49 342 49 423 138M403 112l20 26-33-2',TEAL,12)+path('M423 365C342 454 170 454 89 365M110 390l-21-25 33 2',CORAL,12)
def restaurant():return '<circle cx="76" cy="76" r="50" fill="'+AMBER+'" stroke="'+NAVY+'" stroke-width="8"/>'+path('M0 21v41q0 18 16 18V143M16 21v40M32 21v41q0 18-16 18M145 143V21q-36 14-23 67h23',NAVY,10)
def road(clarified):
    body=path('M100 422V95M100 215h310','#dbd5c7',48)+group(restaurant(),342,75,.63)+'<circle cx="100" cy="422" r="19" fill="'+CORAL+'" stroke="'+NAVY+'" stroke-width="7"/>'
    if clarified:body+=path('M100 395V215h280M351 190l29 25-29 25',TEAL,16)
    else:body+=path('M100 395V340',TEAL,14)+question(164,255,.72)+path('M77 144l23-24 23 24M248 192l24 23-24 23',CORAL,10)
    return body
def money():return '<rect x="0" y="0" width="139" height="76" rx="10" fill="'+TEAL+'" stroke="'+NAVY+'" stroke-width="8"/><circle cx="70" cy="38" r="24" fill="'+CREAM+'" stroke="'+NAVY+'" stroke-width="7"/>'
def train():return '<rect x="0" y="28" width="96" height="108" rx="15" fill="'+TEAL+'" stroke="'+NAVY+'" stroke-width="7"/><path d="M110 28h62l48 35v73H110Z" fill="'+TEAL+'" stroke="'+NAVY+'" stroke-width="7"/>'+''.join('<rect x="'+str(x)+'" y="48" width="27" height="35" rx="4" fill="'+CREAM+'" stroke="'+NAVY+'" stroke-width="5"/>' for x in [13,56,123])+path('M178 51l25 20v22h-25Z',NAVY,5,CREAM)+path('M97 113h13M46 28L65 5l20 23M0 162h220M0 185h220',NAVY,5)+''.join('<circle cx="'+str(x)+'" cy="137" r="12" fill="'+NAVY+'"/>' for x in [20,76,131,197])+''.join(path(f'M{x} 154v38',NAVY,5) for x in [9,42,75,108,141,174,207])
def word_question():return path('M60 98h244v133H151l-54 49v-49H60Z',NAVY,10,CREAM)+''.join('<rect x="'+str(x)+'" y="152" width="25" height="25" rx="9" fill="'+TEAL+'"/>' for x in [110,164,218])+question(300,288,.98)+path('M159 294q25 71 98 66',TEAL,11)
def working_home():return group(house(),99,61,1.95)+'<rect x="157" y="238" width="200" height="119" rx="15" fill="'+CREAM+'" stroke="'+NAVY+'" stroke-width="12"/>'+path('M255 357v36M198 393h114',NAVY,12)+path('M191 279h55M191 309h123',TEAL,11)
def old_town():
    body=path('M41 426h430',NAVY,9)
    for x,y,w,h,color in [(63,185,112,237,AMBER),(187,113,133,309,'#ffe1a1'),(334,204,111,218,CORAL)]:
        body+=f'<path d="M{x} {y+45}l{w/2} -64 {w/2} 64v{h-45}H{x}Z" fill="{color}" stroke="{NAVY}" stroke-width="8"/>'
        for wy in [y+80,y+143]:
            body+=f'<path d="M{x+31} {wy+27}v-19q{w/2-31} -24 {w-62} 0v19Z" fill="{CREAM}" stroke="{NAVY}" stroke-width="6"/>'
        body+=f'<path d="M{x+w/2-18} 422v-45q18-26 36 0v45" fill="{CREAM}" stroke="{NAVY}" stroke-width="7"/>'
    return body+path('M66 458h60M157 458h75M264 458h74M369 458h62',TEAL,9)
scenes={
'work-question':(group(briefcase(),94,195,1.65)+question(332,95,.9),'An unknown job: a briefcase and an open question, without revealing the job.'),
'work-attitude':(group(briefcase(),61,220,1.5)+group(heart(),309,94,.8)+question(337,271,.7),'Ask about feelings toward the work already mentioned; no positive or negative answer is selected.'),
'reciprocal-origin':(reciprocal(globe()),'Exchange origins in both directions; neither participant is assigned a country.'),
'reciprocal-home':(reciprocal(house()),'Exchange where people live in both directions; no real address is asserted.'),
'unclear-route':(road(False),'A schematic unresolved route; the learner needs clarification, not an actual Vilnius walking map.'),
'straight-right':(road(True),'A schematic route goes forward from the starting point, then right to a restaurant; not geographic navigation.'),
'word-question':(word_question(),'Ask about the meaning of an expression in the native partner message; no answer words are printed.'),
'group-action':(group(head(),95,235,1.1)+group(head(),315,235,1.1)+question(193,75,1.0)+path('M184 351h61m-17-17 17 17-17 17',TEAL,10),'A question about two other participants and their activity; no learner gender or specific profession is assigned.'),
'pay-offer':(group(money(),151,318,1.4)+path('M255 274V109m-28 29 28-29 28 29',CORAL,16)+path('M132 80h248M150 80v94M362 80v94',NAVY,12),'Money is offered from the viewer toward the counter, without claiming payment has already happened.'),
'train-arrival':(group(train(),75,113,1.55)+path('M92 417h302m-29-27 29 27-29 27',CORAL,15)+path('M69 381h376',NAVY,10),'An approaching train in the current station context; this picture does not substitute for hearing the native question.'),
'restaurant-question':(group(restaurant(),73,186,1.55)+question(345,113,.86),'Find the restaurant from the current scene; no route has been supplied yet.'),
'work-home':(working_home(),'A work-from-home practice role; a house and computer, without asserting a real learner occupation.'),
'old-town':(old_town(),'Historic-looking buildings in the story; a schematic old-town context, not a geographic map or universal architectural definition.')}

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--only',nargs='+',choices=list(scenes));parser.add_argument('--version',type=int,default=1);args=parser.parse_args();assert args.version>=1;selected=args.only or list(scenes)
    with sync_playwright() as w:
      b=w.chromium.launch(channel='chrome',headless=True);p=b.new_page(viewport={'width':512,'height':512})
      for name in selected:
        body,meaning=scenes[name];id='lt-dialogue-'+name+'-v'+str(args.version);svg=folder/(id+'.svg');png=folder/(id+'.png');record=records/(id+'.json');assert not svg.exists() and not png.exists() and not record.exists(),id
        code=wrap(body);svg.write_text(code,encoding='utf8');p.set_content('<style>html,body{margin:0;background:transparent}</style>'+code);p.locator('svg').screenshot(path=str(png),omit_background=True)
        record.write_text(json.dumps({'id':id,'generator':'editable native SVG','native_source':svg.relative_to(r).as_posix(),'master':png.relative_to(r).as_posix(),'meaning':meaning,'status':'authoring-preview','review_status':'pending','role':'Actor-free semantic/context cue, not a universal word definition','asset':'pics/art-v2/'+id+'.webp'},indent=2)+'\n',encoding='utf8')
      b.close()
    print(json.dumps({'previews':len(selected),'public_assets_written':False,'approval':'pending'}))

if __name__=='__main__':main()
