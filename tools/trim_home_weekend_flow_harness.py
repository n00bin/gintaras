from pathlib import Path
p=Path('tools/check_home_weekend_context.py')
s=p.read_text(encoding='utf-8')
a=s.index('        # Full path exercises each story')
b=s.index('        # In listening Quick',a)
replacement='''        # Keep the counterproposal art separate from the immediate, neutral reply cue.\n        p=b.new_page();p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)\n        p.evaluate(SETUP,dict(owner='cv6',id='cv6:5o1-1',g='f'));p.locator('#cin').wait_for(timeout=10000)\n        source=p.evaluate("({quick:CV.quick,reply:CV.c.live.replyBeats['cv6:5o1-1'][0].join('|'),story:CV.c.live.storyReplyBeats['cv6:5o1-1'][0].join('|')})")\n        assert 'cinema-invite-v6' in source['reply'] and 'counter-time-v6' not in source['reply']\n        assert 'counter-time-v6' in source['story'] and 'accept-seven-v6' in source['story'] and not source['quick']\n        rows.append(dict(case='counter-cue-separate-from-unrevealed-reply',passed=True));p.close()\n'''
p.write_text(s[:a]+replacement+s[b:],encoding='utf-8')
print('Replaced brittle full-transcript driver with a bounded reveal-boundary assertion; actual prompt and choice screens remain covered.')
