"""Plan (default) or integrate approved stable-ID artwork; generated drafts never qualify."""
import argparse,hashlib,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
    args=argparse.ArgumentParser();args.add_argument('--apply',action='store_true');opt=args.parse_args()
    js=ROOT/'lithuanian-learner-art.js';source=js.read_text(encoding='utf8')
    raw=source.split('const bindings=Object.freeze({',1)[1].split('});',1)[0]
    bindings=dict(re.findall(r"['\"]([^'\"]+)['\"]\s*:\s*['\"]([^'\"]+)['\"]",raw))
    jobs=json.loads((ROOT/'output/lithuanian-remaining-art-jobs.json').read_text(encoding='utf8'))
    for job in jobs:
        meaning=job['picture'].split('/')[-1];assert re.fullmatch(r'[a-z0-9-]+',meaning)
        assert job['id'] not in bindings or bindings[job['id']]==meaning
        bindings[job['id']]=meaning
    selected={}
    for p in (ROOT/'docs/art-direction/lt-learner-records').glob('*.json'):
        r=json.loads(p.read_text(encoding='utf8'));match=re.fullmatch(r'lt-(.+)-female-v(\d+)',r['id'])
        if not match or r.get('review_status')!='approved':continue
        meaning,version=match[1],int(match[2]);asset=ROOT/r['asset']
        assert asset.is_file() and r.get('reviewed_sha256')==hashlib.sha256(asset.read_bytes()).hexdigest(),r['id']
        assert r['references'][0]=='pics/art-v2/'+meaning+'.webp',r['id']
        if meaning not in selected or version>selected[meaning][0]:selected[meaning]=(version,r)
    identity={'u1c-2:3':'lt-personal-name-v1','u1d-1:0':'lt-personal-name-v1','u1c-3:0':'lt-personal-origin-v1','u20a-1:3':'lt-personal-origin-v1'}
    missing=[meaning for meaning in set(bindings.values()) if meaning not in selected]
    identity_missing=[]
    for name in set(identity.values()):
        r=json.loads((ROOT/f'docs/art-direction/lt-identity-records/{name}.json').read_text(encoding='utf8'));asset=ROOT/r['asset']
        if r.get('review_status')!='approved' or r.get('reviewed_sha256')!=hashlib.sha256(asset.read_bytes()).hexdigest():identity_missing.append(name)
    plan={'normal_bindings':len(bindings),'female_meanings':len(set(bindings.values())),'identity_bindings':identity,'missing_approved_variants':sorted(missing),'identity_awaiting_review':identity_missing,'apply':opt.apply}
    print(json.dumps(plan,indent=2))
    if not opt.apply:return
    if missing or identity_missing:raise ValueError('Review is incomplete; no application files changed')
    assert len(bindings)==63 and len(set(bindings.values()))==60
    female={meaning:selected[meaning][1]['id'] for meaning in sorted(set(bindings.values()))}
    literal=lambda value:json.dumps(value,ensure_ascii=False,indent=1)
    text='''/* Stable Lithuanian learner-card identities. Never changes words, voices or progress. */
(()=>{
'use strict';
const bindings=Object.freeze(BINDINGS);
const femaleAssets=Object.freeze(FEMALE);
const identityBindings=Object.freeze(IDENTITY);
const picture=(meaning,g)=>'art-v2/'+(g==='f'?femaleAssets[meaning]:meaning);
function apply(byId,g,pictures){
 for(const [id,meaning] of Object.entries(bindings)){const item=byId[id];if(item?.lt)pictures[item.lt]=picture(meaning,g);}
 for(const [id,meaning] of Object.entries(identityBindings)){const item=byId[id];if(item?.lt)pictures[item.lt]='art-v2/'+meaning;}
}
function files(){return [...new Set([...Object.values(bindings).flatMap(meaning=>['m','f'].map(g=>'pics/'+picture(meaning,g)+'.webp')),...Object.values(identityBindings).map(meaning=>'pics/art-v2/'+meaning+'.webp')])];}
globalThis.WordamiLithuanianArt=Object.freeze({bindings,femaleAssets,identityBindings,apply,files});
})();
'''.replace('BINDINGS',literal(bindings)).replace('FEMALE',literal(female)).replace('IDENTITY',literal(identity))
    page=ROOT/'index.html';html=page.read_text(encoding='utf8')
    html=html.replace("PERSONAL_PICTURES[x.lt]='art-v2/semantic-personal-origin'","PERSONAL_PICTURES[x.lt]=LANG.code==='lt'?'art-v2/lt-personal-origin-v1':'art-v2/semantic-personal-origin'",1)
    html=html.replace("PERSONAL_PICTURES[x.lt]='art-v2/semantic-personal-name'","PERSONAL_PICTURES[x.lt]=LANG.code==='lt'?'art-v2/lt-personal-name-v1':'art-v2/semantic-personal-name'",1)
    assert "const APP_RELEASE='3.141';" in html and 'const APP_VERSION=213;' in html
    html=html.replace("const APP_RELEASE='3.141';","const APP_RELEASE='3.142';",1).replace('const APP_VERSION=213;','const APP_VERSION=214;',1)
    html=re.sub(r'^const WHATS_NEW=.*?;$',"const WHATS_NEW='Lithuanian learner pictures now follow your saved male or female choice across the reviewed first-person course cards. Name and origin cues are actor-free. Longer examples retain contextual practice and guided reading aloud, with saved progress kept.';",html,count=1,flags=re.M)
    # All validation and content preparation precede the three small application writes.
    js.write_text(text,encoding='utf8');page.write_text(html,encoding='utf8')
    sw=ROOT/'sw.js';sw.write_text(sw.read_text(encoding='utf8').replace('gintaras-shell-v213','gintaras-shell-v214',1),encoding='utf8')
    (ROOT/'output/lithuanian-learner-art/integration-plan.json').write_text(json.dumps({**plan,'female_assets':female,'applied':True},indent=2)+'\n',encoding='utf8')
if __name__=='__main__':main()
