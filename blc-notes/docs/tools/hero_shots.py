# Screenshot the /webinar hero for each entry in the vote json (local server on 8796 must be running).
import json, sys
from playwright.sync_api import sync_playwright
V = json.load(open(sys.argv[1])); OUT = sys.argv[2]
PORT = sys.argv[3] if len(sys.argv) > 3 else '8796'
ONLY = set(int(x) for x in sys.argv[4].split(',')) if len(sys.argv) > 4 else None
with sync_playwright() as p:
    b = p.chromium.launch()
    for kind, vp, clip_h in (('d', {'width': 1280, 'height': 900}, 600), ('m', {'width': 390, 'height': 844}, 640)):
        ctx = b.new_context(viewport=vp, device_scale_factor=2)
        ctx.add_cookies([{'name': 'ih_consent', 'value': 'denied', 'url': 'http://localhost:%s' % PORT}])
        pg = ctx.new_page()
        for i, o in enumerate(V, 1):
            if ONLY and i not in ONLY: continue
            pg.goto('http://localhost:%s/webinar/%s?opt=%d' % (PORT, o['angle'], i), wait_until='load')
            pg.wait_for_timeout(1800)
            pg.evaluate("document.querySelectorAll('[class^=ih-cb],[id^=ih-cb],[class*=consent],[class*=cookie]').forEach(e=>e.remove())")
            pg.screenshot(path='%s/%d-%s.jpg' % (OUT, i, kind), quality=82, clip={'x': 0, 'y': 0, 'width': vp['width'], 'height': clip_h})
        ctx.close()
    b.close()
