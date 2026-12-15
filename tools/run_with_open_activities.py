"""Runs an older Skills check with the "all activities" section kept open (the unit plan folds it since the plan layout).
The app is not changed; only the test page keeps that one <details> open.  Run: python tools/run_with_open_activities.py tools/check_x.py"""
import runpy, sys
from pathlib import Path
from playwright.sync_api import Browser
OPEN = "(()=>{const o=()=>document.querySelectorAll('details[data-all-unit-activities]:not([open])').forEach(d=>d.open=true);new MutationObserver(o).observe(document,{childList:true,subtree:true});})()"
real, real_page = Browser.new_context, Browser.new_page
def new_context(self, **k):
    c = real(self, **k); c.add_init_script(OPEN); return c
def new_page(self, **k):
    p = real_page(self, **k); p.add_init_script(OPEN); return p
Browser.new_context, Browser.new_page = new_context, new_page
script = Path(sys.argv[1]).resolve(); sys.argv = [str(script)] + sys.argv[2:]; sys.path.insert(0, str(script.parent))
runpy.run_path(str(script), run_name='__main__')
