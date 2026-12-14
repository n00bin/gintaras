"""Derive female self figures from editable family diagrams; relatives stay unchanged."""
import hashlib,json,shutil,subprocess,sys,xml.etree.ElementTree as ET
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
DIR=ROOT/'docs/art-direction/lt-family';RECORDS=ROOT/'docs/art-direction/lt-family-records'
SOURCES={'sister':'semantic-sister-v2','brother':'semantic-brother-v2','aunt':'semantic-a1x-teta-v2','uncle':'semantic-a1x-dede-v2','male-cousin':'semantic-a1x-pusbrolis-v2','female-cousin':'semantic-a1x-pussesere-v2'}
def main():
    DIR.mkdir(parents=True,exist_ok=True);RECORDS.mkdir(parents=True,exist_ok=True)
    ns='{http://www.w3.org/2000/svg}';ET.register_namespace('',ns[1:-1])
    with sync_playwright() as w:
        browser=w.chromium.launch(channel='chrome',headless=True);p=browser.new_page(viewport={'width':512,'height':512})
        for meaning,base in SOURCES.items():
          for gender in ['male','female']:
            key='lt-family-'+meaning+'-'+gender+'-v2';ref=ROOT/('docs/art-direction/semantic-diagrams/'+base+'.svg')
            rp=RECORDS/(key+'.json')
            if rp.exists():assert json.loads(rp.read_text(encoding='utf8'))['review_status']=='awaiting-review','Refuse to replace approved artwork'
            source=ET.fromstring(ref.read_text(encoding='utf8'));figures=[g for g in source.findall(ns+'g') if any(t.text=='YOU' for t in g.findall(ns+'text'))];assert len(figures)==1
            own=figures[0];own.set('data-self','1')
            if gender=='female':own.insert(0,ET.Element(ns+'path',{'d':'M-28 8 Q-40 -38 0 -38 Q40 -38 28 8Z','fill':'#542c23'}))
            own.remove(own.find(ns+'text'))
            svg=ET.tostring(source,encoding='unicode');dest=DIR/(key+'.svg');dest.write_text(svg,encoding='utf8')
            p.set_content('<style>html,body{margin:0;background:transparent}</style>'+svg);png=DIR/(key+'.png');p.locator('svg').screenshot(path=str(png),omit_background=True)
            record={'id':key,'generator':'deterministic editable SVG','native_source':dest.relative_to(ROOT).as_posix(),'source':str(png),'prompt':'Use the existing family diagram with a '+gender+' yellow-shirted self figure. The female self has the matching bob hairstyle. Remove the English YOU label entirely. The yellow shirt marks perspective; a separate accessible UI key explains the colors without naming the kinship answer. Preserve every relative, highlighted target, relationship line, scale and color. Do not change the gender of the sister, brother, aunt, uncle or cousin. No letters or words in the image.','references':[ref.relative_to(ROOT).as_posix(),'pics/art-v2/'+base+'.webp'],'reference_sha256':hashlib.sha256(ref.read_bytes()).hexdigest(),'meaning':meaning,'gender':gender,'review_status':'awaiting-review','status':'generated'}
            master=ROOT/('docs/art-direction/masters/'+key+'.png')
            if master.exists():shutil.copyfile(png,master)
            rp.write_text(json.dumps(record,indent=2)+'\n',encoding='utf8')
            subprocess.run([sys.executable,str(ROOT/'tools/export_course_art.py'),str(rp)],cwd=ROOT,check=True)
        browser.close()
if __name__=='__main__':main()
