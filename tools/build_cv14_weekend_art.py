"""Build private, profile-neutral native SVG candidates for the cv14 weekend conversation."""
import hashlib,json
from pathlib import Path
from playwright.sync_api import sync_playwright
from build_home_weekend_context_cues import N,T,A,C,P,path,rect,circle,group,person,calendar,house,face,wrap

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'output/cv14-weekend-art-3.195'
SVG=ROOT/'docs/art-direction/dialogue-context'
RECORDS=ROOT/'docs/art-direction/dialogue-context-records'

def plate():return circle(82,82,68,P,N,8)+circle(82,82,45,P,T,5)

def assets():
    town=path('M8 104h494M23 102V34h93v68M134 102V18h100v84M256 102V45h92v57M370 102V27h112v75',N,7,P)+path('M39 51h18m24 0h18m-60 23h18m24 0h18m35-30h20m22 0h20m-62 28h20m22 0h20m44-9h19m25 0h19m-30 26h19m25 0h19m-352 0v-22h20v22m108 0V73h22v29m147 0V65h23v37',T,5)+group(person(0,0,A),205,174,1.4)
    fun=group(calendar(),91,61,.65)+group(person(0,0),95,225,.73)+group(person(0,0,C),321,225,.73)+path('M169 181q85-76 171 0',T,9)+group(face(False),210,36,.55)
    meet=group(person(0,0),80,196,.86)+group(person(0,0,C),325,196,.86)+path('M190 173q64-70 126 0m-21-18 21 18 21-23',T,9)+circle(255,92,12,A,N,4)
    restaurant=path('M88 170h338v24H88Zm28-2v108m280-108v108M176 167v-45q77-78 154 0v45M176 127h154m-124 0v-17m47 17v-32m47 32v-17',N,8,A)+group(plate(),115,286,.63)+group(plate(),296,286,.63)+path('M204 286v70m-12-70v31m24-31v31m-12 0v39m118-70v70m-14-70q16 24 0 48',T,7)
    liked=group(plate(),115,245,.95)+group(face(False),316,132,.53)+path('M268 302c-33-23-19-48 0-30 20-18 34 7 0 30Z',C,5,C)
    unhappy=circle(65,62,51,A)+circle(42,44,4,N,N,2)+circle(91,44,4,N,N,2)+path('M36 88q29-34 58 0',N,7)
    disliked=group(plate(),115,245,.95)+group(unhappy,316,132,.53)
    # Make the price cue legible without a sentence: an unusually tall coin stack and an upward arrow beside the bill.
    price=group(plate(),87,265,.74)+rect(258,185,148,208,P,14,N,7)+path('M280 218h100m-100 24h79m-79 24h89m-89 24h55',T,7)+circle(319,356,21,A,N,4)+circle(361,356,21,A,N,4)+circle(340,320,21,A,N,4)+path('M332 350v13m16-13v13M309 371v13m21-13v13M351 371v13m21-13v13M445 354v-77m-18 20 18-20 18 20',N,6)
    homecold=group(house(),68,104,1.12)+group(path('M65 20v82m-23-23 23 23 23-23m-23 0V29',T,10),327,109,.8)+circle(429,355,23,T,N,4)+rect(419,238,20,117,P,11,N,5)+path('M429 281v74m-54-90 8 8m100-8-8 8',C,7,T)
    tv=group(rect(237,125,211,151,N,15,N,3)+rect(251,139,183,119,P,8,N,3)+path('M318 168v61l54-30Z',C,3,C),1,1,1)
    viewer=group(person(0,0),50,244,.7)+rect(43,375,168,19,T,12,N,6)+path('M59 365q70-33 138 0m-126 30v23m116-23v23',N,7)
    strip=group(path('M27 105v38m22-38v38m23-38v38m22-38v38',T,6)+rect(18,92,90,67,'none',8,T,5),73,62,.65)
    film=tv+viewer+strip
    next_weekend=group(calendar(),83,66,.69)+group(person(0,0),105,243,.66)+group(person(0,0,C),325,243,.66)+path('M198 156q40-67 94-20m-14-4 14 4 3-15M313 184q-36 57-87 29m15 0-15-1-3 14',T,9)+group(face(False),218,61,.35)
    return {
      'cv14-weekend-fun-v1':(wrap(fun),'Two friends and a bright, positive reaction in a weekend scene.'),
      'cv14-town-stroll-v1':(wrap(town),'A person walking along a small town street.'),
      'cv14-meet-friend-v1':(wrap(meet),'Two people approach one another to meet.'),
      'cv14-restaurant-meal-v1':(wrap(restaurant),'Two diners share a meal at a restaurant table.'),
      'cv14-meal-liked-price-v1':(wrap(liked+price),'A meal and a positive reaction beside a bill with a tall coin stack and rising arrow, signalling high cost.'),
      'cv14-meal-not-liked-v1':(wrap(disliked),'A meal beside an unhappy reaction.'),
      'cv14-meal-price-v1':(wrap(price),'A meal beside a bill with a tall coin stack and rising arrow, signalling high cost.'),
      'cv14-home-cold-v1':(wrap(homecold),'A home with a cold-weather cue.'),
      'cv14-film-at-home-v1':(wrap(film),'A person watching a film at home.'),
      'cv14-next-weekend-v1':(wrap(next_weekend),'Two friends, a calendar and a repeating weekend arrow.')
    }

def main():
    OUT.mkdir(parents=True,exist_ok=True);SVG.mkdir(parents=True,exist_ok=True);RECORDS.mkdir(parents=True,exist_ok=True)
    rows=[]
    with sync_playwright() as w:
        browser=w.chromium.launch(channel='chrome',headless=True);page=browser.new_page(viewport={'width':512,'height':512})
        for key,(source,meaning) in assets().items():
            svg=SVG/f'lt-dialogue-{key}.svg';png=SVG/f'lt-dialogue-{key}.png';record=RECORDS/f'lt-dialogue-{key}.json'
            assert not any(p.exists() for p in (svg,png,record)),key
            svg.write_text(source,encoding='utf8');page.set_content('<style>body{margin:0}</style>'+source);page.locator('svg').screenshot(path=str(png),omit_background=True)
            row={'id':'lt-dialogue-'+key,'asset_key':key,'generator':'editable native SVG','native_source':svg.relative_to(ROOT).as_posix(),'master':png.relative_to(ROOT).as_posix(),'meaning':meaning,'status':'PRIVATE_ART_CANDIDATE','review_status':'pending','asset':'pics/art-v2/lt-dialogue-'+key+'.webp','roles':'Actor-neutral; no learner gender or personal weekend facts are depicted.'}
            record.write_text(json.dumps(row,ensure_ascii=False,indent=2)+'\n',encoding='utf8');row['native_sha256']=hashlib.sha256(svg.read_bytes()).hexdigest();rows.append(row)
        browser.close()
    (OUT/'manifest.json').write_text(json.dumps({'status':'PRIVATE_CV14_CANDIDATES_PENDING_VISUAL_REVIEW','assets':rows},ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps({'candidates':len(rows),'manifest':'output/cv14-weekend-art-3.195/manifest.json','public_assets_written':False}))

if __name__=='__main__':main()
