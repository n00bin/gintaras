"""Create actor-free, editable name/origin cues without baked-in English labels."""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
DIR=ROOT/'docs/art-direction/lt-identity';DIR.mkdir(parents=True,exist_ok=True)
R=ROOT/'docs/art-direction/lt-identity-records';R.mkdir(parents=True,exist_ok=True)
navy='#14264e';teal='#00b9b0';coral='#ff6657';cream='#fff3dc';amber='#ffb900'
bodies={
'name':f'<path d="M178 95L226 44H286L334 95" fill="none" stroke="{teal}" stroke-width="20" stroke-linejoin="round"/><rect x="59" y="102" width="394" height="335" rx="36" fill="{cream}" stroke="{teal}" stroke-width="17"/><path d="M68 177H444" stroke="{coral}" stroke-width="92"/><rect x="116" y="245" width="279" height="99" rx="17" fill="#fff" stroke="{amber}" stroke-width="12"/><path d="M139 311H324" fill="none" stroke="{navy}" stroke-width="15" stroke-linecap="round"/><g transform="translate(365 342) rotate(38)"><path d="M-18 -78H18V44L0 77L-18 44Z" fill="{amber}" stroke="{navy}" stroke-width="7"/><path d="M-18 44H18L0 77Z" fill="{cream}"/><path d="M-6 67H6L0 77Z" fill="{navy}"/></g>',
'origin':f'<circle cx="256" cy="267" r="177" fill="{teal}" stroke="{cream}" stroke-width="12"/><g fill="none" stroke="{cream}" stroke-width="12"><path d="M79 267H433 M256 90C121 267 256 444 256 444 M256 90C391 267 256 444 256 444 M107 179Q256 229 405 179 M107 355Q256 305 405 355"/></g><path d="M313 161C259 91 298 35 347 35C398 35 434 91 381 161L347 204Z" fill="{coral}" stroke="{cream}" stroke-width="9"/><circle cx="347" cy="91" r="24" fill="{cream}"/><path d="M61 400H170 M134 364L170 400L134 436" fill="none" stroke="{amber}" stroke-width="21" stroke-linecap="round" stroke-linejoin="round"/>'}
with sync_playwright() as p:
    browser=p.chromium.launch(channel='chrome',headless=True)
    page=browser.new_page(viewport={'width':512,'height':512},device_scale_factor=1)
    for meaning,body in bodies.items():
        key='lt-personal-'+meaning+'-v1'
        svg='<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">'+body+'</svg>'
        (DIR/(key+'.svg')).write_text(svg,encoding='utf8')
        page.set_content('<style>html,body{margin:0;background:transparent}</style>'+svg)
        page.locator('svg').screenshot(path=str(DIR/(key+'.png')),omit_background=True)
        record={'id':key,'source':str(DIR/(key+'.png')),'generator':'deterministic editable SVG','prompt':'Actor-free '+meaning+' cue; no named person, male learner marker or baked-in English YOU. Actual personalized words stay in the UI.','native_source':f'docs/art-direction/lt-identity/{key}.svg','references':[f'pics/art-v2/semantic-personal-{meaning}.webp'],'status':'generated','review_status':'awaiting-review'}
        (R/(key+'.json')).write_text(json.dumps(record,indent=2)+'\n',encoding='utf8')
    browser.close()
print('Created 2 actor-free identity cues')
