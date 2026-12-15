"""3.219 one of the app's own scripts fails to load: the page reloads once by itself; if it fails again it says so with a
Reload button; saved progress is untouched; a failed CDN script changes nothing; a later good load clears the marker."""
import http.server, json, sys, threading
from functools import partial
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_moving_shopping_context import Quiet, ready, ROOT

def main():
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), partial(Quiet, directory=str(ROOT)))
    threading.Thread(target=srv.serve_forever, daemon=True).start(); url = f'http://127.0.0.1:{srv.server_port}/?lang=lt'; fails = []
    with sync_playwright() as w:
        b = w.chromium.launch(channel='chrome', headless=True)
        def page(drop, times):
            c = b.new_context(service_workers='block', viewport={'width': 320, 'height': 568}); p = c.new_page(); n = [0]
            def h(r):
                if n[0] < times: n[0] += 1; r.abort()
                else: r.continue_()
            p.route(drop, h); return p
        p = page('**/unit-application.js*', 1); p.goto(url); p.wait_for_timeout(4000); ready(p)
        if p.locator('#load-failed').count(): fails.append('one failure: notice shown after a good reload')
        if p.evaluate("sessionStorage.getItem('wordami-reloaded')"): fails.append('marker not cleared')
        p.evaluate("localStorage.setItem('probe-keep','1')")
        p = page('**/unit-application.js*', 99); p.goto(url.split('?')[0] + 'manifest.json')
        p.evaluate("localStorage.setItem('probe-keep','1')"); p.goto(url); p.locator('#load-failed button').wait_for(timeout=20000)
        if p.evaluate("localStorage.getItem('probe-keep')") != '1': fails.append('saved data lost')
        box = p.locator('#load-failed').bounding_box()
        if box['x'] < 0 or box['x'] + box['width'] > 320: fails.append('notice off screen')
        p.unroute('**/unit-application.js*'); p.locator('#load-failed button').click(); p.wait_for_timeout(3000); ready(p)
        if p.locator('#load-failed').count(): fails.append('notice stays after recovery')
        p = page('**/cdn.jsdelivr.net/**', 99); p.goto(url); ready(p); p.wait_for_timeout(800)
        if p.locator('#load-failed').count() or p.evaluate("sessionStorage.getItem('wordami-reloaded')"): fails.append('CDN failure treated as ours')
        b.close()
    srv.shutdown(); print(json.dumps({'passed': not fails, 'fails': fails})); sys.exit(1 if fails else 0)

if __name__ == '__main__':
    main()
