"""Round 4 (22 Nov evening): Charlotte's notes. Live phrase captions, muted clips under voice, Hub footage, softer filters."""
import sys, json, glob
import build_all as B
from vbuild import *
from build_v3 import stamp, photo, cta, up
span, SRC, tag, HOLD, CROP, WD = B.span, B.SRC, B.tag, B.HOLD, B.CROP, B.WD
M = D / 'music'; V = lambda k: D / 'vo' / f'{k}.mp3'
HUB = '/Users/charlotteharris/code/BLC/videos-for-charlotte/hub-footage/'
HB = lambda i: glob.glob(HUB + f'*{i}*.mp4')[0]
SC = json.load(open(D / 'scripts_v4.json')); S3 = json.load(open(D / 'scripts_v3.json'))
FIXW = {'middens': 'Midlands', 'inquiries': 'enquiries', 'inquiry': 'enquiry', 'sit': 'sift'}

def capchunks(name, cls, key, a0, b0, top=1420, size=66, n=4):
    """Captions that come in phrase by phrase as the person says them (white, key phrase builds per chunk)."""
    ws = [w for w in WD[key] if w[1] >= a0 - 0.05 and w[1] < b0 - 0.05]
    out = []; chunk = []
    for w in ws:
        chunk.append(w)
        if len(chunk) >= n or w[0].endswith(('.', ',', '?', '!')):
            out.append(chunk); chunk = []
    if chunk: out.append(chunk)
    for i in range(len(out) - 1, -1, -1):   # never a word on its own: join it to the phrase it belongs to
        if len(out[i]) == 1 and len(out) > 1:
            j = i - 1 if i > 0 else 1
            out[j] = (out[j] + out[i]) if j < i else (out[i] + out[j]); del out[i]
    caps = []
    for i, c in enumerate(out):
        txt = ' '.join(FIXW.get(x[0].lower().strip('.,?!'), x[0]) for x in c).strip()
        if i == 0: txt = txt[0].upper() + txt[1:]
        t0 = max(c[0][1] - a0 - 0.05, 0); t1 = (out[i + 1][0][1] - a0 - 0.05) if i + 1 < len(out) else (b0 - a0)
        pngp = png(f'{name}c{i}', cls, f'<div style="position:absolute;left:60px;right:60px;top:{top}px;text-align:center;font-family:Inter;font-weight:900;font-size:{size}px;line-height:1.1;color:#fff;text-shadow:0 0 10px #000,0 4px 22px rgba(0,0,0,.95)">{txt}</div>', transparent=True)
        caps.append((pngp, t0, t1))
    return caps

def speak(name, key, st, en, who, cls, bg, box=(0, 260, 1080, 1100), crop=None, gray=False, top_label='', b_fix=None, stamp_html='', cap_top=1420):
    a0, b0, words = span(key, st, en)
    if b_fix: b0 = b_fix(a0, b0)
    print('  ', key, repr(words), f'{b0 - a0:.1f}s', flush=True)
    over = png(name + 'o', cls, top_label + stamp_html + tag(who, top=box[1] + box[3] - 80, left=box[0] + 24), transparent=True)
    return clipfit(name, SRC[key], a0, b0, box=box, bg=bg, over=over, crop=crop, gray=gray, caps=capchunks(name, cls, key, a0, b0, top=cap_top))

def muted(name, key, at, vo, who, cls, bg, stamps_html, box=(0, 260, 1080, 1100), crop=None, gray=False, pad=0.3):
    """The client's clip playing silently while the voiceover introduces them, stamps on top."""
    d = dur(vo) + pad
    over = png(name + 'o', cls, stamps_html + tag(who, top=box[1] + box[3] - 80, left=box[0] + 24), transparent=True)
    return clipfit(name, SRC[key], at, at + d, box=box, bg=bg, over=over, crop=crop, gray=gray, mute_with=vo)

def vo_broll(name, cls, inner, vo, broll, pad=0.3, ss=0.0, dim=0.12):
    return over_broll(name, broll, dur(vo) + pad, over=png(name, cls, inner, transparent=True), audio=vo, ss=ss, dim=dim)
def split_vo(name, cls, inners, vo, broll, pad=0.3, dim=0.12):
    d = dur(vo) + pad; n = len(inners)
    return [over_broll(f'{name}{i}', broll, d / n, over=png(f'{name}{i}', cls, inner, transparent=True), audio=vo, a0=i * d / n, ss=i * d / n, dim=dim) for i, inner in enumerate(inners)]

for k, i in {'hdiary': '06920d53', 'h20': 'ebbe7a1d', 'hexp': '33c78589', 'hharv': '218067ff', 'hhq': '3196d1be', 'hsoph': 'a856d6ec'}.items():
    SRC[k] = HB(i)

# ---------------- 1 ----------------
def v1():
    s = SC['1']; P = []; cls = 'bd'; blk = png('u1bg', cls, '')
    P.append(card('u1-h1', png('u1-h1', cls, '<div class="huge" style="top:460px;font-size:190px;text-align:center;left:40px;right:40px">YOUR <span class="y">AGENCY</span> WON\'T WANT YOU <span class="r">WATCHING</span> THIS AD</div>'),
                  dur(V('q1_hook1')) + 0.15, V('q1_hook1')))
    ws = vidkit.words(V('q1_hook2')); t = lambda *w: next(a for x, a, b in ws if any(k in x.lower() for k in w))
    marks = [0, t('turned'), t('without'), dur(V('q1_hook2')) + 0.3]
    st = [stamp(s['on_s1'], 380, -6, '#ffd43b', 160, 'Anton'), stamp(s['on_s2'], 720, 4, '#ff3b30', 190, 'Anton'), stamp(s['on_s3'], 1120, -3, '#ffffff', 100, 'Anton')]
    for i in range(3):
        P.append(over_broll(f'u1-h2{i}', HB('8164aeda'), marks[i + 1] - marks[i], over=png(f'u1-h2{i}', cls, ''.join(st[:i + 1]), transparent=True),
                            audio=V('q1_hook2'), a0=marks[i], ss=marks[i], dim=0.45))
    P += split_vo('u1-p1', cls, [stamp(s['on_p1'], 760, -4, '#ffd43b', 120, 'Anton')], V('q1_p1'), HB('8164aeda'), dim=0.3)
    P += split_vo('u1-p2', cls, [stamp(s['on_p2'], 760, -4, '#ffd43b', 120, 'Anton'), stamp(s['on_p3'], 760, 3, '#ffd43b', 120, 'Anton'), stamp(s['on_p4'], 760, -3, '#3ddc84', 110, 'Anton')], V('q1_p2'), HB('0245a3e3'), dim=0.3)
    P += split_vo('u1-p3', cls, [stamp(s['on_p5'], 760, 4, '#3ddc84', 120, 'Anton')], V('q1_p3'), HB('7a0c144e'), dim=0.3)
    P.append(vo_broll('u1-pr', cls, '<div class="huge" style="top:700px;font-size:200px;text-align:center;left:40px;right:40px">THE <span class="y">PROOF.</span></div>', V('q1_proof'), HB('453a8eaf'), dim=0.45))
    P.append(speak('u1-q0', 'hsoph', 'yeah business is good', 'now', 'Sophie, LJP Plumbing &amp; Heating', cls, blk, gray=True, crop=CROP['sophie_full'], stamp_html=stamp(s['on_ljp'], 140, -3, '#ffd43b', 84, 'Anton')))
    P.append(speak('u1-q1', 'hdiary', "it's nice to look", 'week', 'Stuart, GasWorx', cls, blk, gray=True, crop='720:520:0:400', b_fix=lambda a, b: vidkit.snap(SRC['hdiary'], [w for w in WD['hdiary'] if w[0].lower().startswith('week')][0][2] + 0.05, -0.05, 0.12),
                   stamp_html=stamp(s['on_gw'], 140, 3, '#ffd43b', 84, 'Anton')))
    P.append(speak('u1-q2', 'hhq', "we've installed", 'number', 'HQ Group', cls, blk, gray=True, crop='720:530:0:0', stamp_html=stamp('700+ INSTALLS, DOUBLED', 140, -3, '#ffd43b', 96, 'Anton')))
    P.append(speak('u1-q3', 'hharv', "they've been", 'what they want', 'Harvard Renewables', cls, blk, gray=True, stamp_html=stamp('BEST LEADS SINCE WE STARTED', 140, 3, '#ffd43b', 84, 'Anton')))
    P.append(card('u1-e', png('u1-e', cls, '<div class="huge" style="top:330px;font-size:190px"><span class="y">12+</span> SURVEYS<br>A MONTH.<br><span class="r">GUARANTEED.</span></div>'
                  + cta(bg='#ffd43b', fg='#111', font='Inter').replace('font-family:Inter"', 'font-family:Inter;font-size:50px"')), dur(V('q1_end')) + HOLD, V('q1_end')))
    return join('01 Under 5k in 67k out v4', P, track=M / 'm1_hype.mp3')

# ---------------- 13 ----------------
def v13():
    s = S3['13']; P = []; cls = 'pw'; blk = png('u13bg', cls, '<div style="position:absolute;inset:0;background:#080b10"></div>')
    st2 = lambda a, b: stamp(a, 120, -4, '#3ddc84', 100) + (stamp(b, 1180, 3, '#3ddc84', 84) if b else '')
    P.append(vo_broll('u13-h', cls, '<div class="mid" style="top:600px;font-size:180px">TYPICAL RESULTS.<br><b>REAL INSTALLERS.</b></div>', V('q13_hook'), HB('27b8ca2a'), dim=0.45))
    P.append(muted('u13-lm', 'hsoph', 1.0, V('r13_ljp'), 'Sophie, LJP Plumbing &amp; Heating', cls, blk, st2(s['on_ljp1'], s['on_ljp2']), crop=CROP['sophie_full']))
    P.append(speak('u13-l1', 'hsoph', 'yeah business is good', 'now', 'Sophie, LJP Plumbing &amp; Heating', cls, blk, crop=CROP['sophie_full']))
    P.append(speak('u13-l2', 'hsoph', 'i know you said', 'quick', 'Sophie, LJP Plumbing &amp; Heating', cls, blk, crop=CROP['sophie_full']))
    P.append(muted('u13-gm', 'hdiary', 0.2, V('r13_gw'), 'Stuart, GasWorx', cls, blk, st2(s['on_gw1'], None), crop='720:520:0:400'))
    P.append(speak('u13-g1', 'hdiary', "it's nice to look", 'jobs each', 'Stuart, GasWorx', cls, blk, crop='720:520:0:400'))
    P.append(speak('u13-g2', 'gconf', 'for the first time', 'year', 'Stuart, GasWorx', cls, blk, b_fix=lambda a, b: [w for w in WD['gconf'] if w[0].lower().startswith('year')][0][2] + 0.04))
    P.append(muted('u13-gm2', 'hexp', 0.5, V('q13_gw2'), 'Stuart, GasWorx', cls, blk, stamp('HIRING + EXPANDING', 120, -4, '#3ddc84', 100)))
    P.append(speak('u13-g3', 'hexp', 'i very much want', 'team', 'Stuart, GasWorx', cls, blk))
    P.append(speak('u13-hq', 'hhq', "we've installed", 'number', 'HQ Group', cls, blk, crop='720:530:0:0', stamp_html=stamp('700+ INSTALLS, DOUBLED', 120, -4, '#3ddc84', 100)))
    P.append(speak('u13-hv', 'hharv', "they've been", 'what they want', 'Harvard Renewables', cls, blk, stamp_html=stamp('BEST LEADS SINCE WE STARTED', 120, 3, '#3ddc84', 90)))
    P.append(vo_broll('u13-e1', cls, f'<div class="mid" style="top:560px;font-size:170px">{s["on_end"]}</div>', V('r13_end1'), HB('453a8eaf'), dim=0.55))
    P.append(card('u13-e2', png('u13-e2', cls, f'<div class="mid" style="top:520px;font-size:170px">{s["on_end"]}</div>' + cta(font="'Bebas Neue'")), dur(V('r13_end2')) + HOLD, V('r13_end2')))
    return join('13 Typical results v4', P, track=M / 'm13_indiepop.mp3')

# ---------------- 23 ----------------
TICK = 'WARM HOMES LOAN · GOVERNMENT-BACKED · NOW LIVE'
def tvo(l3a, l3b, top=1150):
    return ('<div class="live">● LIVE</div><div class="chan">INSTALLER NEWS</div>'
            f'<div class="l3" style="top:{top}px"><span class="r">{l3a}</span><div class="w">{l3b}</div></div><div class="tick" style="font-size:40px">{TICK}</div>')
def brad(name, key, st, en, broll, l3a, l3b, b_fix=None):
    a0, b0, words = span(key, st, en)
    if b_fix: b0 = b_fix(a0, b0)
    print('  ', key, repr(words), f'{b0 - a0:.1f}s', flush=True)
    over = png(name + 'o', 'tv', '<div style="position:absolute;left:60px;right:60px;top:240px;height:546px;border:6px solid #fff"></div>' + tvo(l3a, l3b, 840) + tag('Brad Clark, InstallrHub', top=700, left=90), transparent=True)
    return over_broll(name, broll, 0, over=over, clipsrc=SRC[key], ca=a0, cb=b0, box=(66, 246, 948, 534), crop=CROP.get(key), dim=0.12)
def v23():
    s = S3['23']; s4 = SC['23']; P = []; cls = 'tv'; BR_ = BR
    P.append(brad('u23-1', 'y04', 'the government has just announced', 'changer', BR_ + 'drone.mp4', 'BREAKING', s['on_lower1']))
    P.append(vo_broll('u23-o', cls, tvo('BREAKING', s['on_obj']), V('r23_obj'), BR_ + 'homeowner-man.mp4', dim=0.05))
    P.append(brad('u23-2', 'y05', 'every installer has had', 'solve', BR_ + 'garden.mp4', 'BREAKING', s['on_lower2']))
    P.append(brad('u23-3', 'w602', 'it opens up a whole new', 'before', BR_ + 'laptop.mp4', 'ANALYSIS', s['on_lower3']))
    jobs_end = lambda a, b: vidkit.snap(SRC['y05'], [w for w in WD['y05'] if w[0].lower().startswith('jobs')][0][2] + 0.04, -0.03, 0.1)
    P.append(brad('u23-4', 'y05', 'can your surveyor', 'these jobs', BR_ + 'surveyor-door.mp4', 'THE QUESTION', s['on_lower4'], b_fix=jobs_end))
    P.append(vo_broll('u23-x1', cls, tvo('THE OPPORTUNITY', s['on_outcome']), V('r23_out1'), BR_ + 'team-vans.mp4', dim=0.05))
    P.append(vo_broll('u23-x2', cls, tvo('THE PROBLEM', 'Installers, not marketers'), V('r23_out2'), BR_ + 'waiting.mp4', dim=0.05))
    P.append(vo_broll('u23-a', cls, tvo('STEP 1', s4['on_ads']), V('q23_ads'), HB('8164aeda'), dim=0.05))
    P.append(vo_broll('u23-c', cls, tvo('STEP 2', s4['on_call']), V('q23_call'), HB('0245a3e3'), dim=0.05))
    P.append(vo_broll('u23-q', cls, tvo('STEP 3', s4['on_qual']), V('q23_qual'), HB('10f1e96c'), dim=0.05))
    P.append(card('u23-e', png('u23-e', cls, '<div class="live">● LIVE</div><div class="chan">INSTALLER NEWS</div>'
                  f'<div class="l3" style="top:420px"><span class="r">FOR INSTALLERS</span><div class="w">{s["on_end"]}</div></div>' + cta(font='Oswald')), dur(V('r23_end')) + HOLD, V('r23_end')))
    return join('23 Warm Homes Loan news v4', P, track=M / 'm23_news.mp3')

# ---------------- 26 ----------------
def v26():
    s = S3['26']; s4 = SC['26']; P = []; cls = 'ct'
    top = '<div style="position:absolute;left:0;right:0;top:130px;text-align:center"><span style="background:#3ddc84;color:#06210f;font-family:Inter;font-weight:800;font-size:40px;padding:12px 30px;border-radius:40px">For UK heat pump &amp; solar installers</span></div>'
    bg = png('u26bg', cls, '<div style="position:absolute;inset:0;background:#0b1a33"></div>'); box = (0, 300, 1080, 1080)
    cliff = lambda a, b: vidkit.snap(SRC['gerr'], [w for w in WD['gerr'] if w[0].lower().startswith('cliff')][0][2] + 0.05, -0.05, 0.12)
    yr = lambda a, b: [w for w in WD['gconf'] if w[0].lower().startswith('year')][0][2] + 0.04
    seq = [('gerr', 'so my marketing', 'erratic', None, None), ('gerr', 'we could do a few surveys', 'cliff', cliff, None), ('h20', "let's just say", 'admin', lambda a, b: b + 0.3, '720:520:0:400'),
           ('hdiary', "it's nice to look", 'jobs each', None, '720:520:0:400'), ('gwarm', 'i like the fact', 'warmer', None, None), ('gconf', 'for the first time', 'year', yr, None)]
    for i, (key, st, en, bf, cr) in enumerate(seq):
        P.append(speak(f'u26-{i}', key, st, en, 'Stuart, GasWorx', cls, bg, box=box, top_label=top, b_fix=bf, crop=cr))
    P += split_vo('u26-p1', cls, [B.cap(f'<b>{s["on_process1"]}</b>', top=1500, size=84)], V('r26_p1'), HB('8164aeda'))
    P += split_vo('u26-p2', cls, [B.cap(f'<b>{s["on_process2"]}</b>', top=1500, size=84), B.cap(f'<b>{s["on_process3"]}</b>', top=1500, size=84)], V('r26_p2'), HB('e6582f3d'))
    P.append(vo_broll('u26-r', cls, '<div class="nav" style="background:rgba(11,26,51,.8)"><span class="pl">GasWorx</span><h1><b>£63k</b> won in just a few weeks.</h1>'
                      '<p style="font-size:58px;color:#d5ddeb;margin-top:40px;line-height:1.25">Hiring a sales rep.<br>Expanding into new locations.</p></div>', V('r26_res'), HB('634b74ef'), dim=0.0))
    P.append(speak('u26-x1', 'hexp', 'i very much want', 'team', 'Stuart, GasWorx', cls, bg, box=box, top_label=top))
    P.append(vo_broll('u26-o', cls, f'<div class="mid" style="position:absolute;left:60px;right:60px;top:780px;text-align:center;font-family:Inter;font-weight:900;font-size:120px;color:#fff;text-shadow:0 4px 30px #000">{s4["on_oneoff"].capitalize()}.</div>', V('q26_oneoff'), HB('453a8eaf'), dim=0.35, pad=0.5))
    P.append(vo_broll('u26-t', cls, f'<div class="bigcap" style="top:1450px">{s["on_typical"].capitalize()}</div>', V('r26_typ'), HB('27b8ca2a'), dim=0.1, pad=1.2))
    P.append(vo_broll('u26-b', cls, '<div class="bigcap" style="top:1450px">Ads. Calls. <b>Booked surveys.</b></div>', V('q26_end'), HB('b3132835'), dim=0.15, pad=0.2))
    P.append(card('u26-e', png('u26-e', cls, '<div class="nav"><span class="pl">For UK heat pump &amp; solar installers</span><h1>Stack out your <b>2027</b>.</h1></div>' + cta()), HOLD, None))
    return join('26 GasWorx story v4', P, track=M / 'm26_warm.mp3')

ALL = {1: v1, 13: v13, 23: v23, 26: v26}
if __name__ == '__main__':
    for k in (map(int, sys.argv[1:]) if len(sys.argv) > 1 else ALL):
        print('video', k, flush=True); print(ALL[k](), flush=True)
    print('OVERFLOWS', [o for o in OVERFLOWS if 'tape' not in str(o)])
