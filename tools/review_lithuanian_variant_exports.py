"""Build transparent-asset QA sheets. This creates evidence, never approval or application references."""
import json,math
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'output/lithuanian-learner-art/review-current';OUT.mkdir(parents=True,exist_ok=True)
rows=[];issues=[]
for folder in ['lt-learner-records','lt-identity-records']:
    for p in sorted((ROOT/'docs/art-direction'/folder).glob('*.json')):
        r=json.loads(p.read_text(encoding='utf8'))
        if r.get('review_status')=='approved' or not r.get('asset'):continue
        asset=ROOT/r['asset']
        with Image.open(asset) as im:
            if im.size!=(512,512) or im.mode!='RGBA':issues.append({'id':r['id'],'issue':'invalid size or mode'})
            else:
                alpha=im.getchannel('A')
                if alpha.getextrema()!=(0,255) or any(alpha.getpixel(point)!=0 for point in [(0,0),(511,0),(0,511),(511,511)]):issues.append({'id':r['id'],'issue':'transparency or corner failure'})
        rows.append({'id':r['id'],'asset':r['asset'],'record':p.relative_to(ROOT).as_posix()})
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',12)
for start in range(0,len(rows),16):
    batch=rows[start:start+16]
    for theme,bg,fg in [('light','#fff8ee','#14264e'),('dark','#14264e','#fff8ee')]:
        sheet=Image.new('RGB',(960,math.ceil(len(batch)/4)*180),bg);d=ImageDraw.Draw(sheet)
        for i,r in enumerate(batch):
            x=i%4*240;y=i//4*180
            with Image.open(ROOT/r['asset']) as im:
                for size,dx in [(112,10),(56,160)]:
                    cue=im.copy();cue.thumbnail((size,size));sheet.paste(cue,(x+dx,y+8),cue)
            label=r['id'].removeprefix('lt-').replace('-female-v1','').replace('-',' ')
            d.text((x+7,y+137),label[:34],font=font,fill=fg)
        sheet.save(OUT/f'page-{start//16+1}-{theme}.png')
(OUT/'inventory.json').write_text(json.dumps({'rows':rows,'issues':issues,'pages':math.ceil(len(rows)/16)},indent=2)+'\n',encoding='utf8')
print(json.dumps({'pending_exports':len(rows),'issues':issues,'pages':math.ceil(len(rows)/16)}))
