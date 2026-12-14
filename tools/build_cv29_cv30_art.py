"""Build private editable image cues for lake plans and the late-arrival scene."""
import hashlib,json
from pathlib import Path
from playwright.sync_api import sync_playwright
from build_cv13_holiday_art import R,N,T,A,C,P,path,rect,circle,group,star,person,calendar,sun,wrap
O=R/'output/cv29-cv30-art-candidates-3.191';O.mkdir(parents=True,exist_ok=True)
SVG=R/'docs/art-direction/dialogue-context';REC=R/'docs/art-direction/dialogue-context-records'
def cloud():return path('M20 88q-16-28 20-43 14-37 48-20 20-4 24 19 28-6 34 20 6 24-20 24H44',N,8,P)+path('M54 96l-9 18m42-18-9 18m43-18-9 18',T,8)
def lake():return path('M10 84q40-25 80 0t80 0 80 0 80 0 80 0 80 0',T,10)+path('M10 130q40-25 80 0t80 0 80 0 80 0 80 0 80 0',N,8)+path('M10 177q40-25 80 0t80 0 80 0 80 0 80 0 80 0',T,7)
def cup(coffee=False):
 b=rect(12,32,120,96,A if coffee else T,14)+path('M132 54h20q16 0 16 18t-16 18h-20',N,8)
 b+=path('M44 22q-14-14 0-28m31 28q-14-14 0-28m31 28q-14-14 0-28',N,6)
 return b+(path('M54 73q18-22 36 0-18 22-36 0Z',N,5,'#8b542b')+path('M58 73q18-18 29 0',P,3) if coffee else path('M102 25 140 9v28m-38-12v60',P,5)+rect(91,79,23,27,'#fff8ee',3,N,5)+path('M140 9l14-2v18l-14 10Z',A,4,A))
def footprint():
 return '<ellipse cx="19" cy="9" rx="9" ry="11" fill="#00b9b0" stroke="#14264e" stroke-width="2"/><ellipse cx="19" cy="25" rx="14" ry="8" fill="#00b9b0" stroke="#14264e" stroke-width="2"/><circle cx="8" cy="35" r="4" fill="#00b9b0" stroke="#14264e" stroke-width="2"/><circle cx="16" cy="39" r="4" fill="#00b9b0" stroke="#14264e" stroke-width="2"/><circle cx="24" cy="39" r="4" fill="#00b9b0" stroke="#14264e" stroke-width="2"/><circle cx="32" cy="35" r="4" fill="#00b9b0" stroke="#14264e" stroke-width="2"/>'
def cake():return path('M16 96 97 28l67 68v49H16Z',A,8,A)+path('M16 96 97 28l67 68H16Z',P,5)+path('M16 96 97 28v51l-81 67Z',A,5)+path('M97 79l67 17v49l-67-16Z',T,6)+path('M16 145h148M30 82q16 7 32-3t34-4q16 4 28-4t25 9M39 126h42M108 126h35',N,6)+path('M70 62q9-11 18 0t18 0',C,6)
def plate(crumbs=False):
 b=circle(82,82,68,P,N,8)+circle(82,82,45,P,T,5)
 if crumbs:b+=circle(55,71,4,A,N,2)+circle(86,93,5,A,N,2)+circle(106,63,3,A,N,2)
 return b
def mark(ok=True):return circle(70,70,59,P,T if ok else C,8)+(path('M38 72l20 21 43-47',T,11) if ok else path('M43 43l54 54m0-54-54 54',C,11))
def therm():return circle(73,121,24,T)+rect(61,12,24,109,P,12,N,7)+path('M73 87v34',T,10)+path('M39 25 31 33m8 0-8-8m90 0 8 8m-8 0 8-8',N,4)
def station():return path('M8 142h168M22 152V61L91 22l69 39v91M41 77V62h100v15M42 142V86m98 56V86M10 163h166M22 174h12m17 0h12m17 0h12m17 0h12m17 0h12m17 0h12',N,7,P)+rect(59,100,66,9,T,4,N,5)+path('M66 109v19m52-19v19M55 128h78',N,6)
def clock(h):
 import math
 body=circle(80,80,69,P,N,8);hx=80+35*math.sin(math.radians(h*30));hy=80-35*math.cos(math.radians(h*30))
 return body+path(f'M80 80L{hx:.1f} {hy:.1f}M80 80L80 39',N,9)+circle(80,80,6,A,N,2)
def sorry():return circle(69,35,20,A)+path('M27 138V93q0-37 42-37t42 37v45M68 90l18 25-18 17-17-17Z',T,8,T)+path('M51 116h34',N,6)
def thought():return path('M16 79Q5 45 40 32q26-30 56-7 27-11 43 11 20 28-5 43H36q-18 0-20-13Z',N,7,P)+circle(39,108,8,P,N,5)+circle(21,128,5,P,N,4)+path('M79 45v31m0 12v3',T,7)
def map_restaurant():
 b=path('M17 18 65 8v151l-48 11Zm48-10 46 13v147l-46-10Zm46 13 48-13v152l-48 8Z',N,7,P)
 # Draw a restaurant storefront on the map: striped awning, door and tableware marker.
 return b+path('M87 61 96 38h49l9 23Z',A,5,A)+path('M87 61h67m-55 0v-8m16 8v-15m16 15v-15m14 15v-8',N,5)+rect(94,63,49,42,P,3,N,5)+rect(113,81,14,24,T,2,N,4)+path('M103 72v23m-6-17h12m-6-8v14m33-9v20',N,4)+circle(132,145,22,A)+path('M132 132v18m0 8v2',N,5)
def phone():return rect(34,4,98,170,N,15)+rect(44,19,78,128,P,8,N,4)+path('M57 44h53M57 63h44M57 82h57M78 150h11',T,7)+path('M149 45q18 12 0 25m9-36q35 25 0 50',C,5)
def bed_sleep():return rect(5,84,165,52,T,12)+rect(5,54,62,40,A,12)+path('M7 136v23m162-23v23M60 89q35-27 65 0',N,8)+path('M99 45q25-20 44 0m-32-22q23-16 42 0',T,6)
def hand_wave():return path('M47 124V70q0-12 10-12t10 12V24q0-12 11-12t11 12v43V32q0-12 11-12t11 12v38V46q0-12 11-12t11 12v48q0 43-37 50-35 6-48-20Z',A,7)+path('M134 20q20 8 22 26m-34-39q31 7 37 33',C,5)
def bundle(body):return body

assets={
 'lake-rain-decline-v1':(group(cloud(),78,50,.95)+group(lake(),32,263,.98)+path('M95 290 177 373m0-83-82 83',C,12),'Rain over the lake with a decline mark; supports the fictional no-go-today reason.'),
 'accept-not-eaten-v1':(group(mark(True),54,163,.65)+group(plate(),250,190,.85),'Agreement mark beside an untouched plate; the practice response accepts the new weather and says no meal has happened yet.'),
 'coffee-cup-v1':(group(cup(True),179,177,1.1),'A steaming coffee cup with a coffee bean mark; a fictional ordering choice.'),
 'tea-cake-v1':(group(cup(False),47,191,.9)+group(cake(),280,226,.85),'A tea cup with a hanging tea bag and tag beside a slice of cake; a fictional ordering choice.'),
 'cold-water-going-v1':(group(lake(),15,258,.95)+group(therm(),353,164,.75)+group(footprint(),83,163,.92)+group(footprint(),145,207,.92)+group(footprint(),208,251,.92),'Cold lake water with a clear trail of footprints approaching the shore; the learner is going, not shown swimming.'),
 'sister-joins-agree-v1':(group(person(T),62,219,.8)+group(person(T),185,219,.8)+group(person(T),330,219,.8)+path('M149 180h73m-20-19 20 19-20 19',A,8)+group(mark(True),370,97,.42),'Two people joining the lake plan with a third and an agreement mark; the sister is Jonas’s, not the learner’s.'),
 'station-two-deal-bye-v1':(group(station(),43,207,.78)+group(clock(2),331,165,.72)+path('M174 331h107m-22-21 22 21-22 21',T,8)+group(hand_wave(),330,335,.42),'A fixed station platform and two o’clock clock cue the agreed meeting; a wave marks the goodbye.'),
 'late-apology-clock-v1':(group(clock(10),64,187,.75)+path('M185 259h108m-21-21 21 21-21 21',C,9)+group(clock(11),326,187,.75)+group(sorry(),198,332,.48),'The fictional meeting time was ten and it is now eleven; apology gesture marks the late arrival.'),
 'reason-forgot-v1':(group(calendar(),103,169,.95)+group(thought(),278,160,.72)+path('M190 265h68m-17-17 17 17-17 17',C,8),'A calendar reminder and thought bubble cue the fictional choice “I forgot”; it is not a learner memory judgement.'),
 'reason-restaurant-location-v1':(group(map_restaurant(),143,153,1.0)+group(thought(),286,159,.72),'A map shows a restaurant storefront with a question bubble; a fictional reason choice, not a real location claim.'),
 'deny-repair-location-v1':(group(mark(False),35,190,.55)+group(map_restaurant(),197,174,.83)+path('M62 371h95m-22-21 22 21-22 21',T,8),'No mark followed by a map with a restaurant storefront; correct the misunderstanding without adding a real address.'),
 'missed-message-v1':(group(phone(),110,154,.95)+group(path('M8 48Q35 12 67 48 35 84 8 48Z',N,7,P)+circle(38,48,10,T,N,4),319,207,.85)+path('M309 211 378 274',C,9),'A text message and an eye crossed out; the fictional response says it was not seen.'),
 'morning-sleep-v1':(group(sun(),52,136,.8)+group(bed_sleep(),200,245,1.0),'Morning sun over a bed with sleep marks; no actual learner sleep habit is implied.'),
 'ate-already-v1':(group(plate(True),177,178,1.0)+group(mark(True),319,310,.45),'An already-finished plate with a check; a fictional yes branch, not a saved food preference.'),
 'not-eaten-yet-v1':(group(clock(11),60,187,.8)+group(plate(),299,237,.8)+path('M178 285h89m-20-19 20 19-20 19',T,8),'An eleven o’clock clock before an untouched plate; a fictional not-yet branch.'),
 'next-time-apology-v1':(group(calendar(),59,179,.85)+path('M226 275h76m-20-20 20 20-20 20',T,8)+group(sorry(),324,244,.8),'Next-time calendar cue with an apology gesture; accept the request and apologise again, with no explicit promise invented.')
}
def main():
 rows=[]
 with sync_playwright() as w:
  b=w.chromium.launch(channel='chrome',headless=True);p=b.new_page(viewport={'width':512,'height':512})
  for key,(body,meaning) in assets.items():
   aid='lt-dialogue-'+key;svg=SVG/(aid+'.svg');png=SVG/(aid+'.png');record=REC/(aid+'.json')
   # These are generated private candidates for this exact scene set; rebuild in place on review iteration.
   code=wrap(body);svg.write_text(code,encoding='utf8');p.set_content('<style>body{margin:0}</style>'+code);p.locator('svg').screenshot(path=str(png),omit_background=True)
   row={'id':aid,'asset_key':key,'generator':'editable native SVG','native_source':svg.relative_to(R).as_posix(),'master':png.relative_to(R).as_posix(),'meaning':meaning,'status':'PRIVATE_ART_CANDIDATE','review_status':'pending','asset':'pics/art-v2/'+aid+'.webp','roles':'Actor-neutral; learner gender and real preferences are not depicted.'}
   record.write_text(json.dumps(row,ensure_ascii=False,indent=2)+'\n',encoding='utf8');row['native_sha256']=hashlib.sha256(svg.read_bytes()).hexdigest();rows.append(row)
  b.close()
 (O/'manifest.json').write_text(json.dumps({'status':'PRIVATE_ART_CANDIDATES_PENDING_REVIEW','scenes':['cv29','cv30'],'assets':rows},ensure_ascii=False,indent=2)+'\n',encoding='utf8')
 print(json.dumps({'scenes':['cv29','cv30'],'candidates':len(rows),'public_assets_written':False,'manifest':str((O/'manifest.json').relative_to(R))}))
if __name__=='__main__':main()
