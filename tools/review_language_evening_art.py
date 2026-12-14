"""Export visual QA sheets for the six story panels; does not approve or bind them."""
import json
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
r=Path(__file__).resolve().parents[1];out=r/'output/language-evening-art-review';out.mkdir(parents=True,exist_ok=True)
names=['arrival','chat','drinks','cups','reading','goodbye'];font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',14)
for theme,bg,fg in [('light','#fff8ee','#14264e'),('dark','#14264e','#fff8ee')]:
    sheet=Image.new('RGB',(1110,500),bg);draw=ImageDraw.Draw(sheet)
    for i,name in enumerate(names):
        d=json.loads((r/('docs/art-direction/language-evening-records/lt-language-evening-'+name+'-v1.json')).read_text(encoding='utf8'))
        with Image.open(r/d['asset']) as asset:
            asset.load();assert asset.mode=='RGBA' and asset.getchannel('A').getextrema()==(0,255)
            x=(i%3)*370;y=(i//3)*250;draw.text((x+8,y+8),name+' 170 / 112 / 56px',font=font,fill=fg)
            for size,dx in [(170,8),(112,188),(56,310)]:
                small=asset.copy();small.thumbnail((size,size),Image.Resampling.LANCZOS);sheet.paste(small,(x+dx,y+40),small)
    sheet.save(out/('art-'+theme+'.png'))
print('Saved two scale/background sheets; review remains pending.')
