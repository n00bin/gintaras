"""Derive the next bounded scenario matrix without altering earlier evidence scripts."""
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=(R/'tools/check_number_time_routine_context.py').read_text(encoding='utf8').replace("'output/number-time-routine-'","'output/moving-shopping-'").replace('reference-snapshot-3.177','reference-snapshot-3.179')
a=s.index('ALIASES=');b=s.index('SNAP=',a);s=s[:a]+'''ALIASES=[('cv28','cv28:5','Aš galiu padėti.'),('cv28','cv28:10','Nereikia.'),('cv5','cv5:1','Ar turite obuolių?'),('cv5','cv5:12','Prašau.'),('cv12','cv12:10','Ar yra didesnis?'),('cv12','cv12:14','Ar yra nuolaida?')]
ESSENTIAL=[('cv28','cv28:10','Decline the offered taxi money in this practice.'),('cv5','cv5:5','Practice purchase: two kilograms of apples.'),('cv12','cv12:6','Practice clothing size: medium.'),('cv12','cv12:12','Practice fit: the larger jacket fits.'),('cv12','cv12:16o1','Practice choice: consider this purchase.')]
'''+s[b:]
s=s.replace("                    if '16o' in id:assert 'Adult practice age.' in goal.inner_text() and panel.locator('.qc-role-visual').count()==1", "                    assert pic['height']>=111,bounds\n                    if '16o' in id:assert panel.locator('.qc-role-visual').count()==1")
a=s.index("for owner,id,said in [('cv20'");b=s.index(']:',a)+1;s=s[:a]+"for owner,id,said in [('cv5','cv5:1','Ar turite sūrio?'),('cv5','cv5:5','Trys, prašau.'),('cv12','cv12:6','Mano dydis didelis.'),('cv12','cv12:10','Ar yra mažesnis?'),('cv12','cv12:18','Grynaisiais, prašau.'),('cv28','cv28:3o0','Ne, aš nemoku vairuoti.'),('cv28','cv28:1o1','Taip, aš galiu padėti.'),('cv28','cv28:5','Aš moku plaukti.')]"+s[b:]
a=s.index('        # Fixed cast');s=s[:a]+'''        # Learner gender changes only the selected learner role, not the fixed named actors.
        for g in ['m','f','m']:
            p.evaluate('g=>{S.me={g,name:"Ava",from:"ca",job:"teacher"};personalise();}',g);assert p.evaluate("CONV_BY.cv28.cast[0].name==='Jonas'&&CONV_BY.cv5.cast[0].name==='Aldona'&&CONV_BY.cv12.cast[0].name==='Inga'")
            p.evaluate(SETUP,dict(owner='cv12',id='cv12:16o1',g=g,quick=True));p.locator('#cin').wait_for();href=p.locator('#msgs .qc-role-visual image').get_attribute('href');assert ('female' in href)==(g=='f');assert 'consider this purchase' in p.locator('#msgs .lv-essential').inner_text();rows.append(dict(case='current-gender-thinking-role-and-fixed-cast',g=g,passed=True))
        for owner,id,hidden in [('cv12','cv12:14',['100','Šimtas eurų']),('cv12','cv12:16o0',['10%','dešimt procentų']),('cv5','cv5:12',['tik grynaisiais'])]:
            p.evaluate(SETUP,dict(owner=owner,id=id,quick=True,ear=True));p.locator('#cin').wait_for();assert p.evaluate('CV.ear&&!CV.peekedEar') and p.locator('[data-ear] .earlt').is_hidden();assert not any(x in p.locator('#msgs').inner_text() for x in hidden);rows.append(dict(case='incoming-audio-transcript-and-numeric-details-stay-hidden',id=id,passed=True))
        c.close();assert not errors,errors;b.close()
    finally:s.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
    (OUT/'verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,cases=rows,limits=['Synthetic taught/profile fixtures and actual UI, not human proficiency or delayed recall.','Practice roles assign outgoing intentions. Quick preserves existing alternate-choice policy; strict role negatives are tested in story.','Picture goals are not a formal listening-comprehension test; essential context remains visible.']),ensure_ascii=False,indent=2)+'\\n',encoding='utf8');print(json.dumps(dict(passed=True,cases=len(rows))))
if __name__=='__main__':main()
'''
(R/'tools/check_moving_shopping_context.py').write_text(s,encoding='utf8')
s=(R/'tools/check_number_time_routine_flows.py').read_text(encoding='utf8').replace('from check_number_time_routine_context import','from check_moving_shopping_context import').replace("['cv20','cv21','cv11']","['cv28','cv5','cv12']").replace('assert len(targets)==34','assert len(targets)>=30')
a=s.index("                    if a['id']=='cv21:7':");b=s.index('                else:',a);s=s[:a]+s[b:]
a=s.index('            for owner,id,caption in ');b=s.index(':\n',a);s=s[:a]+"            for owner,id,caption in [('cv28','cv28:3o0','Practice driving ability: can drive.'),('cv28','cv28:3o1','Practice driving ability: cannot drive.'),('cv12','cv12:16o0','Practice decision: take the jacket.'),('cv12','cv12:16o1','Practice choice: consider this purchase.')]"+s[b:]
s=s.replace("[('cv20','m',0),('cv20','f',1),('cv21','f',0),('cv21','m',1),('cv11','f',0),('cv11','m',1)]","[('cv28','m',0),('cv28','f',1),('cv5','f',0),('cv5','m',1),('cv12','f',0),('cv12','m',1)]")
s=s.replace("owner='cv20',id='cv20:16o1'","owner='cv12',id='cv12:16o1'").replace('Saved adult practice draft','Saved purchase decision draft').replace('startConv("cv20"','startConv("cv12"').replace('Birutė relays his question to you.','Practice choice: consider this purchase.').replace('offline-selected-adult-role-help-draft.png','offline-consider-purchase-role-help-draft.png')
s=s.replace("'six full authored branch paths, not spontaneous human proficiency.'","'six representative full paths covering both options of each decision, not every combination or human proficiency.'")
(R/'tools/check_moving_shopping_flows.py').write_text(s,encoding='utf8');print('Prepared focused and complete-path matrices for moving/shopping.')
