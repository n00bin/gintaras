"""Create two private actor-neutral CV7 recall-cue candidates; public assets stay untouched."""
import hashlib, json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'output/cv7-recall-art-3.198'
SVG=ROOT/'docs/art-direction/dialogue-context'
RECORDS=ROOT/'docs/art-direction/dialogue-context-records'
N,T,A,C,P='#14264e','#00b9b0','#ffb900','#ff6657','#fff8ee'

def frame(body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512"><rect x="18" y="18" width="476" height="476" rx="52" fill="{P}" stroke="{T}" stroke-width="12"/>{body}</svg>'

ART={
 'cv7-no-plans-ask-back-v1':('''
  <rect x="55" y="170" width="158" height="172" rx="16" fill="#fff8ee" stroke="#14264e" stroke-width="10"/>
  <path d="M55 216h158M91 153v35m86-35v35" fill="none" stroke="#14264e" stroke-width="10" stroke-linecap="round"/>
  <path d="M88 247h24m28 0h24M88 285h24m28 0h24" fill="none" stroke="#00b9b0" stroke-width="9" stroke-linecap="round"/>
  <circle cx="304" cy="230" r="31" fill="#ffb900" stroke="#14264e" stroke-width="8"/>
  <path d="M249 365v-56q0-40 55-40t55 40v56zM263 297l-35-26m90 26 35-26" fill="#00b9b0" stroke="#14264e" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/>
  <path d="M224 264l-20-16m163 16 20-16M304 178v-18" fill="none" stroke="#ff6657" stroke-width="8" stroke-linecap="round"/>
  <path d="M382 110h88v72h-53l-24 22v-22h-11z" fill="#fff8ee" stroke="#14264e" stroke-width="8" stroke-linejoin="round"/>
  <text x="425" y="163" text-anchor="middle" font-family="Arial" font-size="50" font-weight="700" fill="#00b9b0">?</text>
  <path d="M352 214q57 23 66 53m-15-5 16 5 3-17" fill="none" stroke="#00b9b0" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
 ''','A person shrugs beside a blank calendar, with a question bubble passed back toward a friend.'),
 'cv7-positive-music-listening-v1':('''
  <circle cx="184" cy="213" r="55" fill="#ffb900" stroke="#14264e" stroke-width="9"/>
  <path d="M105 386v-62q0-70 79-70t79 70v62z" fill="#00b9b0" stroke="#14264e" stroke-width="9" stroke-linejoin="round"/>
  <path d="M128 204v-15q0-58 56-58t56 58v15m-112 0v38q0 16 18 16h8v-55h-9q-17 0-17 17zm112 0v38q0 16-18 16h-8v-55h9q17 0 17 17z" fill="#fff8ee" stroke="#14264e" stroke-width="9" stroke-linejoin="round"/>
  <path d="M326 241v-93l91-17v96" fill="none" stroke="#00b9b0" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="304" cy="252" r="25" fill="#ff6657" stroke="#14264e" stroke-width="8"/>
  <circle cx="391" cy="235" r="25" fill="#ffb900" stroke="#14264e" stroke-width="8"/>
  <path d="M338 327c-48-34-29-70 0-45 29-25 48 11 0 45z" fill="#ff6657" stroke="#14264e" stroke-width="7" stroke-linejoin="round"/>
  <path d="M86 277q-27 26 0 52m194-52q27 26 0 52" fill="none" stroke="#14264e" stroke-width="9" stroke-linecap="round"/>
 ''','A person listens through headphones; music notes and a heart show a positive response.'),
}

def main():
    OUT.mkdir(parents=True,exist_ok=True);SVG.mkdir(parents=True,exist_ok=True);RECORDS.mkdir(parents=True,exist_ok=True)
    rows=[]
    with sync_playwright() as w:
        browser=w.chromium.launch(channel='chrome',headless=True);page=browser.new_page(viewport={'width':512,'height':512})
        for key,(body,meaning) in ART.items():
            svg=frame(body);source=SVG/f'lt-dialogue-{key}.svg';master=SVG/f'lt-dialogue-{key}.png';record=RECORDS/f'lt-dialogue-{key}.json'
            assert not any(x.exists() for x in (source,master,record)),key
            source.write_text(svg,encoding='utf8');page.set_content('<style>html,body{margin:0;background:transparent}</style>'+svg)
            page.locator('svg').screenshot(path=str(master),omit_background=True)
            row={'id':'lt-dialogue-'+key,'asset_key':key,'generator':'editable native SVG','native_source':source.relative_to(ROOT).as_posix(),'master':master.relative_to(ROOT).as_posix(),'meaning':meaning,'status':'PRIVATE_CANDIDATE','review_status':'pending','asset':'pics/art-v2/lt-dialogue-'+key+'.webp','roles':'Actor-neutral; no saved learner preference, gender or personal schedule is depicted.'}
            record.write_text(json.dumps(row,ensure_ascii=False,indent=2)+'\n',encoding='utf8');row['native_sha256']=hashlib.sha256(source.read_bytes()).hexdigest();rows.append(row)
        browser.close()
    (OUT/'manifest.json').write_text(json.dumps({'status':'PRIVATE_CANDIDATES_PENDING_VISUAL_REVIEW','assets':rows},ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    sheet=Image.new('RGB',(1030,370),'#fff8ee');draw=ImageDraw.Draw(sheet);font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',16)
    for i,row in enumerate(rows):
        x=i*515;draw.text((x+8,8),row['asset_key'],font=font,fill=N)
        with Image.open(ROOT/row['master']) as im:
            sheet.paste(im.resize((300,300),Image.Resampling.LANCZOS),(x+8,42),im.resize((300,300),Image.Resampling.LANCZOS))
            for size,dx in [(112,318),(56,440)]:
                preview=im.copy();preview.thumbnail((size,size),Image.Resampling.LANCZOS);sheet.paste(preview,(x+dx,80),preview)
    sheet.save(OUT/'contact-sheet.png')
    print(json.dumps({'candidates':len(rows),'manifest':str((OUT/'manifest.json').relative_to(ROOT)),'public_assets_written':False}))

if __name__=='__main__':main()
