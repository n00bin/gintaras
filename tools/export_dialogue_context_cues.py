"""Export latest editable cue versions and QA sheets; never grants approval."""
import hashlib,json,math,re
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
r=Path(__file__).resolve().parents[1];records=r/'docs/art-direction/dialogue-context-records';latest={}
for p in records.glob('*.json'):
    d=json.loads(p.read_text(encoding='utf8'));stem,version=re.fullmatch(r'(.+)-v(\d+)',d['id']).groups()
    if stem not in latest or int(version)>latest[stem][0]:latest[stem]=(int(version),p,d)
assert len(latest)>=12
rows=[]
for _,p,d in latest.values():
    target=r/d['asset']
    if target.exists():assert d.get('export_sha256')==hashlib.sha256(target.read_bytes()).hexdigest(),target
    else:
        with Image.open(r/d['master']) as im:
            assert im.size==(512,512) and im.mode=='RGBA' and im.getchannel('A').getextrema()==(0,255)
            im.save(target,'WEBP',quality=90,method=6)
        d.update(status='exported',review_status='pending',export_sha256=hashlib.sha256(target.read_bytes()).hexdigest(),bytes=target.stat().st_size);p.write_text(json.dumps(d,indent=2)+'\n',encoding='utf8')
    rows.append(d)
out=r/'output/dialogue-context-art-review';out.mkdir(parents=True,exist_ok=True);font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',12)
for theme,bg,fg in [('light','#fff8ee','#14264e'),('dark','#14264e','#fff8ee')]:
    sheet=Image.new('RGB',(1110,math.ceil(len(rows)/3)*250),bg);draw=ImageDraw.Draw(sheet)
    for i,d in enumerate(rows):
        x=i%3*370;y=i//3*250;draw.text((x+8,y+6),d['id'].replace('lt-dialogue-','')+' 170/112/56',font=font,fill=fg)
        with Image.open(r/d['asset']) as im:
            for size,dx in [(170,8),(112,188),(56,310)]:
                small=im.copy();small.thumbnail((size,size),Image.Resampling.LANCZOS);sheet.paste(small,(x+dx,y+35),small)
    sheet.save(out/('art-'+theme+'.png'))
(out/'exports.json').write_text(json.dumps({'assets':rows,'approval':'pending'},indent=2)+'\n',encoding='utf8')
print(json.dumps({'exports':len(rows),'approval':'pending'}))
