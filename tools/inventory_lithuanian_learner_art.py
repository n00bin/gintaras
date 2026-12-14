"""Prepare a review queue for Lithuanian first-person artwork; never approve it."""
import json,re
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'output/lithuanian-learner-art';OUT.mkdir(parents=True,exist_ok=True)
source=json.loads((ROOT/'output/bilingual-image-audit/inventory.json').read_text(encoding='utf8'))
rows=[x for x in source['languages']['lt']['items'] if x['picture'].startswith('art') and re.match(r'^(Aš\b|Man\b|Mano\b|Mane\b|Ne, aš\b|Taip, aš\b|Rytoj aš\b|Vakar aš\b)',x['word'])]
(OUT/'inventory.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',13)
for start in range(0,len(rows),20):
    page=Image.new('RGB',(1000,5*215),'#fff8ee');draw=ImageDraw.Draw(page)
    for index,row in enumerate(rows[start:start+20]):
        x=index%4*250;y=index//4*215
        with Image.open(ROOT/('pics/'+row['picture']+'.webp')) as source_image:
            preview=source_image.convert('RGBA');preview.thumbnail((148,148));page.paste(preview,(x+48,y+4),preview)
        draw.text((x+8,y+155),row['id']+' '+row['word'][:31],font=font,fill='#14264e')
        draw.text((x+8,y+177),row['picture'].split('/')[-1][:34],font=font,fill='#14264e')
    page.save(OUT/f'review-{start//20+1}.png')
print(json.dumps({'candidate_cards':len(rows),'sheets':(len(rows)+19)//20}))
