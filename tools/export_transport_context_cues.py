"""Export only the ten new transport diagrams; approval is a separate visual step."""
import hashlib,json,math
from PIL import Image,ImageDraw,ImageFont
from build_transport_context_cues import r,scenes,records
out=r/'output/transport-context-art-review';out.mkdir(parents=True,exist_ok=True);rows=[]
for name in scenes:
    p=records/('lt-dialogue-'+name+('-v2.json' if name in ['taxi-stop-here','bus-departure-time','bus-arrival-time'] else '-v1.json'));d=json.loads(p.read_text(encoding='utf8'));dest=r/d['asset']
    if dest.exists():assert hashlib.sha256(dest.read_bytes()).hexdigest()==d.get('export_sha256')
    else:
        with Image.open(r/d['master']) as im:
            assert im.size==(512,512) and im.mode=='RGBA' and im.getchannel('A').getextrema()==(0,255)
            im.save(dest,'WEBP',quality=90,method=6)
        d.update(status='exported',review_status='pending',export_sha256=hashlib.sha256(dest.read_bytes()).hexdigest(),bytes=dest.stat().st_size);p.write_text(json.dumps(d,indent=2)+'\n',encoding='utf8')
    rows.append(d)
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',12)
for theme,bg,fg in [('light','#fff8ee','#14264e'),('dark','#14264e','#fff8ee')]:
    sheet=Image.new('RGB',(1110,math.ceil(len(rows)/3)*250),bg);draw=ImageDraw.Draw(sheet)
    for i,d in enumerate(rows):
        x=i%3*370;y=i//3*250;draw.text((x+8,y+6),d['id'].replace('lt-dialogue-','')+' 170/112/56',font=font,fill=fg)
        with Image.open(r/d['asset']) as im:
            for size,dx in [(170,8),(112,188),(56,310)]:
                small=im.copy();small.thumbnail((size,size),Image.Resampling.LANCZOS);sheet.paste(small,(x+dx,y+35),small)
    sheet.save(out/('export-'+theme+'.png'))
(out/'exports.json').write_text(json.dumps(dict(assets=rows,approval='pending'),indent=2)+'\n',encoding='utf8')
print(json.dumps(dict(exports=len(rows),approval='pending')))
