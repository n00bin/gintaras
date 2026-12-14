"""Refine the cold-home and negative-meal cues after viewing their candidate sheet."""
import hashlib,json
from pathlib import Path
from playwright.sync_api import sync_playwright
from build_cv14_weekend_art import ROOT,SVG,RECORDS,assets

OUT=ROOT/'output/cv14-weekend-art-3.195';selected={'cv14-meal-not-liked-v1','cv14-home-cold-v1','cv14-meal-liked-price-v1','cv14-meal-price-v1'}
rows=[]
with sync_playwright() as w:
    browser=w.chromium.launch(channel='chrome',headless=True);page=browser.new_page(viewport={'width':512,'height':512})
    for key,(source,meaning) in assets().items():
        if key not in selected:continue
        svg=SVG/f'lt-dialogue-{key}.svg';png=SVG/f'lt-dialogue-{key}.png';record=RECORDS/f'lt-dialogue-{key}.json'
        svg.write_text(source,encoding='utf8');page.set_content('<style>body{margin:0}</style>'+source);page.locator('svg').screenshot(path=str(png),omit_background=True)
        details=json.loads(record.read_text(encoding='utf8'));details['meaning']=meaning;details['iteration']=(details.get('iteration') or 1)+1;details['status']='PRIVATE_ART_CANDIDATE';details['review_status']='pending';details['native_sha256']=hashlib.sha256(svg.read_bytes()).hexdigest();record.write_text(json.dumps(details,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
        row=next(x for x in json.loads((OUT/'manifest.json').read_text(encoding='utf8'))['assets'] if x['asset_key']==key);row['meaning']=meaning;row['native_sha256']=details['native_sha256'];rows.append(row)
    browser.close()
m=json.loads((OUT/'manifest.json').read_text(encoding='utf8'))
for row in rows:
    existing=next(x for x in m['assets'] if x['asset_key']==row['asset_key']);existing['meaning']=row['meaning'];existing['native_sha256']=row['native_sha256'];existing['iteration']=2
(OUT/'manifest.json').write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps({'refined':sorted(selected),'manifest':'output/cv14-weekend-art-3.195/manifest.json'}))
