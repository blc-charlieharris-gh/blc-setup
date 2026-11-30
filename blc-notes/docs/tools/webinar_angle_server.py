# Local check for /webinar/<angle> pages: serves a site folder with cleanUrls + the /webinar/<x> rewrite.
# usage: python3 webinar_angle_server.py <site root> <port> [options.json]
# With options.json: /__pick shows a switcher, and /webinar/<x>?opt=N swaps in option N's page-top words (local preview only).
import sys, os, re, json, html, http.server, functools
ROOT, PORT = sys.argv[1], int(sys.argv[2])
OPTS = sys.argv[3] if len(sys.argv) > 3 else None
PICK = """<!doctype html><meta charset=utf-8><title>Pick a page top</title><style>
body{margin:0;font:14px -apple-system,sans-serif;background:#1a202c;color:#fff}.bar{padding:10px 12px;display:flex;flex-wrap:wrap;gap:6px;align-items:center}
button{border:0;border-radius:6px;padding:6px 10px;background:#2d3748;color:#fff;cursor:pointer;font:600 13px sans-serif}button.on{background:#4a9e4f}
#w{display:flex;gap:12px;padding:0 12px 12px;height:calc(100vh - 110px)}iframe{border:0;border-radius:8px;background:#fff;height:100%%}#d{flex:1}#m{width:390px;flex:none}
#info{padding:2px 12px 10px;color:#7dd87f;font:700 17px sans-serif}</style><div class=bar><b>Option:</b>%s<span style="margin-left:auto">Press a number to see that version on the page</span></div><div id=info></div>
<div id=w><iframe id=d></iframe><iframe id=m></iframe></div><script>
var o=%s;function go(n){document.querySelectorAll('button').forEach(function(b){b.className=b.dataset.n==n?'on':''});
['d','m'].forEach(function(id){document.getElementById(id).src='/webinar/surveys?opt='+n});
document.getElementById('info').textContent=n>0?o[n-1].name:'Current draft'}
go(1)</script>"""
class H(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        path, _, q = self.path.partition('?')
        if path == '/api/webinar-event':  # local stand-in for the Hub's live event (webinar-25nov2026)
            return self._send(json.dumps({'slug': 'webinar-25nov2026', 'title': 'Warm Homes Loan Scheme Webinar',
                'starts_at': '2026-11-25T18:00:00Z', 'ends_at': '2026-11-25T19:00:00Z', 'signups_close_at': '2026-11-25T18:50:00Z'}), 'application/json')
        if OPTS and path == '/__pick':
            o = json.load(open(OPTS))
            btns = ''.join('<button data-n=%d onclick="go(%d)">%d</button>' % (i, i, i) for i in range(1, len(o) + 1))
            return self._send(PICK % (btns, json.dumps(o)), 'text/html')
        m = re.search(r'(?:^|&)opt=(\d+)', q)
        if OPTS and m and path.startswith('/webinar') and int(m.group(1)) > 0:
            o = json.load(open(OPTS))[int(m.group(1)) - 1]
            page = open(os.path.join(ROOT, 'webinar/index.html'), encoding='utf-8').read()
            js = ("<script>(function(o){function a(){var e=function(n){return document.querySelector('[data-wb-angle=\"'+n+'\"]')};"
                  "if(o.l1)e('h1').innerHTML=o.l1+'<br><span class=\"lp-accent\">'+o.l2+'</span>';if(o.subhead)e('subhead').textContent=o.subhead;"
                  "if(o.sub){var s=e('sub');s.innerHTML='';o.sub.forEach(function(t){var p=document.createElement('p');p.textContent=t;s.appendChild(p)})}"
                  "if(o.eyebrowSub){var es=e('eyebrow-sub'),eb=e('eyebrow');if(es&&eb){es.textContent=o.eyebrowSub;var ep=e('eyebrow-pill');if(ep)ep.textContent='';eb.hidden=false}}if(o.ps){var l=document.createElement('link');l.rel='stylesheet';l.href='https://fonts.googleapis.com/css2?family=Caveat:wght@700&display=swap';document.head.appendChild(l);var q=document.createElement('p');q.textContent=o.ps;q.style.cssText='font-family:Caveat,cursive;font-weight:700;color:#7dd87f;font-size:30px;transform:rotate(-2deg);margin:6px 0 10px';var hh=e('h1'),sh=hh.parentNode.querySelector('[data-wb-angle=subhead]')||hh;q.style.order=getComputedStyle(sh).order;sh.insertAdjacentElement('afterend',q)}if(o.form)e('form-sub').textContent=o.form;if(o.title)document.title=o.title;document.documentElement.classList.remove('wb-angle-pending')}"
                  "window.addEventListener('load',function(){setTimeout(a,50)})})(%s)</script></body>" % json.dumps(o))
            return self._send(page.replace('</body>', js), 'text/html')
        return super().do_GET()
    def _send(self, body, ct):
        b = body.encode('utf-8'); self.send_response(200); self.send_header('Content-Type', ct + '; charset=utf-8')
        self.send_header('Content-Length', str(len(b))); self.end_headers(); self.wfile.write(b)
    def translate_path(self, path):
        p = path.split('?')[0].rstrip('/') or '/'
        if p == '/webinar/registered': p = '/webinar/thank-you'
        if re.match(r'^/webinar/[a-z0-9-]+$', p) and not os.path.isdir(ROOT + p): p = '/webinar'
        if os.path.isdir(ROOT + p): p += '/index.html'
        elif not os.path.exists(ROOT + p) and os.path.exists(ROOT + p + '.html'): p += '.html'
        return super().translate_path(p)
http.server.ThreadingHTTPServer(('127.0.0.1', PORT), functools.partial(H, directory=ROOT)).serve_forever()
