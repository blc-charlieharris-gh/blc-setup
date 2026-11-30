"""Round 6 (23 Nov): no repeated Trusted-by text, B-roll never zoomed or frozen, shorter expansion clip, new ads clip.
Round 5 (22 Nov night): every note from Charlotte's round 4 review, see SKILL.md 'Line breaks and filters'."""
import sys, json, glob, subprocess, re
import build_v4 as P4
import vbuild
from build_v4 import *
S5 = json.load(open(D / 'scripts_v5.json'))
NB = lambda t: t.replace(' ', '&nbsp;').replace('-', '&#8209;')   # keep a phrase on one line, hyphens never break
def stamp2(lines, top, rot=-4, col='#ffd43b', size=96, font='Anton'):
    """A stamp with fixed line breaks: each line kept whole (never '£10' / 'back per £1')."""
    inner = '<br>'.join(NB(l) for l in lines)
    return (f'<div style="position:absolute;left:40px;right:40px;top:{top}px;text-align:center"><span style="display:inline-block;transform:rotate({rot}deg);'
            f'border:12px solid {col};color:{col};font-family:{font};font-size:{size}px;line-height:1.05;padding:10px 34px;background:rgba(0,0,0,.62)">{inner}</span></div>')
def panel(html, top, size=110, font="'Bebas Neue'", col='#fff'):
    return (f'<div style="position:absolute;left:50px;right:50px;top:{top}px;text-align:center;padding:34px 30px;background:rgba(8,11,16,.78);border-radius:26px;'
            f'font-family:{font};font-size:{size}px;line-height:1.05;color:{col}">{html}</div>')
def vo_trim(src, a, b, name):
    out = D / 'vo' / f'{name}.mp3'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-t', f'{b - a:.3f}', '-i', str(src), '-af', 'afade=t=in:d=0.02,afade=t=out:st=%.3f:d=0.05' % (b - a - 0.06), str(out)], check=True)
    return out
GW_A = vo_trim(V('r13_gw'), 0, 3.45, 'r13_gw_a')          # "GasWorx won sixty three grand in just a few weeks."
GW_B = vo_trim(V('r13_gw'), 3.55, dur(V('r13_gw')), 'r13_gw_b')   # "Now hiring a sales rep, they're expanding into new locations."
DIARY_CROP = '720:520:0:400'

def speak_at(name, key, a_fix, b_fix, who, cls, bg, cap_shift=0.0, **kw):
    """speak() with the cut points re-timed on a fresh transcript of just that stretch (whole-file word times drift)."""
    a0, b0, _ = span(key, *kw.pop('words'))
    a0 = a_fix(a0) if a_fix else a0; b0 = b_fix(b0) if b_fix else b0
    box = kw.get('box', (0, 260, 1080, 1100))
    over = png(name + 'o', cls, kw.get('top_label', '') + tag(who, top=box[1] + box[3] - 80, left=box[0] + 24), transparent=True)
    print('  ', key, f'{a0:.2f}-{b0:.2f}', flush=True)
    return clipfit(name, SRC[key], a0, b0, box=box, bg=bg, over=over, caps=capchunks(name, cls, key, a0 + cap_shift, b0 + cap_shift, top=1420))   # cap_shift: whole-file word times run late here
EXP_END = lambda b: vidkit.snap(SRC['hexp'], 23.13, -0.06, 0.05)     # after "...north and east of the country", before "oil"
EXP_B = lambda a: vidkit.snap(SRC['hexp'], 36.97, -0.04, 0.05)       # after "yeah,", before "looking for another engineer"
ADS = str(D / 'ai' / 'ads_zoomout.mp4')   # our homeowner ads: one playing, zooming out to more (from IH ad v05, 7.7-12.8s, its caption cropped off)
AI = lambda n: str(D / 'ai' / f'r11_{n}.mp4')   # Seedance drafts (Higgsfield), 23 Nov
HBo = lambda i: (glob.glob(HUB + f'*{i}*.mp4') or [None])[0]   # optional Hub shot
def ADS_MONTAGE():
    """Our newer heat pump and solar ads, 0.6s each, fitted whole (never zoomed). Falls back to the ads clip."""
    fs = sorted(glob.glob(HUB + 'library-ads/*'))
    if not fs: return ADS
    out = W / 'ads_montage.mp4'; parts = []; per = f'{max(0.3, 3.2 / len(fs)):.3f}'
    for i, f in enumerate(fs):
        o = W / f'adm_{i}.mp4'
        inp = ['-loop', '1', '-t', per, '-i', f] if f.lower().endswith(('.png', '.jpg', '.jpeg')) else ['-ss', '1', '-t', per, '-i', f]
        subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex',
                        '[0:v]setsar=1,split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=24:2,eq=brightness=-0.15[bl];'
                        '[b]scale=1000:1780:force_original_aspect_ratio=decrease[fg];[bl][fg]overlay=(W-w)/2:(H-h)/2,fps=30,format=yuv420p[v]',
                        '-map', '[v]', '-t', per, '-an', '-c:v', 'libx264', '-crf', '20', str(o)], check=True)
        parts.append(o)
    lst = W / 'adm.txt'; lst.write_text(''.join(f"file '{x}'\n" for x in parts))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(lst), '-c', 'copy', str(out)], check=True)
    return out
def pool(*xs): vbuild.FILL[:] = [x for x in xs if x]   # spare shots for lines that outrun their B-roll

# ---------------- 1 ----------------
def v1():
    s = SC['1']; s5 = S5['1']; P = []; cls = 'bd'; blk = png('w1bg', cls, '')
    pool(HB('39fab5f5'), HB('6584b7b0'), BR + 'laptop.mp4', HB('4de509c7'))   # never bdb0f762: its own 300+ text
    ws = vidkit.words(V('q1_hook1')); t = lambda *w: next(a for x, a, b in ws if any(k in x.lower() for k in w))
    m = [0, t("won't", 'wont'), t('watching'), dur(V('q1_hook1')) + 0.2]
    lines = ['YOUR <span class="y">AGENCY</span>', "WON'T WANT YOU", '<span class="r">WATCHING</span> THIS AD']
    for i in range(3):
        html = '<div class="huge" style="top:560px;font-size:138px;text-align:center;left:20px;right:20px">' + '<br>'.join(NB(l).replace('&nbsp;class', ' class') for l in lines[:i + 1]) + '</div>'
        P.append(card(f'w1-h1{i}', png(f'w1-h1{i}', cls, html), m[i + 1] - m[i], V('q1_hook1'), a0=m[i]))
    ws2 = vidkit.words(V('q1_hook2')); t2 = lambda *w: next(a for x, a, b in ws2 if any(k in x.lower() for k in w))
    marks = [0, t2('5,000', 'five'), t2('67', 'sixty'), t2('without'), dur(V('q1_hook2')) + 0.3]
    st = [stamp2(['£5K IN'], 380, -6, '#ffd43b', 160), stamp2([s['on_s2']], 720, 4, '#ff3b30', 190), stamp2(['NO CALLS.', 'NO CHASING.'], 1080, -3, '#ffffff', 96)]
    for i in range(4):   # stamps land on "five grand", "sixty seven", "without"
        P.append(over_broll(f'w1-h2{i}', HB('8164aeda'), marks[i + 1] - marks[i], over=png(f'w1-h2{i}', cls, ''.join(st[:i]) or '<div></div>', transparent=True),
                            audio=V('q1_hook2'), a0=marks[i], ss=marks[i] + 0.4, dim=0.2))   # skip the clip's own first-frame caption
    P.append(vo_broll('w1-a', cls, stamp2(['RIGHT ADS.', 'THEIR AREA.'], 760, -4), V('s1_how1'), ADS, dim=0.15))
    P.append(vo_broll('w1-b', cls, stamp2(['CALLED WITHIN', 'FIVE MINUTES.'], 760, 3), V('s1_how2a'), HB('0245a3e3'), dim=0.1))
    P += split_vo('w1-c', cls, [stamp2(['FREEBIE HUNTERS', 'FILTERED OUT.'], 760, -3), stamp2(['ONLY PRICE&#8209;QUALIFIED', 'HOMEOWNERS BOOKED.'], 760, 3, '#3ddc84')], V('s1_how2b'), HB('10f1e96c'), dim=0.1)
    P += split_vo('w1-d', cls, [stamp2(['EVERY LEAD FOLLOWED UP', 'UNTIL SURVEY DAY.'], 760, -3, '#ffd43b', 84), stamp2(['DECISION MAKERS', 'THERE AND READY.'], 760, 4, '#3ddc84', 84)], V('s1_how3b'), HB('7a0c144e'), dim=0.1)
    P.append(vo_broll('w1-pr', cls, panel('THE <span style="color:#ffd43b">PROOF.</span>', 760, 220, 'Anton'), V('q1_proof'), HB('453a8eaf'), dim=0.05))
    P.append(speak('w1-q0', 'hsoph', 'yeah business is good', 'now', 'Sophie, LJP Plumbing &amp; Heating', cls, blk, gray=True, crop=CROP['sophie_full'], stamp_html=stamp2(['LJP: £67K WON'], 110, -3, '#ffd43b', 84)))
    P.append(speak('w1-q1', 'hdiary', "it's nice to look", 'week', 'Stuart, GasWorx', cls, blk, gray=True, crop=DIARY_CROP,
                   b_fix=lambda a, b: vidkit.snap(SRC['hdiary'], [w for w in WD['hdiary'] if w[0].lower().startswith('week')][0][2] + 0.05, -0.05, 0.12),
                   stamp_html=stamp2(['GASWORX: £63K WON'], 110, 3, '#ffd43b', 84)))
    P.append(speak('w1-q2', 'hhq', "we've installed", 'month', 'HQ Group', cls, blk, gray=True, crop='720:530:0:0', stamp_html=stamp2(['700+ INSTALLS,', 'DOUBLED THE NUMBER'], 110, -3, '#ffd43b', 96)))
    P.append(speak('w1-q3', 'hharv', "they've been", 'what they want', 'Harvard Renewables', cls, blk, gray=True, stamp_html=stamp2(['BEST LEADS', 'SINCE WE STARTED'], 110, 3, '#ffd43b', 90)))
    P.append(vo_broll('w1-br', cls, '', V('s1_bridge'), HB('27b8ca2a'), dim=0.05, pad=0.5))
    end = ('<div class="huge" style="top:330px;font-size:190px"><span class="y">12+</span> SURVEYS<br>A MONTH.<br><span class="r" style="font-size:100px">GUARANTEED&nbsp;IN&nbsp;WRITING.</span></div>'
           + cta(bg='#ffd43b', fg='#111', font='Inter').replace('font-family:Inter"', 'font-family:Inter;font-size:50px"'))
    P.append(card('w1-e', png('w1-e', cls, end), dur(V('q1_end')) + HOLD, V('q1_end')))
    return join('01 Under 5k in 67k out v6', P, track=M / 'm1_hype.mp3')

# ---------------- 13 ----------------
def v13():
    s = S3['13']; P = []; cls = 'pw'; blk = png('w13bg', cls, '<div style="position:absolute;inset:0;background:#080b10"></div>')
    P.append(vo_broll('w13-h', cls, panel('TYPICAL RESULTS.<br><span style="color:#3ddc84">REAL INSTALLERS.</span>', 1240, 140), V('q13_hook'), HB('27b8ca2a'), dim=0.0))
    P.append(muted('w13-lm', 'hsoph', 1.0, V('r13_ljp'), 'Sophie, LJP Plumbing &amp; Heating', cls, blk, stamp2(['£67K WON'], 120, -4, '#3ddc84', 110, "'Bebas Neue'") + stamp2(['HIRING MORE ENGINEERS'], 1180, 3, '#3ddc84', 84, "'Bebas Neue'"), crop=CROP['sophie_full']))
    P.append(speak('w13-l1', 'hsoph', 'yeah business is good', 'now', 'Sophie, LJP Plumbing &amp; Heating', cls, blk, crop=CROP['sophie_full']))
    P.append(speak('w13-l2', 'hsoph', 'i know you said', 'quick', 'Sophie, LJP Plumbing &amp; Heating', cls, blk, crop=CROP['sophie_full']))
    P.append(muted('w13-gm', 'hdiary', 0.2, GW_A, 'Stuart, GasWorx', cls, blk, stamp2(['£63K WON IN', 'JUST A FEW WEEKS'], 120, -4, '#3ddc84', 96, "'Bebas Neue'"), crop=DIARY_CROP))
    P.append(speak('w13-g1', 'hdiary', "it's nice to look", 'jobs each', 'Stuart, GasWorx', cls, blk, crop=DIARY_CROP))
    P.append(speak('w13-g2', 'gconf', 'for the first time', 'year', 'Stuart, GasWorx', cls, blk, b_fix=lambda a, b: [w for w in WD['gconf'] if w[0].lower().startswith('year')][0][2] + 0.04))
    P.append(muted('w13-gm2', 'hexp', 0.5, GW_B, 'Stuart, GasWorx', cls, blk, stamp2(['HIRING A SALES REP.', 'NOW EXPANDING.'], 120, -4, '#3ddc84', 96, "'Bebas Neue'")))
    P.append(speak_at('w13-g3', 'hexp', None, EXP_END, 'Stuart, GasWorx', cls, blk, words=('i very much want', 'east')))
    P.append(speak_at('w13-g4', 'hexp', EXP_B, None, 'Stuart, GasWorx', cls, blk, cap_shift=0.88, words=('looking for another', 'team')))
    P.append(speak('w13-hq', 'hhq', "we've installed", 'month', 'HQ Group', cls, blk, crop='720:530:0:0', stamp_html=stamp2(['700+ INSTALLS, DOUBLED'], 120, -4, '#3ddc84', 100, "'Bebas Neue'")))
    P.append(speak('w13-hv', 'hharv', "they've been", 'what they want', 'Harvard Renewables', cls, blk, stamp_html=stamp2(['BEST LEADS SINCE WE STARTED'], 120, 3, '#3ddc84', 88, "'Bebas Neue'")))
    endt = NB('STACK YOUR 2027.') + '<br><span style="color:#3ddc84">' + NB('BOOK YOUR FREE CALL.') + '</span>'
    P.append(vo_broll('w13-e1', cls, panel(endt, 1180, 112), V('r13_end1'), HB('453a8eaf'), dim=0.0))
    P.append(card('w13-e2', png('w13-e2', cls, panel(endt, 520, 112) + cta(font="'Bebas Neue'")), dur(V('r13_end2')) + HOLD, V('r13_end2')))
    return join('13 Typical results v6', P, track=M / 'm13_indiepop.mp3')

# ---------------- 23 ----------------
def v23():
    s = S3['23']; s4 = SC['23']; s5 = S5['23']; P = []; cls = 'tv'
    pool(BR + 'phone-van.mp4', BR + 'vans.mp4', BR + 'homeowner-form.mp4', HB('4de509c7'), BR + 'callcentre.mp4', HBo('68ffb4e0'), HBo('1a3d6333'), HBo('05fc59d8'), HBo('439cb96b'), HBo('4d4a0fa2'))
    P.append(P4.brad('w23-1', 'y04', 'the government has just announced', 'changer', BR + 'drone.mp4', 'BREAKING', 'GOVERNMENT&#8209;BACKED&nbsp;LOAN NOW&nbsp;LIVE'))
    P.append(vo_broll('w23-o', cls, P4.tvo('BREAKING', s['on_obj']), V('r23_obj'), BR + 'homeowner-man.mp4', dim=0.05))
    P.append(P4.brad('w23-2', 'y05', 'every installer has had', 'solve', BR + 'garden.mp4', 'BREAKING', s['on_lower2']))
    P.append(P4.brad('w23-3', 'w602', 'it opens up a whole new', 'before', BR + 'laptop.mp4', 'ANALYSIS', s['on_lower3']))
    lost = lambda a, b: min(dur(SRC['y05']) - 0.02, vidkit.snap(SRC['y05'], [w for w in WD['y05'] if w[0].lower().startswith('lost')][-1][2] + 0.1, -0.05, 0.25))
    P.append(P4.brad('w23-4', 'y05', 'can your surveyor', 'lost', BR + 'surveyor-door.mp4', 'THE QUESTION', s['on_lower4'], b_fix=lost))   # Brad finishes his point
    P.append(vo_broll('w23-x1', cls, P4.tvo('THE OPPORTUNITY', s['on_outcome']), V('r23_out1'), BR + 'team-vans.mp4', dim=0.05))
    P.append(vo_broll('w23-x2', cls, P4.tvo('THE PROBLEM', 'Installers, not marketers'), V('r23_out2'), AI('knock'), dim=0.05))
    P.append(vo_broll('w23-br', cls, P4.tvo('THE FIX', s5['on_bridge'].capitalize().rstrip('.')), V('s23_bridge'), AI('van'), dim=0.05))
    P.append(vo_broll('w23-a', cls, P4.tvo('STEP 1', s4['on_ads']), V('q23_ads'), ADS, dim=0.05))
    P.append(vo_broll('w23-c', cls, P4.tvo('STEP 2', s4['on_call']), V('q23_call'), HB('0245a3e3'), dim=0.05))
    P.append(vo_broll('w23-q', cls, P4.tvo('STEP 3', 'ONLY EAGER,<br>PRICE&#8209;QUALIFIED&nbsp;HOMEOWNERS'), V('q23_qual'), HB('10f1e96c'), dim=0.05))
    pool(HB('27b8ca2a'))   # four installers talking, then the Trusted by 150+ grid
    P.append(vo_broll('w23-sp', cls, P4.tvo('SOCIAL PROOF', 'Trusted by 150+ installers'), D / 'vo' / 's23_trust_a.mp3', HB('453a8eaf'), dim=0.0, pad=0.4))
    P.append(card('w23-e', png('w23-e', cls, '<div class="live">● LIVE</div><div class="chan">INSTALLER NEWS</div>'
                  f'<div class="l3" style="top:420px"><span class="r">FOR INSTALLERS</span><div class="w">Stack 2027<br>before your competitors do</div></div>' + cta(font='Oswald')), dur(V('r23_end')) + HOLD, V('r23_end')))
    return join('23 Warm Homes Loan news v6', P, track=M / 'm23_news.mp3')

# ---------------- 26 ----------------
def v26():
    s = S3['26']; s4 = SC['26']; P = []; cls = 'ct'
    pool(HB('8164aeda'), HB('3f83c11e'), HB('6584b7b0'), HB('da6ec499'))   # ads clip runs on into our ad phones
    top = '<div style="position:absolute;left:0;right:0;top:130px;text-align:center"><span style="background:#3ddc84;color:#06210f;font-family:Inter;font-weight:800;font-size:40px;padding:12px 30px;border-radius:40px">For UK heat pump &amp; solar installers</span></div>'
    bg = png('w26bg', cls, '<div style="position:absolute;inset:0;background:#0b1a33"></div>'); box = (0, 300, 1080, 1080)
    cliff = lambda a, b: vidkit.snap(SRC['gerr'], [w for w in WD['gerr'] if w[0].lower().startswith('cliff')][0][2] + 0.05, -0.05, 0.12)
    yr = lambda a, b: [w for w in WD['gconf'] if w[0].lower().startswith('year')][0][2] + 0.04
    seq = [('gerr', 'so my marketing', 'erratic', None, None), ('gerr', 'we could do a few surveys', 'cliff', cliff, None), ('h20', "let's just say", 'admin', lambda a, b: b + 0.3, DIARY_CROP),
           ('hdiary', "it's nice to look", 'jobs each', None, DIARY_CROP), ('gwarm', 'i like the fact', 'warmer', None, None), ('gconf', 'for the first time', 'year', yr, None)]
    for i, (key, st, en, bf, cr) in enumerate(seq):
        P.append(speak(f'w26-{i}', key, st, en, 'Stuart, GasWorx', cls, bg, box=box, top_label=top, b_fix=bf, crop=cr))
    P += split_vo('w26-p1', cls, [panel('Hyper&#8209;targeted ads<br>in your area', 1440, 80, 'Inter')], V('r26_p1'), ADS, dim=0.0)
    P += split_vo('w26-p2', cls, [panel('Called within<br>five minutes', 1440, 80, 'Inter'), panel('Only price&#8209;qualified<br>surveys booked', 1440, 80, 'Inter')], V('r26_p2'), HB('e6582f3d'), dim=0.0)
    P.append(vo_broll('w26-r', cls, '<div class="nav" style="background:rgba(11,26,51,.8)"><span class="pl">GasWorx</span><h1><b>£63k</b> won<br>in just a few&nbsp;weeks.</h1>'
                      '<p style="font-size:58px;color:#d5ddeb;margin-top:40px;line-height:1.25">Hiring a sales rep.<br>Expanding into new locations.</p></div>', V('r26_res'), HB('634b74ef'), dim=0.0))
    P.append(speak_at('w26-x1', 'hexp', None, EXP_END, 'Stuart, GasWorx', cls, bg, box=box, top_label=top, words=('i very much want', 'east')))
    P.append(speak_at('w26-x2', 'hexp', EXP_B, None, 'Stuart, GasWorx', cls, bg, box=box, top_label=top, cap_shift=0.88, words=('looking for another', 'team')))
    P.append(vo_broll('w26-o', cls, panel("And this isn't<br>a one-off.", 760, 120, 'Inter'), V('q26_oneoff'), HB('453a8eaf'), dim=0.0, pad=0.5))
    P.append(vo_broll('w26-t', cls, panel('Typical results<br>for our installers.', 1400, 90, 'Inter'), V('r26_typ'), HB('80a5dd8d'), dim=0.0, pad=1.2))
    P.append(vo_broll('w26-b', cls, panel('Ads. Calls.<br><span style="color:#3ddc84">Booked surveys.</span>', 1400, 100, 'Inter'), V('q26_end'), HB('b3132835'), dim=0.0, pad=0.2))
    P.append(card('w26-e', png('w26-e', cls, '<div class="nav"><span class="pl">For UK heat pump &amp; solar installers</span><h1>Stack out<br>your <b>2027</b>.</h1></div>' + cta()), HOLD, None))
    return join('26 GasWorx story v6', P, track=M / 'm26_warm.mp3')

# ---------------- 11 reel ----------------
def v11():
    f = dict(SC['11']); g = dict(S5['11']); P = []
    f.update({'f4': "If you don't call new enquiries within minutes, you've lost them.",   # Charlotte's wording, 23 Nov
              'f5': "Then you need to follow up, so they're there when you show up.",
              'f6': 'Your sales process must close over 30% to make it worth your while.',
              'f8': 'So your instinct is to drop your price.'})
    g.update({'g2': 'We run the right ads in your area.', 'g3': 'We call every enquiry within 5 minutes.',
              'g4': 'We follow up and filter out the freebie hunters.', 'g5': 'So only eager, price-qualified homeowners enter your diary.',
              'g6': 'We confirm all decision makers will be there on the day.', 'g7': 'We guarantee 12+ price-qualified surveys'})
    probs = [('f1', AI('door')), ('f2', AI('knock')), ('f3', AI('justlooking')), ('f4', AI('office')), ('f5', AI('calllog')),
             ('f6', AI('van')), ('f7', None), ('f8', None), ('f9', None), ('f10', None)]       # "What if" stays on black to lead them in
    ours = [('g1', HB('634b74ef')), ('g2', ADS_MONTAGE()), ('g3', HB('0245a3e3')), ('g4', HB('10f1e96c')), ('g5', HB('b3132835')), ('g6', HB('6584b7b0')), ('g7', HB('80a5dd8d'))]
    cols = {'f7': '#ffd43b', 'f9': '#ff3b30', 'f10': '#3ddc84'}
    def frame(i, txt, br, secs, col='#fff', label='', extra='', ss=0.0, top=620):
        txt = re.sub(r'(?i)(price-qualified) ', r'\1&nbsp;', txt).replace('-', '&#8209;')   # never split at the hyphen, never alone on a line
        inner = (f'<div style="position:absolute;left:34px;right:34px;top:{top}px;padding:36px 30px;background:rgba(8,10,14,.93);border-radius:28px;font-family:Anton,Impact,sans-serif;'
                 f'font-size:{78 if "homeowners" in txt.lower() else 88}px;line-height:1.05;color:{col};text-transform:uppercase;text-wrap:balance">{txt}</div>'
                 + (f'<div style="position:absolute;left:50px;top:{top - 80}px;font-family:Inter;font-weight:900;font-size:38px;letter-spacing:.12em;color:#3ddc84;background:rgba(8,10,14,.8);padding:8px 16px;border-radius:10px">{label}</div>' if label else '') + extra)
        if br: return over_broll(f'w11-{i}', br, secs, over=png(f'w11-{i}', 'bd', inner, transparent=True), dim=0.12, ss=ss)
        return card(f'w11-{i}', png(f'w11-{i}', 'bd', inner), secs)
    for i, (k, br) in enumerate(probs):
        P.append(frame(i, f[k], br, 3.7, cols.get(k, '#fff'), 'HEAT PUMP &amp; SOLAR INSTALLERS' if i == 0 else '', top=1300 if br else 620))
    for j, (k, br) in enumerate(ours):
        P.append(frame(10 + j, g[k], br, 3.2, '#3ddc84' if j == 0 else '#fff', 'INSTALLRHUB', ss=3.0 if k == 'g1' else 0.0, top=1420 if k == 'g1' else (980 if k == 'g7' else 1300),   # g7 covers the clip's own Step 4 caption

                       extra=stamp2(['EVERY SINGLE MONTH'], 1440, -3, '#ffd43b', 92) if k == 'g7' else ''))   # g1: the diary filling, not the form
    P.append(over_broll('w11-sp', HB('27b8ca2a'), 3.4, dim=0.0))   # Trusted by 150+ installers, before the CTA
    P.append(frame(17, 'Ready to take this seriously<br>and 10x your 2027?', HB('3f83c11e'), 4.6, '#ffd43b', '',
                   '<div class="vbtn" style="background:#ffd43b;color:#111;font-family:Inter;font-size:52px">Book your free strategy&nbsp;call&nbsp;→</div>'))
    lst = W / 'w11.txt'; lst.write_text(''.join(f"file '{p}'\n" for p in P)); raw = W / 'w11_raw.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(lst), '-an', '-c:v', 'libx264', '-crf', '19', '-pix_fmt', 'yuv420p', str(raw)], check=True)
    T = dur(raw); out = D / 'out' / '11 Race to the bottom reel v6.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(raw), '-i', str(M / 'm11_impact.mp3'), '-filter_complex',
                    f'[1:a]atrim=0:{T:.2f},loudnorm=I=-14:TP=-1.5,afade=t=out:st={T-2:.2f}:d=2[a]', '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', f'{T:.2f}', str(out)], check=True)
    return out

ALL = {1: v1, 13: v13, 23: v23, 26: v26, 11: v11}
if __name__ == '__main__':
    for k in (map(int, sys.argv[1:]) if len(sys.argv) > 1 else ALL):
        print('video', k, flush=True); print(ALL[k](), flush=True)
    print('OVERFLOWS', [o for o in OVERFLOWS if 'tape' not in str(o)])
    print('ORPHANS', vbuild.ORPHANS)
