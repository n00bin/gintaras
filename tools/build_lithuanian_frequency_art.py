"""Editable matched frequency cues: all, some, one and zero marked occasions."""
import json,subprocess,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
DIR=ROOT/'docs/art-direction/lt-frequency';RECORDS=ROOT/'docs/art-direction/lt-frequency-records'
DIR.mkdir(parents=True,exist_ok=True);RECORDS.mkdir(parents=True,exist_ok=True)
SELECTED={'always':list(range(8)),'sometimes':[0,2,5,7],'rarely':[2],'never':[]}
def main():
  with sync_playwright() as p:
    browser=p.chromium.launch(channel='chrome',headless=True);page=browser.new_page(viewport={'width':512,'height':512},device_scale_factor=1)
    for meaning,selected in SELECTED.items():
      key='lt-frequency-'+meaning+'-v1'
      body='<rect x="31" y="69" width="450" height="388" rx="42" fill="#fff3dc" stroke="#00b9b0" stroke-width="17"/><path d="M42 145V110Q42 80 73 80H439Q470 80 470 110V145Z" fill="#ff6657"/><path d="M146 45V100M366 45V100" stroke="#ffb900" stroke-width="26" stroke-linecap="round"/>'
      for i in range(8):
        x=98+(i%4)*105;y=232+(i//4)*137
        body+=f'<rect x="{x-41}" y="{y-43}" width="82" height="86" rx="18" fill="'+('#00b9b0' if i in selected else '#fff3dc')+'" stroke="#14264e" stroke-width="7"/>'
        if i in selected:body+=f'<path d="M{x-22} {y}l16 18 30-36" fill="none" stroke="#14264e" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>'
      svg='<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">'+body+'</svg>'
      path=DIR/(key+'.svg');path.write_text(svg,encoding='utf8')
      page.set_content('<style>html,body{margin:0;background:transparent}</style>'+svg)
      png=DIR/(key+'.png');page.locator('svg').screenshot(path=str(png),omit_background=True)
      record={'id':key,'source':str(png),'generator':'deterministic editable SVG','native_source':path.relative_to(ROOT).as_posix(),'prompt':'Matched frequency cue: '+meaning+'. Eight comparable occasions; '+str(len(selected))+' marked. No English, actor or gender marker. Counts are schematic contrasts, not exact definitions or a calendar week.','references':['pics/art-v2/'+meaning+'.webp'],'marked_occasions':len(selected),'total_occasions':8,'status':'generated','review_status':'awaiting-review'}
      rp=RECORDS/(key+'.json');rp.write_text(json.dumps(record,indent=2)+'\n',encoding='utf8')
      subprocess.run([sys.executable,str(ROOT/'tools/export_course_art.py'),str(rp)],check=True,cwd=ROOT)
    browser.close()
if __name__=='__main__':main()
