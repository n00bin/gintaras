"""Render reversible human-audit contact sheets from the bilingual runtime inventory."""
import hashlib,json,math,re
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parents[1]
O=R/'output/bilingual-image-audit-3.193'
I=json.loads((O/'inventory.json').read_text(encoding='utf8'))
DEST=O/'review-pages';DEST.mkdir(parents=True,exist_ok=True)
FONT=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',15)
SMALL=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',12)
PALE='#fff8ee';INK='#14264e';
manifest={'status':'PENDING_VISUAL_AUDIT','inventory_sha256':hashlib.sha256((O/'inventory.json').read_bytes()).hexdigest(),'sheets':[]}

def crop(path,size=118):
    with Image.open(R/path) as source:
        source.load();im=source.convert('RGBA');im.thumbnail((size,size))
        return im

def draw_pages(key,rows,display,per=24):
    folder=DEST/key;folder.mkdir(parents=True,exist_ok=True)
    cols=4;rows_per=math.ceil(per/cols);cw=272;ch=224
    for start in range(0,len(rows),per):
        subset=rows[start:start+per];sheet=Image.new('RGB',(cols*cw,rows_per*ch),PALE);d=ImageDraw.Draw(sheet)
        for j,row in enumerate(subset):
            x=(j%cols)*cw;y=(j//cols)*ch
            d.rounded_rectangle((x+5,y+5,x+cw-5,y+ch-6),radius=14,fill='white',outline='#d9d1c6',width=1)
            try:
                im=crop(row['file']);sheet.paste(im,(x+(cw-im.width)//2,y+10),im)
            except Exception as exc:
                d.text((x+12,y+32),'IMAGE LOAD ERROR',fill='#b00020',font=FONT)
            for k,line in enumerate(display(row)):
                d.text((x+12,y+137+k*18),line[:58],fill=INK if k==0 else '#46546c',font=FONT if k==0 else SMALL)
        page=folder/f'{start//per+1:03}.png';sheet.save(page)
        manifest['sheets'].append({'group':key,'page':page.relative_to(R).as_posix(),'rows':len(subset),'sha256':hashlib.sha256(page.read_bytes()).hexdigest()})

assets={x['file']:x for x in I['assets']}
personal_counts={}
for lang,letter in [('lt','Lithuanian'),('es','Spanish')]:
    rows=[]
    for a in I['assets']:
        uses=[u for u in a['uses'] if u.get('lang')==lang and u.get('type')=='vocabulary']
        if uses:
            words=[]
            for u in uses:
                text=f"{u.get('word','')} · {u.get('en','')}"
                if text not in words:words.append(text)
            rows.append({'file':a['file'],'label':words[0], 'other':f"+{len(words)-1} more mappings" if len(words)>1 else ''})
    rows.sort(key=lambda x:x['file'])
    draw_pages(f'{lang}-vocabulary',rows,lambda r:[r['label'],letter+' vocabulary cue',r['file'],r['other']],24)
    personal=[]
    for a in I['assets']:
        uses=[u for u in a['uses'] if u.get('lang')==lang and u.get('type')=='vocabulary' and re.match(r'^(?:I\b|I\s|I\'m\b|My\b|We\b|Our\b|You\b|Your\b)',u.get('en',''),re.I)]
        if uses:
            personal.append({'file':a['file'],'label':f"{uses[0].get('word','')} · {uses[0].get('en','')}",'other':f"+{len(uses)-1} more mappings" if len(uses)>1 else ''})
    for a in I['assets']:
        variants=[u for u in a['uses'] if u.get('lang')==lang and u.get('type')=='learner-profile-variant']
        for use in variants:
            personal.append({'file':a['file'],'label':f"{use.get('word','')} · {use.get('profile','')} profile variant",'other':'Reviewed learner-specific cue'})
    personal.sort(key=lambda x:x['file'])
    personal_counts[lang]=len(personal)
    draw_pages(f'{lang}-first-person',personal,lambda r:[r['label'],letter+' first-person/learner-role cue',r['file'],r['other']],24)

conversation_files=[]
for a in I['assets']:
    uses=[u for u in a['uses'] if u.get('lang')=='lt' and u.get('type') in ('conversation','image-choice')]
    if uses:
        first=uses[0];labels=[f"{u.get('conversation','')} {u.get('id','')} · {u.get('alt') or u.get('text') or u.get('goal') or ''}" for u in uses[:2]]
        conversation_files.append({'file':a['file'],'labels':labels,'other':f"+{len(uses)-2} more uses" if len(uses)>2 else ''})
conversation_files.sort(key=lambda x:x['file'])
draw_pages('lt-conversation-cues',conversation_files,lambda r:[*r['labels'],r['file'],r['other']],20)

storybook=[]
for a in I['assets']:
    uses=[u for u in a['uses'] if u.get('conversation')=='cv1']
    if uses:storybook.append({'file':a['file'],'labels':[f"{u.get('id','')} · {u.get('text') or u.get('word') or ''}" for u in uses[:2]]})
storybook.sort(key=lambda x:x['file'])
draw_pages('lt-cv1-storybook',storybook,lambda r:[*r['labels'],r['file']],24)
manifest.update({'status':'PENDING_VISUAL_AUDIT','counts':{'lt_vocabulary':len([a for a in I['assets'] if any(u.get('lang')=='lt' and u.get('type')=='vocabulary' for u in a['uses'])]),'es_vocabulary':len([a for a in I['assets'] if any(u.get('lang')=='es' and u.get('type')=='vocabulary' for u in a['uses'])]),'lt_conversation_cues':len(conversation_files),'cv1_storybook':len(storybook),'lt_first_person_assets':personal_counts['lt'],'es_first_person_assets':personal_counts['es']}})
(O/'review-pages.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps({'status':manifest['status'],'counts':manifest['counts'],'sheets':len(manifest['sheets']),'manifest':'output/bilingual-image-audit-3.193/review-pages.json'}))
