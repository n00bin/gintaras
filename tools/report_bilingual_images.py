"""Publish the 2026-11-27 assistant audit, keeping earlier approvals intact.

Re-running rebuilds evidence and the report; it does not renew visual review.
"""
import collections,html,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'output/bilingual-image-audit'
DOC=ROOT/'docs/art-direction'
inventory=json.loads((OUT/'inventory.json').read_text(encoding='utf8'))
runtime=json.loads((OUT/'runtime.json').read_text(encoding='utf8'))
assets=inventory['assets']
def files(*names):return ['pics/art-v2/'+n+'.webp' for n in names]
scene_files=[a['file'] for a in assets if '/cafe2-' in a['file']]
family=files('semantic-sister-v2','semantic-brother-v2','semantic-a1x-teta-v2','semantic-a1x-dede-v2','semantic-a1x-pusbrolis-v2','semantic-a1x-pussesere-v2','semantic-a-tall-man-v2')
findings=[
 {'id':'G01','priority':'P1','category':'gender','languages':['lt','es'],'title':'The default learner portrait ignores the selected gender',
  'evidence':'myFace() always uses LEARNER_PICTURE when S.look is empty. Both language packs select portrait-learner. Browser probes for m → f → m return the same male raster portrait.',
  'files':files('portrait-learner'),'source':['index.html:2084','lang/lt.js:1754','lang/es.js:10211'],
  'fix':'Resolve the default learner portrait from the saved male/female choice. Preserve a user-selected custom avatar. Use the same learner identity in reply bubbles, lesson scenes and story panels.',
  'acceptance':'Fresh profile, female with no name, male with no name, explicit names, and m → f → m all display the intended default; a custom S.look remains selected.'},
 {'id':'G02','priority':'P1','category':'gender','languages':['lt'],'title':'The café storybook hardcodes a male learner',
  'evidence':'The live.beats and narrative picture arrays contain plain cafe2-* names. Their images show the yellow-shirted male learner, and their filenames do not change in the female browser probe.',
  'files':scene_files,'source':['lang/lt.js:3625','index.html:3487'],
  'fix':'Retain the approved café composition and cast. Supply matched male/female learner versions for panels that show the learner, selected through one scene resolver. Rūta and Darius keep their identities. Share panels containing only Rūta, Darius or objects.',
  'acceptance':'Every branch, opening, action result, replay and offline file list resolves the correct panel for both saved choices. No scene silently falls back to the male learner.'},
 {'id':'G03','priority':'P1','category':'gender','languages':['lt','es'],'title':'Feminine personalization loses illustrations or falls back to emoji',
  'evidence':'Observed female states include blank pictures for Soy alérgica a los cacahuates, Estoy perdida, Estoy contenta, Estoy cansada, Estoy enferma, Estoy nerviosa, Aš alergiška riešutams, Ne, aš amerikietė and Aš pavargusi, bet laiminga. Encantada falls back to 😍. The male counterparts have raster pictures.',
  'files':files('i-m-allergic-to-nuts','es-lost','happy','tired','i-am-sick','es-nervous','no-i-m-american-v2','i-m-tired-but-happy','very-nice-to-meet-you'),
  'source':['index.html:4430','lang/es.js:7605','lang/lt.js:1799'],
  'fix':'Attach learner artwork to stable item/scene meaning plus actor role and gender. Cover feminine text and punctuation variants explicitly; avoid using the translated surface string as the sole identity of an illustration.',
  'acceptance':'Both forms keep equivalent illustration coverage. Teacher and student variants continue working. Switching back restores the original picture without stale overrides.'},
 {'id':'G04','priority':'P1','category':'gender','languages':['lt','es'],'title':'Some feminine or gender-neutral first-person phrases retain male artwork',
  'evidence':'The female Lithuanian probe shows Aš esu alkana and Aš soti with the male hungry/full illustrations. Gender-neutral phrases such as Aš geriu vandenį and Spanish first-person actions also bypass the limited list of grammatically personalized lines.',
  'files':files('i-am-hungry','i-m-full','i-am-drinking-water','i-am-eating-bread','i-m-learning','i-m-listening','es-wash-hands','es-wake-up','i-am-sick'),
  'source':['index.html:4447','lang/lt.js:1799','lang/es.js:7605'],
  'fix':'Mark whether a depicted person is the learner, a named course character or a generic example. Resolve learner variants even when the target sentence has no gendered ending. Use object-only illustrations when the person is unnecessary.',
  'acceptance':'Female and male action cards agree with the saved choice. Explicit third-person and gender-vocabulary cards retain the people required by their meanings.'},
 {'id':'G05','priority':'P1','category':'gender','languages':['lt','es'],'title':'Personal identity and family diagrams still encode a male YOU',
  'evidence':'semantic-personal-name and semantic-personal-origin replace a full person with a tiny male icon labelled YOU. Family relationship diagrams use the same male reference point. These are not neutral learner illustrations.',
  'files':files('semantic-personal-name','semantic-personal-origin')+family,
  'fix':'Use an actor-free name/origin composition or a gender-aware learner marker. For family diagrams, keep the target relation unchanged and change only the learner reference point. Remove reliance on baked-in English YOU.',
  'acceptance':'Relationship, name and origin remain clear at 56px in light and dark themes for both saved choices; country and name are rendered as UI text when needed.'},
 {'id':'M01','priority':'P1','category':'meaning','languages':['es'],'title':'My brother is tall no longer conveys height',
  'evidence':'Mi hermano es alto currently resolves to semantic-a-tall-man-v2. Visual inspection shows a family tree with equally sized icons and a highlighted brother, without a height contrast. It conveys brother but omits tall.',
  'files':files('semantic-a-tall-man-v2','my-sister-is-tall'),
  'source':['lang/es.js:7598'],
  'fix':'Show the brother relation and an unmistakable height comparison in one readable composition. Match the corresponding sister card. The brother stays male for every learner choice.',
  'acceptance':'A reviewer can identify both brother and tall without the caption at lesson size. Switching learner gender does not change the brother.'},
 {'id':'Q01','priority':'P2','category':'readability','languages':['lt','es'],'title':'Tiny family diagrams are weaker than the storybook artwork',
  'evidence':'Seven relationship assets use small repeated stick figures, thin connectors and baked-in YOU. Relationship details shrink substantially in the 56px card context; they also differ visually from the expressive course cast.',
  'files':family,
  'fix':'Redraw using larger related characters, a simple shared context and one strong target cue. Keep diagrams only where they explain a relation more clearly, with fewer nodes and clear layout.',
  'acceptance':'Review exact card crops at 56px, 112px and lesson size on light/dark backgrounds; a thumbnail contact-sheet pass alone is insufficient.'},
 {'id':'Q02','priority':'P2','category':'meaning','languages':['lt','es'],'title':'Several discourse and frequency illustrations need clearer contrasts',
  'evidence':'sometimes shows a week of marked circles, unlike rarely and never which show unmarked days; this weakens the sometimes/always contrast. already is an empty plate, simply is a puzzle, and that is a thought bubble; their meanings depend heavily on captions.',
  'files':files('sometimes','always','rarely','never','already','simply','that'),
  'fix':'Use one consistent frequency scale with some, all, one and zero marked occasions. Review abstract connectives in short paired contexts instead of adding an arbitrary pictogram to every word.',
  'acceptance':'Frequency contrasts remain distinct at small size. Abstract items may be intentionally text/context-only when an illustration would mislead.'},
 {'id':'R01','priority':'P1','category':'runtime','languages':['lt'],'title':'Resumed conversation history omits story panels',
  'evidence':'cvHistory() reconstructs narrative turns as divider text and partner turns as portrait bubbles. It does not use l.pics or live.beats, unlike convNext(). This is a source-confirmed rendering gap; a full user resume flow was not exercised in this audit.',
  'files':scene_files,'source':['index.html:3453','index.html:3500'],
  'fix':'Share the story-panel renderer between first playback and history reconstruction, including action outcomes. Resolve learner variants when re-rendering after a profile change.',
  'acceptance':'Resume before/after the drink choice and phone call restores the same panels and correct learner without replaying actions or losing saved progress.'},
 {'id':'S01','priority':'P2','category':'storybook','languages':['lt','es'],'title':'Storybook coverage is limited to one conversation',
  'evidence':'Runtime course inventory contains 71 Lithuanian and 55 Spanish conversations. Only Lithuanian cv1 has live scene metadata or explicit narrative picture panels. Spanish has none.',
  'files':[],
  'fix':'Expand in course order using cv1 as the quality reference: an establishing scene, meaningful action beats, branch-specific outcomes and a clear ending. Prioritize the first Spanish conversation, then early conversations in both languages. Do not duplicate identical art for lines where no visual action changes.',
  'acceptance':'Each upgraded conversation has a complete storyboard, named-cast continuity, both learner choices where visible, branch review, actual mobile review and offline/resume checks.'},
 {'id':'S02','priority':'P2','category':'storybook','languages':['lt','es'],'title':'Object and phrase reuse needs role-aware review',
  'evidence':'Many assets support both an object noun and a longer request or action: water also represents wanting/bringing water; a passport also represents Here is my passport; a suitcase represents leaving or losing luggage. These identify the topic but do not necessarily depict the full action.',
  'files':files('water','passport','suitcase','telephone','ticket','es-key'),
  'fix':'Keep clear object art for noun cards. Give story/action cards a relevant actor and visible action when that distinction is being taught. Preserve shared art across languages only when meaning, count, role and context match.',
  'acceptance':'Audit each longer phrase against its own learning goal; do not mark an object illustration wrong merely because it is used as a contextual cue.'},
]
for f in findings:f['status']='open';f['reviewer']='assistant'
baseline=json.loads((ROOT/'output/image-semantic-audit/inventory.json').read_text(encoding='utf8'))
# The candidate list is deliberately broader than the confirmed findings.
candidates=[]
for a in assets:
    uses=[u for u in a['uses'] if u.get('type')=='vocabulary' and __import__('re').search(r"^(?:I\b|I'm\b|My\b|We\b|Our\b|You\b|Your\b)",u.get('en',''),__import__('re').I)]
    if uses:candidates.append({'file':a['file'],'status':'actor-role-review-needed','uses':uses,'rule':'Confirm whether the pictured person represents the learner. Object-only assets and explicit third-person relations may remain shared.'})
gender_losses=[]
for lang in ['lt','es']:
    male=next(s for s in runtime['states'] if s['lang']==lang and s['gender']=='m')
    female=next(s for s in runtime['states'] if s['lang']==lang and s['gender']=='f')
    byid={x['id']:x for x in female['own']}
    for x in male['own']:
        y=byid[x['id']]
        if x['picture'].startswith('art') and not y['picture'].startswith('art'):gender_losses.append({'lang':lang,'id':x['id'],'male':x,'female':y})
summary={'date':'2026-11-27','status':'audit-complete-repairs-open','reviewer':'assistant','assets_in_expanded_inventory':len(assets),'vocabulary_assets':len(baseline['assets']),'portraits':len(baseline['portraits']),'selectable_avatars':sum('/faces/' in a['file'] for a in assets),'decoded':len(runtime['image_checks']),'missing_files':[a['file'] for a in assets if not a['exists']],'page_errors':runtime['page_errors'],'runtime_profile_states':len(runtime['states']),'findings':len(findings),'priorities':dict(collections.Counter(f['priority'] for f in findings)),'candidate_assets_for_actor_review':len(candidates),'personalized_lines_losing_raster':len(gender_losses),'coverage':{l:d['coverage'] for l,d in inventory['languages'].items()},'conversation_counts':{l:len(d['conversations']) for l,d in inventory['languages'].items()},'method':'Assistant visually inspected all 24 numbered vocabulary/portrait sheets and all six supplementary sheets against current mappings. Decoded every expanded-inventory image. Ran actual personalization m → f → m in a 390×844 browser for both languages. Examined scene, portrait, offline and history-rendering source. Selected female-state contact layouts were inspected. No old approval was treated as a new pass.',
'limits':['Local checkout only; deployed site not audited.','864 includes conservative application literal/offline references, including some superseded art; vocabulary/portrait counts are distinct from literal candidates.','Contact-sheet inspection detects visible mismatches and inconsistencies, not every anatomical detail or every semantic distinction at 56px.','The browser probe uses a named Canadian teacher profile in each gender; it does not certify every country, job, unnamed profile, custom avatar or conversation branch.','Selectable raster avatars were inspected; all possible legacy procedural SVG avatar combinations were not rendered.','Decorative app icons, social-preview branding and unused historical files are outside this course-image audit.','No images were generated or replaced and no runtime repair was applied. Findings are open; report generation does not renew visual review.']}
result={'summary':summary,'findings':findings,'gender_raster_losses':gender_losses,'actor_review_candidates':candidates,'conversation_queue':[{'lang':l,'id':c['id'],'title':c['title'],'scene':c['scene'],'cast':c['cast'],'current_storybook':c['live'] or bool(c['picturePanels']),'status':'gender-variant-repair' if c['live'] else 'storyboard-needed','learner_policy':'male/female variants when learner visible; shared object and named-cast-only panels','preserve':'conversation/line IDs, paths, recordings and progress keys'} for l,d in inventory['languages'].items() for c in d['conversations']],'assets':assets,
'repair_order':['Define stable actor roles and a common gender-aware image resolver; preserve custom avatars and existing progress.','Add coherent male/female learner reference sheets in the approved course style.','Repair default portrait, personalized phrases and existing café storybook variants together; include offline and resume rendering.','Correct brother-height meaning and simplify relationship artwork.','Build the first Spanish storyboard, then expand early conversations in both languages in course order.','Review remaining action/phrase candidates individually; retain clear object art and intentional text-only abstract material.']}
target=DOC/'bilingual-image-audit-2026-11-27.json'
target.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
e=lambda s:html.escape(str(s),quote=True)
parts=['<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Wordami bilingual image audit · 27 November 2026</title>',
'''<style>*{box-sizing:border-box}body{margin:0;background:#f1f5f2;color:#17342e;font:16px/1.55 system-ui,sans-serif}main{max-width:1200px;margin:auto;padding:24px}h1{font-size:32px}h2{margin-top:30px}article,.box{background:#fff;border:1px solid #cbdad0;border-radius:14px;padding:18px;margin:14px 0}table{display:block;overflow-x:auto;max-width:100%;border-collapse:collapse;width:100%}th,td{text-align:left;padding:9px;border-bottom:1px solid #d8e2da}code{overflow-wrap:anywhere}img{object-fit:contain}.examples{display:flex;gap:14px;flex-wrap:wrap}.example{width:120px;text-align:center;font-size:12px;overflow-wrap:anywhere}.example img{width:112px;height:112px}.badge{background:#ffe2b8;padding:3px 8px;border-radius:6px;font-size:13px}a{color:#13644c}input,select{font:inherit;padding:9px;border:1px solid #91b09d;border-radius:8px;max-width:100%}.controls{display:flex;flex-wrap:wrap;gap:10px;position:sticky;top:0;background:#f1f5f2;padding:12px 0}.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(255px,1fr));gap:14px}.grid article{margin:0;font-size:14px;overflow-wrap:anywhere}.thumbs{display:flex;align-items:center;justify-content:center;gap:8px}.thumbs img{width:112px;height:112px}.thumbs .small{width:56px;height:56px;background:#14264e;border-radius:6px}.tiny{color:#52675e;font-size:13px}[hidden]{display:none!important}summary{cursor:pointer;font-weight:650}@media(max-width:500px){main{padding:15px}h1{font-size:27px}th,td{padding:6px;font-size:13px}}</style><main>''',
'<h1>Wordami image audit · Lithuanian + Spanish</h1><p>27 November 2026 · Audit complete; repairs open. The first Lithuanian café storybook is the quality reference for future scene work.</p>',
f'<div class="box"><strong>{len(assets)} image files decoded; no missing files.</strong> {len(baseline["assets"])} vocabulary assets, {len(baseline["portraits"])} portraits, 120 selectable avatars, mascot poses and supplementary application references. <strong>{len(findings)} open findings.</strong><p>{e(summary["method"])}</p><p><a href="bilingual-image-audit-2026-11-27.json">Full audit, exact mappings and repair queue (JSON)</a> · <a href="../../output/bilingual-image-audit/runtime.json">Browser evidence</a></p></div>',
'<h2>Main findings</h2><p>Male/female selection currently changes some words and voices, but does not consistently change the learner artwork. Some feminine phrases lose images entirely. Only 1 of 126 conversations currently has illustrated story panels.</p>',
'<h2>Current coverage</h2><table><tr><th>Language</th><th>Cards with raster art</th><th>Text tiles</th><th>No picture</th><th>Conversations</th><th>Storybooks</th></tr>']
for l,d in inventory['languages'].items():
    cov=d['coverage'];parts.append(f'<tr><td>{e(l.upper())}</td><td>{cov.get("raster",0)}</td><td>{cov.get("text-tile",0)}</td><td>{cov.get("no-picture",0)}</td><td>{len(d["conversations"])}</td><td>{sum(c["live"] or bool(c["picturePanels"]) for c in d["conversations"])}</td></tr>')
parts.append('</table><p>These are card counts, not unique pictures. A text tile is not an illustration. Abstract advanced sentences do not automatically need pictures.</p><h2>Gender evidence</h2>')
for l in ['lt','es']:parts.append(f'<p><a href="../../output/bilingual-image-audit/{l}-f-personalization.png">{e(l.upper())}: current female profile and its rendered pictures</a></p>')
parts.append(f'<p>{len(gender_losses)} personalized line occurrences lose raster artwork in the female teacher-profile probe. The exact male/female texts and resulting pictures are preserved in the JSON. Multiple occurrences can share one asset.</p>')
for f in findings:
    parts.append(f'<article><span class="badge">{e(f["priority"])} · {e(f["category"])} · open</span><h3>{e(f["id"])} · {e(f["title"])}</h3><p>{e(f["evidence"])}</p><p><strong>Repair:</strong> {e(f["fix"])}</p><p><strong>Acceptance:</strong> {e(f["acceptance"])}</p><div class="examples">')
    for file in f['files'][:6]:parts.append(f'<div class="example"><img loading="lazy" src="../../{e(file)}" alt="{e(Path(file).stem)}"><div>{e(Path(file).stem)}</div></div>')
    parts.append('</div></article>')
parts.append('<h2>Repair sequence</h2><ol>'+''.join('<li>'+e(s)+'</li>' for s in result['repair_order'])+'</ol><h2>Rules for all new artwork</h2><div class="box"><p>Use the approved course style and the café storybook’s clear action staging. Preserve named cast, scene geography, clothing and props between panels. Share object-only art and named-character-only scenes when appropriate. Produce matched male/female versions only where the person represents the learner.</p><p>The user’s choice does not turn a brother into a sister, change Rūta or Darius, or change nouns explicitly teaching a man/woman. A chosen custom avatar remains the user’s choice. Gender alone does not imply the artwork must reproduce every avatar face and outfit combination.</p><p>Review meaning, quantities, gesture, expressions, anatomy, margins, transparency and light/dark contrast at actual sizes. Verify choices, branch outcomes, replay, resume, profile changes and offline availability. Preserve course IDs, audio and progress keys.</p></div>')
parts.append('<h2>Conversation storyboard queue</h2><details><summary>All 126 conversations, in source course order</summary><table><tr><th>Language / ID</th><th>Conversation</th><th>Status</th></tr>')
for c in result['conversation_queue']:parts.append(f'<tr><td>{e(c["lang"]+" / "+c["id"])}</td><td>{e(c["title"])}</td><td>{e(c["status"])}</td></tr>')
parts.append('</table></details><h2>Complete image inventory</h2><p>All files below were inspected on contact sheets. “No new finding” means no obvious mismatch at that scale; it is not a certification of every usage or every gender variant. Application-literal entries may be fallback/offline references rather than current teaching mappings. The JSON preserves every usage and hash.</p><div class="controls"><input id="q" aria-label="Search images" placeholder="Search asset, phrase or language"><select id="filter" aria-label="Filter findings"><option value="all">All images</option><option value="issues">Confirmed findings</option><option value="candidate">Actor review candidates</option><option value="lt">Lithuanian mappings</option><option value="es">Spanish mappings</option><option value="selectable-avatar">Selectable avatars</option></select><span id="count" role="status"></span></div><div class="grid">')
candidate_files={a['file'] for a in candidates}
for a in assets:
    issues=[f['id'] for f in findings if a['file'] in f['files']]
    langs=sorted({u['lang'] for u in a['uses'] if u.get('lang')})
    tags=langs+[u['type'] for u in a['uses']]+(['issues'] if issues else [])+(['candidate'] if a['file'] in candidate_files else [])
    terms=a['file']+' '+json.dumps(a['uses'],ensure_ascii=False)
    parts.append(f'<article data-tags="{e(" ".join(tags))}" data-search="{e(terms.lower())}"><div class="thumbs"><img loading="lazy" src="../../{e(a["file"])}" alt="{e(Path(a["file"]).stem)}"><img class="small" loading="lazy" src="../../{e(a["file"])}" alt="56 pixel dark preview"></div><strong>{e(Path(a["file"]).stem)}</strong><p>{e(", ".join(issues) if issues else "No new finding at contact-sheet scale")}</p>')
    if a['file'] in candidate_files:parts.append('<p class="tiny">Actor-role review candidate; not an automatic replacement.</p>')
    labels=[]
    for u in a['uses']:
        label=' · '.join(str(u[k]) for k in ['lang','conversation','word','en','text','source'] if u.get(k))
        if label and label not in labels:labels.append(label)
    parts.append('<ul>'+''.join('<li>'+e(s)+'</li>' for s in labels[:8])+'</ul><small>'+e(a['file'])+'</small></article>')
parts.append('</div><h2>Scope and limits</h2><ul>'+''.join('<li>'+e(s)+'</li>' for s in summary['limits'])+'</ul><p>Reproduce the inventory and browser evidence with <code>node tools/audit_bilingual_images.js</code>, <code>G:/Python/python.exe tools/probe_bilingual_images.py</code>, then <code>G:/Python/python.exe tools/report_bilingual_images.py</code>. Earlier audit records remain unchanged.</p>')
parts.append('''<script>const q=document.querySelector('#q'),f=document.querySelector('#filter'),cards=[...document.querySelectorAll('.grid article')];function filter(){let n=0;for(const c of cards){c.hidden=!(q.value.toLowerCase().trim().split(/\s+/).every(t=>c.dataset.search.includes(t))&&(f.value==='all'||c.dataset.tags.split(' ').includes(f.value)));if(!c.hidden)n++}document.querySelector('#count').textContent=n+' images'}q.oninput=filter;f.onchange=filter;filter();</script></main></html>''')
(DOC/'bilingual-image-audit-2026-11-27.html').write_text('\n'.join(parts),encoding='utf8')
print(json.dumps(summary,ensure_ascii=False,indent=2))
