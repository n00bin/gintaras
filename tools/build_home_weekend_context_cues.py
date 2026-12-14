"""Create private editable diagrams for the next Lithuanian home/weekend path."""
import json, math
from pathlib import Path
from playwright.sync_api import sync_playwright

R = Path(__file__).resolve().parents[1]
SVG = R / 'docs/art-direction/dialogue-context'
RECORDS = R / 'docs/art-direction/dialogue-context-records'
SVG.mkdir(parents=True, exist_ok=True)
RECORDS.mkdir(parents=True, exist_ok=True)
N, T, A, C, P = '#14264e', '#00b9b0', '#ffb900', '#ff6657', '#fff8ee'

def path(d, color=N, width=12, fill='none'):
    return f'<path d="{d}" stroke="{color}" stroke-width="{width}" fill="{fill}" stroke-linecap="round" stroke-linejoin="round"/>'
def rect(x,y,w,h,fill=P,rx=14,stroke=N,sw=8):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def circle(x,y,r,fill=A,stroke=N,sw=8):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def group(body,x,y,s=1): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def cup(color=T):
    return rect(20,25,92,83,color,10)+path('M112 44h18q16 0 16 17t-16 17h-18M37 18q-12-13 0-26M66 18q-12-13 0-26M94 18q-12-13 0-26',N,7)
def tea_cup():
    return rect(20,25,92,83,T,10)+path('M112 44h18q16 0 16 17t-16 17h-18M72 18v38m0 0q-14 0-14 13t14 13',N,7)+rect(59,82,26,24,A,4,N,4)
def coffee_cup():
    return rect(20,25,92,83,A,10)+path('M112 44h18q16 0 16 17t-16 17h-18M39 67q13-19 26 0t26 0',N,7)+path('M52 57c-10-13 6-23 18-11 12-12 28-2 18 11-11 13-25 18-36 0Z',N,3,'#5a3825')
def person(x,y,color=T):
    return group(circle(46,30,20,A)+f'<path d="M9 118v-29q0-38 37-38t37 38v29Z" fill="{color}" stroke="{N}" stroke-width="8" stroke-linejoin="round"/>',x,y,.9)
def house():
    return path('M60 175V70L180 0l120 70v105H60Z',N,10,A)+rect(100,104,66,71,P,5)+rect(208,104,46,71,C,5)+rect(176,83,22,92,T,3)
def thermometer():
    return circle(75,126,31,T)+rect(61,18,28,105,P,14)+path('M75 100v26',T,11)+path('M38 26l9 9m-9 0 9-9m54 2 9 9m-9 0 9-9',T,4)
def window(opened=True):
    b=rect(0,0,160,140,P,4,N,10)+path('M80 0v140M0 70h160',N,8)
    if opened: b+=path('M87 11l54-29v126l-54 21',T,9,P)
    return b
def ball():
    return circle(75,75,66,A)+path('M10 75h130M31 20q50 55 0 110M119 20q-50 55 0 110M75 8q-29 67 0 134',N,7)
def music():
    return path('M62 92V16l75-14v80M62 37l75-14',T,10)+circle(40,98,20,C)+circle(114,84,20,A)
def clock(hour, minute=0):
    # Seven/eight are visual practice choices. Other cues do not claim a real schedule.
    hx=80+34*math.sin(math.radians((hour+minute/60)*30));hy=80-34*math.cos(math.radians((hour+minute/60)*30))
    mx=80+48*math.sin(math.radians(minute*6));my=80-48*math.cos(math.radians(minute*6))
    hands=f'M80 80L{hx:.1f} {hy:.1f}M80 80L{mx:.1f} {my:.1f}'
    return circle(80,80,70,P)+path(hands,N,11)+circle(80,77,7,C,N,4)+''.join(circle(80+49*__import__('math').sin(i*__import__('math').pi/6),80-49*__import__('math').cos(i*__import__('math').pi/6),3,N,N,2) for i in range(12))
def cinema():
    return rect(8,15,146,100,N,12)+path('M12 47h138M35 17l23 30m25-30 23 30m24-30 22 30',P,8)+path('M37 122v21m90-21v21M24 143h118',N,8)+path('M58 62l38 19-38 19Z',A,0,A)
def cafe():
    return rect(10,10,140,124,P,10)+path('M0 42h160M80 8v128',N,8)+group(cup(),36,52,.55)+path('M45 150h72',T,8)
def case():
    return rect(10,42,120,90,A,12)+path('M45 42V20h50v22M70 42v90M15 88h110',N,9)+rect(99,53,23,24,P,4,N,5)+path('M104 61h13',T,4)
def book():
    return path('M8 25Q45 8 80 28v105Q45 85 8 103ZM80 28q35-20 72-3v78q-37-18-72 5Z',P,8,T)+path('M26 51q22-8 38 0m-38 17q22-8 38 0m36-17q22-8 38 0',N,5)
def cooking():
    return rect(16,44,130,82,T,18)+path('M8 65h-20m180 0h-20M52 44V25h58v19M70 25V9m24 16V9',N,8)+path('M40 87q41 20 82 0',P,6)
def light():
    return circle(80,55,39,A)+path('M58 84v23h44V84M61 119h38M68 132h24',N,8)+path('M80 0v-13M20 28 8 16m132 12 12-12',T,7)
def calendar():
    return rect(7,20,146,130,P,10)+path('M7 54h146M42 8v26m75-26v26',N,8)+''.join(rect(x,y,17,16,T if (x,y)==(92,80) else P,2,N,3) for x,y in [(28,68),(60,68),(92,68),(28,99),(60,99),(92,99)])
def fork():
    return path('M29 15v40q0 18 16 18t16-18V15M45 15v119M126 15v119M126 15q-32 16-18 54h18',N,9)
def mark(ok=True):
    return circle(75,75,60,P, T if ok else C,9)+(path('M42 77l21 21 46-51',T,11) if ok else path('M47 47l56 56m0-56-56 56',C,11))
def face(tired):
    eyes=path('M30 48q9 8 18 0m34 0q9 8 18 0',N,6) if tired else circle(42,44,4,N,N,2)+circle(91,44,4,N,N,2)
    mouth='<ellipse cx="65" cy="77" rx="11" ry="15" fill="#25345d" stroke="#14264e" stroke-width="5"/>' if tired else path('M36 70q29 35 58 0',N,6)
    return circle(65,62,51,A)+eyes+mouth

def room_layout():
    # The small schematic only names spaces through familiar objects; no bathroom/door marker.
    body=rect(15,12,482,468,P,18,N,10)+path('M175 12v468M337 12v468',N,10)
    body+=group(rect(8,20,145,88,T,14)+rect(17,37,44,68,A,9)+rect(80,42,62,42,C,8),22,236,1)
    body+=group(rect(10,26,132,80,A,14)+path('M27 106V56h34v50M86 50h42v56',N,7),194,244,1)
    body+=group(rect(10,24,125,74,C,12)+path('M26 99V24m91 75V24M26 48h91',N,7),356,248,1)
    body+=circle(256,90,44,P)+path('M246 76q2-29 29-19 23 12 0 30-17 12-17 31',N,7)+circle(258,139,4,N,N,2)
    return body

scenes = {
 'rain-cold-v1': (group(path('M13 53q0-27 26-31 15-38 51-17 20 1 23 22 23-3 24 24 0 23-22 23H35q-22 0-22-21Z',N,7,P)+path('M42 65l-9 22m36-22-9 22m37-22-9 22',T,8),65,72,1.15)+group(thermometer(),295,183,.95), 'Raindrops and a cold thermometer set the current weather; no forecast or temperature is asserted.'),
 'flat-compliment-v1': (group(house(),148,82,1.0)+group(path('M14 84h112M24 83v-37q23-24 46 0v37M19 51h59',N,8,T),167,240,.9)+group(path('M45 79q-33-36-3-46 31 18 3 46m0 0q28-43 53-22-9 34-53 22',T,7)+path('M31 80h78l-9 29H40Z',N,6,A),319,322,.65), 'A small, welcoming flat interior as context for a guest’s compliment; no actual floor plan is claimed.'),
 'room-layout-v1': (room_layout(), 'A simple living room, kitchen and bedroom are already identified; the bathroom is not marked, preserving the question.'),
 'bathroom-question-v1': (group(house(),42,203,.5)+path('M176 252h55',N,7)+group(path('M8 86h120v24H8Zm0 0q8-50 48-50h45q27 0 27 28v22M29 111v18m81-18v18',N,8,P)+path('M37 73h50',T,6),276,244,.8)+group(path('M20 30q0-28 29-28 30 0 30 27 0 19-22 32v16',N,7)+circle(57,100,4,N,N,2),329,90,.72), 'A house and a separate bathroom symbol with a question; no room or door location is supplied.'),
 'tea-offer-v1': (group(tea_cup(),170,190,1.05)+group(person(0,0),62,225,.8)+path('M177 153q79-63 155 0',T,9), 'A host offers tea; this is the current scene, not a saved drink preference.'),
 'tea-accept-cold-v1': (group(tea_cup(),112,208,1.1)+group(thermometer(),303,200,.8)+path('M182 109v52m-20-19 20 20 20-20',T,9), 'The selected tea branch and the guest feeling cold; no persistent preference is implied.'),
 'coffee-request-v1': (group(tea_cup(),64,224,.78)+group(mark(False),105,212,.32)+group(coffee_cup(),278,224,.78)+path('M184 272h57m-19-19 19 19-19 19',T,9), 'The guest declines the offered tea and requests coffee; the image does not say the request was accepted.'),
 'cold-room-v1': (group(thermometer(),78,191,1.0)+group(window(True),266,206,1.0)+path('M184 245h57m-17-17 17 17-17 17',T,9), 'A cold room and open window prompt a response; no outside temperature or cause is stated.'),
 'close-window-v1': (group(window(True),43,214,.78)+path('M177 267h43m-17-17 17 17-17 17',C,9)+group(window(False),247,214,.78), 'An open window changes to a closed window; the requested action is grounded in the preceding exchange.'),
 'dark-room-v1': (rect(64,67,384,340,'#25345d',24,N,10)+'<path d="M256 155c-37 0-63 27-63 59 0 21 13 35 28 48v46h70v-46c15-13 28-27 28-48 0-32-26-59-63-59Z" fill="#d8d8d8" stroke="#fff8ee" stroke-width="9"/><path d="M230 323h52m-46 18h40" stroke="#fff8ee" stroke-width="9" stroke-linecap="round"/>', 'The room is dim before the learner is asked to turn on the light.'),
 'light-switch-v1': (rect(190,113,132,258,P,18,N,10)+rect(232,169,49,122,A,19,N,7)+path('M256 186v66',N,8)+path('M165 127h-42m42 230h-42',T,9), 'A wall switch in the dark room; no action is shown as already completed.'),
 'tired-happy-choice-v1': (group(face(True),65,209,.95)+group(face(False),314,209,.95)+path('M256 245v77',T,6)+'<text x="246" y="230" fill="#14264e" font-size="34" font-family="Arial">?</text>', 'Two emotional response possibilities are equally visible; no learner gender, feeling or answer is assumed.'),
 'hospitality-close-v1': (group(cup(),59,237,.7)+group(house(),317,244,.55)+path('M151 177q110-77 213 0',T,9)+group(person(0,0),188,301,.52), 'A neutral close to a visit where a drink was offered; no meal or served food is added to the story.'),
 'weekend-question-v1': (group(calendar(),177,147,1.0)+group(person(0,0),64,227,.7)+group(person(0,0,C),333,227,.7)+path('M205 111q54-51 109 0',T,8), 'Two friends begin a weekend conversation; no personal calendar or preference is filled in.'),
 'basketball-like-v1': (group(ball(),102,190,1.15)+group(mark(True),326,166,.75), 'Rūta asks about basketball and the learner can express liking it; not a cultural fact about everyone.'),
 'basketball-dislike-v1': (group(ball(),102,190,1.15)+group(mark(False),326,166,.75), 'Rūta asks about basketball and the learner can express disliking it; both answers remain valid.'),
 'hobby-options-v1': (group(book(),31,203,.8)+group(case(),192,211,.82)+group(cooking(),344,225,.8), 'Reading, travel and cooking are selectable fictional practice responses, not saved interests.'),
 'music-question-v1': (group(music(),187,171,1.05)+group(person(0,0),57,230,.6)+group(person(0,0,C),360,230,.6), 'Rūta asks about music; no liking or listening answer is preselected.'),
 'music-listen-v1': (group(music(),193,145,1.0)+path('M75 276q38-63 76 0t76 0 76 0',T,9)+group(person(0,0),52,248,.55), 'The response is about listening to music; the music itself is not a specific genre.'),
 'music-like-v1': (group(music(),173,169,1.0)+path('M258 347c-89-60-50-119 0-74 50-45 89 14 0 74Z',C,7,C), 'A positive reaction to music, without promising attendance at the concert.'),
 'saturday-concert-v1': (group(calendar(),105,169,.9)+group(music(),286,205,.9)+path('M110 366h292',N,8), 'A concert is a story event on Saturday; no venue, clock time, booking or attendance promise is supplied.'),
 'cinema-invite-v1': (group(cinema(),147,180,1.2)+group(calendar(),49,205,.65)+group(person(0,0),351,245,.65), 'A friend invites the learner to the cinema on Saturday; the cinema is the destination, not the meeting point.'),
 'time-offer-v1': (group(clock(7),91,195,1.05)+group(clock(8),282,195,1.05)+'<text x="243" y="157" fill="#14264e" font-size="40" font-family="Arial">?</text>', 'Two distinct possible meeting times, seven and eight; neither is accepted before the friend responds.'),
 'counter-time-v1': (group(clock(8),75,197,1.05)+group(mark(False),133,192,.4)+group(clock(7),285,197,1.05)+path('M223 270h45m-18-18 18 18-18 18',T,9), 'After the eight o’clock proposal, the friend counters with seven; this cue belongs only after that reply.'),
 'accept-seven-v1': (group(clock(7),171,183,1.1)+group(mark(True),315,301,.55), 'The learner accepts seven after the counterproposal; the clock is not a device calendar.'),
 'cafe-meeting-v1': (group(cafe(),75,194,1.15)+path('M275 263h117m-24-23 24 23-24 23',T,9)+group(cinema(),340,321,.48), 'The meeting point is by the café; the cinema remains a separate destination.'),
 'cinema-goodbye-v1': (group(calendar(),72,196,.9)+group(cinema(),284,212,.85)+path('M160 388q107 50 201-1',T,8), 'They have agreed to meet Saturday for the cinema; no real booking or additional time is implied.'),
 'saturday-late-message-v1': (group(clock(6,55),80,194,1.0)+group(person(0,0,C),326,219,.72)+path('M243 214q24-38 49 0t-50 0',C,9)+path('M224 299h45m-20-20 20 20-20 20',T,8)+group(calendar(),180,351,.38), 'At the existing 6:55 p.m. story stage, the learner is anticipating being late; no arrival after seven or elapsed delay is shown.'),
}

def wrap(body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512"><rect x="18" y="18" width="476" height="476" rx="52" fill="{P}" stroke="{T}" stroke-width="12"/>{body}</svg>'

def main():
    rows=[]
    with sync_playwright() as w:
        browser=w.chromium.launch(channel='chrome',headless=True)
        page=browser.new_page(viewport={'width':512,'height':512})
        for name,(body,meaning) in scenes.items():
            asset_id='lt-dialogue-'+name.removesuffix('-v1')+'-v6';svg=SVG/(asset_id+'.svg');png=SVG/(asset_id+'.png');record=RECORDS/(asset_id+'.json')
            assert not svg.exists() and not png.exists() and not record.exists(),asset_id
            code=wrap(body);svg.write_text(code,encoding='utf8')
            page.set_content('<style>html,body{margin:0;background:transparent}</style>'+code)
            page.locator('svg').screenshot(path=str(png),omit_background=True)
            data={'id':asset_id,'generator':'editable native SVG','native_source':svg.relative_to(R).as_posix(),'master':png.relative_to(R).as_posix(),'meaning':meaning,'status':'authoring-preview','review_status':'pending','role':'Actor-free semantic/context cue; no answer text or geographic claim','asset':'pics/art-v2/'+asset_id+'.webp'}
            record.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf8');rows.append(data)
        browser.close()
    out=R/'output/home-weekend-art-review-v6';out.mkdir(parents=True,exist_ok=True)
    assert not (out/'manifest.json').exists()
    (out/'manifest.json').write_text(json.dumps({'status':'PRIVATE_CANDIDATES_PENDING_ART_REVIEW','assets':rows},ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps({'candidates':len(rows),'public_assets_written':False,'status':'PRIVATE_CANDIDATES_PENDING_ART_REVIEW'}))

if __name__=='__main__':main()
