"""Build editable, actor-neutral SVG cue candidates for the corrected cv13 conversation."""
import hashlib,json
from pathlib import Path
from playwright.sync_api import sync_playwright

R=Path(__file__).resolve().parents[1]
SVG=R/'docs/art-direction/dialogue-context';REC=R/'docs/art-direction/dialogue-context-records'
OUT=R/'output/cv13-holiday-art-candidates-3.190'
for p in (SVG,REC,OUT):p.mkdir(parents=True,exist_ok=True)
N='#14264e';T='#00b9b0';A='#ffb900';C='#ff6657';P='#fff8ee'
def path(d,stroke=N,sw=9,fill='none'):
 return f'<path d="{d}" stroke="{stroke}" stroke-width="{sw}" fill="{fill}" stroke-linecap="round" stroke-linejoin="round"/>'
def rect(x,y,w,h,fill=P,rx=12,stroke=N,sw=7):
 return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def circle(x,y,r,fill=A,stroke=N,sw=7):
 return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def group(body,x,y,s=1):return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def person(color=T):return circle(48,28,20,A)+f'<path d="M9 120V86q0-35 39-35t39 35v34Z" fill="{color}" stroke="{N}" stroke-width="8" stroke-linejoin="round"/>'
def calendar(mark=T):return rect(10,20,150,126,P,10)+path('M10 55h150M46 7v27m78-27v27',N,8)+''.join(rect(x,y,17,16,mark if (x,y)==(100,83) else P,2,N,3) for x,y in [(29,68),(65,68),(100,68),(29,99),(65,99),(100,99)])
def sun():return circle(64,64,27,A)+path('M64 14v-14M64 128v-14M14 64H0m128 0h-14M28 28l-10-10m92 92-10-10m0-72 10-10M18 110l10-10',T,7)
def star(cx=75,cy=75,r=55):return path('M75 8 91 56l50 1-39 29 14 49-41-28-41 28 14-49L9 57l50-1Z',A,7,A)
def bus():
 b=rect(8,24,144,90,T,15)+rect(20,36,42,37,P,5,N,5)+rect(69,36,42,37,P,5,N,5)+rect(119,36,23,37,P,5,N,5)
 return b+circle(40,121,12,N,N,2)+circle(120,121,12,N,N,2)
def suitcase():
 return rect(10,36,122,97,A,12)+path('M43 36V18h55v18M69 36v97M16 84h110',N,8)+rect(100,48,20,23,P,3,N,4)
def briefcase():
 return rect(8,42,144,92,A,10,N,8)+path('M47 42V22q0-10 11-10h43q11 0 11 10v20M8 79h144M73 72v15h16V72',N,8)+rect(17,92,126,32,P,4,N,5)
def day_panel(selected,accent):
 cells=[(28,72),(81,72),(134,72),(28,121),(81,121),(134,121)]
 body=rect(5,5,190,187,P,12,N,8)+path('M5 47h190M48 0v30m104-30v30',N,7)
 return body+''.join(rect(x,y,36,32,accent if i==selected else P,4,N,4) for i,(x,y) in enumerate(cells))
def waving_person():
 return circle(56,32,20,A)+path('M18 144V96q0-36 38-36t38 36v48Z',T,8,T)+path('M31 82 15 58M82 82 109 48 112 31',N,9,T)+path('M112 31l-8-17m8 17 12-14m-12 14 18-3',N,7)+path('M127 17q20 7 24 25m-31-34q31 4 39 31',C,5)
def train():
 b=rect(18,13,124,105,P,22,N,8)+rect(29,28,43,34,T,5,N,5)+rect(88,28,40,34,T,5,N,5)
 return b+path('M47 118 28 145m66-27 19 27m-87 0h110M37 86h76',N,8)+circle(47,86,7,C,N,3)+circle(105,86,7,C,N,3)
def smiling():return circle(64,64,53,A)+circle(45,49,4,N,N,2)+circle(82,49,4,N,N,2)+path('M37 73q27 30 55 0',N,6)
def thought():
 b=path('M18 73q-9-38 34-48 39-15 65 9 27-12 34 14 7 23-19 30H45q-15 0-15-13Z',N,7,P)
 return b+circle(42,119,8,P)+circle(24,139,5,P)+path('M44 41q2-18 20-14 16 7 0 20-12 9-11 20m1 12v2',T,6)

assets={
 'holiday-seaside-v1':(group(sun(),44,58,.9)+path('M35 275q54-30 108 0t108 0 108 0 108 0',T,12)+path('M35 335q54-30 108 0t108 0 108 0 108 0',T,12)+path('M35 397q54-30 108 0t108 0 108 0 108 0',N,9)+group(suitcase(),354,325,.58), 'Summer seaside holiday with travel luggage; no date, resort or companion is specified.'),
 'visit-friends-v1':(group(rect(0,0,193,210,P,8,N,9)+path('M96 0v210M96 112q40-32 70 0',N,8,T),61,147,1.25)+group(person(T),286,219,.8)+group(person(T),372,219,.8)+path('M182 353h85m-21-20 21 20-21 20',A,9),'The plan is to visit friends at their home; they are not shown travelling together.'),
 'one-week-v1':(group(rect(0,0,390,285,P,18,N,8)+path('M0 58h390M62 0v42m266-42v42',N,8)+''.join(rect(x,y,65,63,A,7,N,5) for x,y in [(28,83),(118,83),(208,83),(298,83),(73,174),(163,174),(253,174)]),61,114,.95),'A stay lasts one week, represented by seven equal day spaces; it is not a specific calendar date.'),
 'no-train-choose-bus-v1':(group(train(),55,187,.9)+path('M55 208 182 342m0-134L55 342',C,12)+group(bus(),267,204,1.0)+path('M295 370h99m-22-21 22 21-22 21',T,9),'Decline the train and choose the bus; no departure time or route is supplied.'),
 'invite-yes-fun-v1':(group(person(T),75,211,.9)+group(person(T),354,211,.9)+path('M193 279h100m-20-21 20 21-20 21',T,10)+group(smiling(),188,102,.8)+group(star(75,75,55),218,333,.38)+path('M281 179l17 17 34-43',T,11), 'Accept Jonas joining the holiday plan and react positively; this is a fictional practice branch, not a saved preference.'),
 'invite-think-v1':(group(person(T),354,211,.9)+group(thought(),130,118,1.45)+group(calendar(),94,302,.56),'Keep the invitation open while thinking; no agreement, refusal or real learner preference is implied.'),
 'tomorrow-work-v1':(group(day_panel(2,T),13,145,.79)+path('M174 245h157m-22-22 22 22-22 22',T,10)+group(day_panel(3,A),348,145,.79)+group(briefcase(),189,358,.72),'Two adjacent calendar cells show a one-day step; the next-day panel links to a clear briefcase. No job or hours are supplied.'),
 'good-luck-bye-v1':(group(star(),46,165,1.0)+path('M164 302h105m-22-21 22 21-22 21',T,9)+group(waving_person(),303,173,.95),'Wish Jonas good luck, then show an open-hand wave goodbye; the two acts remain distinct.'),
}
def wrap(body):return f'<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512"><rect x="16" y="16" width="480" height="480" rx="48" fill="{P}" stroke="{T}" stroke-width="12"/>{body}</svg>'
def main():
 rows=[]
 with sync_playwright() as w:
  b=w.chromium.launch(channel='chrome',headless=True);p=b.new_page(viewport={'width':512,'height':512})
  for key,(body,meaning) in assets.items():
   aid='lt-dialogue-'+key;svg=SVG/(aid+'.svg');png=SVG/(aid+'.png');record=REC/(aid+'.json')
   assert not svg.exists() and not png.exists() and not record.exists(),aid
   data=wrap(body);svg.write_text(data,encoding='utf8');p.set_content('<style>body{margin:0}</style>'+data);p.locator('svg').screenshot(path=str(png),omit_background=True)
   row={'id':aid,'asset_key':key,'generator':'editable native SVG','native_source':svg.relative_to(R).as_posix(),'master':png.relative_to(R).as_posix(),'meaning':meaning,'status':'PRIVATE_ART_CANDIDATE','review_status':'pending','asset':'pics/art-v2/'+aid+'.webp','roles':'Actor-neutral visual; learner gender is not depicted.'}
   record.write_text(json.dumps(row,ensure_ascii=False,indent=2)+'\n',encoding='utf8');row['native_sha256']=hashlib.sha256(svg.read_bytes()).hexdigest();rows.append(row)
  b.close()
 manifest=OUT/'manifest.json';manifest.write_text(json.dumps({'status':'PRIVATE_ART_CANDIDATES_PENDING_REVIEW','scene':'cv13','assets':rows},ensure_ascii=False,indent=2)+'\n',encoding='utf8')
 print(json.dumps({'scene':'cv13','candidates':len(rows),'public_assets_written':False,'manifest':str(manifest.relative_to(R))}))
if __name__=='__main__':main()
