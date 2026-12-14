"""Refresh selected private cv13 masters after the first crop audit."""
import hashlib,json
from pathlib import Path
from playwright.sync_api import sync_playwright
import build_cv13_holiday_art as art
R=art.R;O=R/'output/cv13-holiday-art-candidates-3.190'
manifest=json.loads((O/'manifest.json').read_text(encoding='utf8'))
changed=['holiday-seaside-v1','visit-friends-v1','one-week-v1','invite-yes-fun-v1','tomorrow-work-v1','good-luck-bye-v1']
with sync_playwright() as w:
 b=w.chromium.launch(channel='chrome',headless=True);p=b.new_page(viewport={'width':512,'height':512})
 for item in manifest['assets']:
  if item['asset_key'] not in changed:continue
  body,meaning=art.assets[item['asset_key']];code=art.wrap(body)
  (R/item['native_source']).write_text(code,encoding='utf8')
  p.set_content('<style>body{margin:0}</style>'+code);p.locator('svg').screenshot(path=str(R/item['master']),omit_background=True)
  item['meaning']=meaning;item['native_sha256']=hashlib.sha256((R/item['native_source']).read_bytes()).hexdigest()
  rec=R/'docs/art-direction/dialogue-context-records'/(item['id']+'.json')
  record=json.loads(rec.read_text(encoding='utf8'));record['meaning']=meaning;record['native_sha256']=item['native_sha256'];record['review_status']='pending'
  rec.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
 b.close()
(O/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps({'revised':len(changed),'keys':changed}))
