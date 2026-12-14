"""Reconcile exported drafts with the remaining-art queue; never approve or integrate them."""
import json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
p=ROOT/'output/lithuanian-remaining-art-progress.json';d=json.loads(p.read_text(encoding='utf8'))
available=[name for name in d['remaining'] if (ROOT/f'pics/art-v2/lt-{name}-female-v1.webp').exists()]
d['generated']=list(dict.fromkeys(d['generated']+available));d['remaining']=[name for name in d['remaining'] if name not in available]
d['integration']='Pending visual approval, stable-ID registry integration and profile/offline checks. Generated is not approved.'
plan=ROOT/'output/lithuanian-learner-art/integration-plan.json'
if plan.exists() and json.loads(plan.read_text(encoding='utf8')).get('applied'):
    jobs=json.loads((ROOT/'output/lithuanian-remaining-art-jobs.json').read_text(encoding='utf8'))
    registry=(ROOT/'lithuanian-learner-art.js').read_text(encoding='utf8')
    if all(job['id'] in registry for job in jobs):
        release=re.search(r"const APP_RELEASE='([^']+)'",(ROOT/'index.html').read_text(encoding='utf8')).group(1)
        d['integration']='Integrated locally; 60 female meanings plus two actor-free cues. See output/lithuanian-learner-art-'+release+'/verification.json for profile/offline evidence. Whole Lithuanian reference remains unfinished.'
p.write_text(json.dumps(d,indent=2)+'\n',encoding='utf8')
print(json.dumps({'generated':len(d['generated']),'remaining':d['remaining']}))
