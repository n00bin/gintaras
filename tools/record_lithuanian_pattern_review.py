"""Record the scoped local checkpoint without claiming whole-product approval."""
import hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
    evidence={}
    for name in ['verification','recording-verification','recovery-verification']:
        path=ROOT/'output/pattern-application-3.143'/f'{name}.json'
        evidence[name]=json.loads(path.read_text(encoding='utf8'))
        assert evidence[name]['passed'],path
    for path in ['output/contextual-passages-3.141/verification.json','output/reference-loop-2026-11-29/navigation-verification.json','output/lithuanian-learner-art-3.143/verification.json']:
        assert (ROOT/path).exists(),path
    path=ROOT/'docs/review/lithuanian-release-loop-2026-11-29.json'
    data=json.loads(path.read_text(encoding='utf8'))
    data['status']='incomplete; local 3.143 checks passed; independent re-review pending reviewer service usage limit'
    data['current_review_build']='3.143 / 215'
    data['review_rounds'][2]['status']='round 4 retested; saved legacy gap and no-microphone wording repaired locally; final independent retest pending'
    data['review_rounds']=[r for r in data['review_rounds'] if r.get('round') not in [4,5,6]]
    data['review_rounds'].extend([
      {'round':4,'status':'focused independent review completed; two follow-up repairs made locally',
       'reports':['output/judges/new-user-loop-4-contextual.json','output/judges/product-loop-4-current.json'],
       'verified':['New contextual gaps omit unique surface targets, including sampled repeated generation.','Actual authored two-part contextual lesson and guided read-aloud/recording routes reviewed.'],
       'findings_and_repairs':['Validate old saved contextual gaps before resume so copyable legacy gaps regenerate safely.','Use accurate no-microphone self-check wording.'],
       'local_retest':'output/contextual-passages-3.141/verification.json'},
      {'round':5,'status':'both independent reviewers stopped at a service usage limit; no final approval',
       'limits':'No replacement accounts, models or judge agents used to bypass the limit.',
       'local_followup':['Completed 42 further female learner variants and two actor-free identity cues, bringing reviewed coverage to 60 female meanings and 67 stable IDs.','Six saved profile states and 122 offline art files passed.'],
       'art_report':'docs/art-direction/lithuanian-learner-batch-2026-11-30.html'},
      {'round':6,'status':'local pattern-application checkpoint verified; independent and native-language review pending',
       'scope':'Optional controlled grammar application for Lithuanian u60, u63 and u96; not a new course gate or free-language assessment.',
       'implementation':['Two reading and two listening picture checks, three changed written messages, separately pending recorded self-comparison.','Different written sources on the next visit, with reading and listening sources exchanged.','Optional guides, sticky assistance, saved drafts and old visits, exact current-visit speaking attempt tracking.','Missing shared attempt records recover prior results conservatively as assisted; stale tabs cannot overwrite newer practice data.','Shared recorded self-comparison waits for the complete own-recording replay before allowing completion.'],
       'tests':['output/pattern-application-3.143/'+name+'.json' for name in evidence],
       'regressions':['output/contextual-passages-3.141/verification.json','output/reference-loop-2026-11-29/navigation-verification.json','output/lithuanian-learner-art-3.143/verification.json'],
       'protected':'No changes to language packs, CEFR targets, activity core, published course IDs or FSRS grade/fuzz calculations. Browser fixtures verify course memories, lessons, conversation progress and XP remain unchanged.',
       'limits':['Real browser interaction and playback were tested with synthetic prerequisite data. Microphone capture used Chromium synthetic audio.','Accepted responses are authored controlled constructions; native accuracy and spontaneous transfer are not established.','This checkpoint does not finish broader imagery, stories or whole-course teaching.']}
    ])
    data['open_work']=[
      'Review the remaining profile-bank, family, frequency and abstract image cues beyond the completed first-person candidate batch.',
      'Extend meaningful storyboard coverage in Lithuanian course order, including branches, learner choice, offline and resume.',
      'Triage shorter multi-proposition examples beyond the 47 repaired contextual passages.',
      'Review the u60/u63/u96 controlled pattern sets independently and with a native speaker, then extend productive practice where appropriate.',
      'Extend varied image-led reception, production and interaction teaching beyond the first-meeting pilot and three pattern units.',
      'Gather delayed learner transfer evidence and native review; repeat whole-product judges when available, then complete release verification.'
    ]
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    sources=['index.html','sw.js','activities.js','pattern-application.js','pattern-application-content.js','lang/lt.js','lang/es.js','activity-core.js','learning-design.js','skills-content.js']
    checkpoint={'release':'3.143','build':215,'status':'local scoped verification passed; whole product incomplete; independent/native review pending','sources_sha256':{f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in sources},'evidence':evidence}
    (ROOT/'output/pattern-application-3.143/checkpoint.json').write_text(json.dumps(checkpoint,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print('Recorded local 3.143 checkpoint; whole product remains incomplete.')
if __name__=='__main__':main()
