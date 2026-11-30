# The one orphan-word check for IH ads: statics AND video caption / card frames.
# Fails on: a line holding a single word, a coloured (green) phrase with one of its words cut off
# onto another line, a word split across lines, or text running off the canvas.
# (Charlotte 23 Nov: "the skill should be stopping you".) Shared by ih-static-ads and ih-video-ads:
# keep this the only copy.
#
# Shell (run with /usr/bin/python3, which has Playwright on this Mac):
#   check_orphans.py <page url or .html file> [more ...] [--png DIR] [--size 1080x1350]
#   - A page with .ad boxes (mock-up page: each .ad inside a .card with a .num label) checks every .ad.
#   - Any other page or .html file is checked as one frame at --size (default 1080x1350;
#     use 1080x1920 for video cards).
#   - --png DIR saves each checked frame as a PNG so you can look at it.
#   Exit code 1 on any problem. Fix and re-run until it says PASS, then still look at every PNG.
#
# Python (inside a video build, before rendering each overlay):
#   import sys; sys.path.insert(0, '/Users/charlotteharris/.claude/skills/ih-static-ads')
#   from check_orphans import check_html
#   probs = check_html(html_string, 1080, 1920)   # [] when clean; raise if not
import sys, pathlib

JS = r'''a => {
 const box = a.getBoundingClientRect(), probs = [], blocks = new Map();
 const isBlock = e => !['inline','inline-block'].includes(getComputedStyle(e).display) || e === a;
 const w = document.createTreeWalker(a, NodeFilter.SHOW_TEXT);
 let n; while ((n = w.nextNode())) {
   const t = n.textContent; if (!t.trim()) continue;
   let b = n.parentElement; while (!isBlock(b)) b = b.parentElement;
   if (getComputedStyle(b).whiteSpace === 'nowrap' || getComputedStyle(b).overflow === 'hidden') continue;
   const re = /[^ \n\t]+/g; let m;
   while ((m = re.exec(t))) {
     const r = document.createRange(); r.setStart(n, m.index); r.setEnd(n, m.index + m[0].length);
     const rects = [...r.getClientRects()].filter(q => q.width > 0); if (!rects.length) continue;
     const q = rects[rects.length - 1];
     if (q.right > box.right + 2 || q.left < box.left - 2) probs.push('off canvas: "' + m[0] + '"');
     if (!blocks.has(b)) blocks.set(b, []);
     blocks.get(b).push({w: m[0], top: rects[0].top, bottom: q.bottom, h: q.height, split: rects.length > 1});
   }
 }
 for (const [b, words] of blocks) {
   const lines = [];
   for (const x of words) {
     const L = lines.find(l => Math.abs(l.top - x.top) < x.h * 0.5);
     if (L) L.words.push(x.w); else lines.push({top: x.top, words: [x.w]});
     if (x.split) probs.push('word split across lines: "' + x.w + '"');
   }
   if (lines.length < 2) continue;
   // a line must hold 2+ real words (words joined by &nbsp; still count separately)
   for (const l of lines) if (l.words.join(' ').split(/[\s ]+/).filter(x => !/^[•·&]$/.test(x)).length === 1)
     probs.push('orphan: "' + l.words[0] + '" in "' + b.textContent.trim().slice(0, 60) + '"');
 }
 // a coloured phrase (green .g or any inline span) split over lines must not leave one of its
 // words alone on a line, e.g. "The surge is here. Last / chance to join us live."
 for (const s of a.querySelectorAll('span')) {
   if (getComputedStyle(s).display !== 'inline') continue;
   const ws = [], tw = document.createTreeWalker(s, NodeFilter.SHOW_TEXT); let t2;
   while ((t2 = tw.nextNode())) { const re = /[^\s ]+/g; let m;
     while ((m = re.exec(t2.textContent))) { const r = document.createRange(); r.setStart(t2, m.index); r.setEnd(t2, m.index + m[0].length);
       const q = r.getClientRects()[0]; if (q && q.width) ws.push({w: m[0], top: q.top, h: q.height}); } }
   const lines = [];
   for (const x of ws) { const L = lines.find(l => Math.abs(l.top - x.top) < x.h * 0.5); if (L) L.n++; else lines.push({top: x.top, n: 1, w: x.w}); }
   if (lines.length > 1 && ws.length > 1) for (const l of lines) if (l.n === 1)
     probs.push('phrase split, "' + l.w + '" cut off from "' + s.textContent.trim().slice(0, 50) + '"');
 }
 return probs;
}'''

FULL = '.wrap{width:1080px!important;height:1350px!important}.ad{transform:none!important}.grid{display:block}'


def _check_page(pg, png_dir=None, label='frame'):
    """Checks the loaded page: every .ad box if it has any, else the whole body. -> [(label, problem)]"""
    out = []
    ads = pg.query_selector_all('.ad')
    if ads:
        pg.add_style_tag(content=FULL); pg.wait_for_timeout(500)
        for i, el in enumerate(pg.query_selector_all('.ad')):
            card = el.evaluate_handle('e => e.closest(".card")').as_element()
            num = card.query_selector('.num').inner_text() if card and card.query_selector('.num') else str(i + 1)
            if png_dir: el.screenshot(path=str(pathlib.Path(png_dir) / f'ad{num}.png'), scale='css')
            out += [(num, p) for p in el.evaluate(JS)]
    else:
        body = pg.query_selector('body')
        if png_dir: pg.screenshot(path=str(pathlib.Path(png_dir) / f'{label}.png'))
        out += [(label, p) for p in body.evaluate(JS)]
    return out


def check_html(html, width=1080, height=1350):
    """Check one HTML frame (a static or a video caption card) given as a string. -> list of problems."""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': width, 'height': height})
        pg.set_content(html); pg.wait_for_timeout(400)
        probs = [p_ for _, p_ in _check_page(pg)]
        b.close()
    return probs


if __name__ == '__main__':
    args, png, size = [], None, (1080, 1350)
    it = iter(sys.argv[1:])
    for a in it:
        if a == '--png': png = next(it)
        elif a == '--size': size = tuple(int(x) for x in next(it).lower().split('x'))
        else: args.append(a)
    if not args: print(__doc__ or 'usage: check_orphans.py <url or .html> [...] [--png DIR] [--size WxH]'); sys.exit(2)
    if png: pathlib.Path(png).mkdir(parents=True, exist_ok=True)
    from playwright.sync_api import sync_playwright
    bad = 0
    with sync_playwright() as p:
        b = p.chromium.launch()
        for src in args:
            url = src if '://' in src else pathlib.Path(src).resolve().as_uri()
            pg = b.new_page(viewport={'width': max(size[0], 1200), 'height': max(size[1], 1500)} if '://' in src else {'width': size[0], 'height': size[1]})
            pg.goto(url); pg.wait_for_timeout(1500)
            for label, pr in _check_page(pg, png, pathlib.Path(src).stem):
                bad += 1; print(f'{pathlib.Path(src).name} {label}: {pr}')
            pg.close()
        b.close()
    print('FAIL' if bad else 'PASS', bad, 'problems'); sys.exit(1 if bad else 0)
