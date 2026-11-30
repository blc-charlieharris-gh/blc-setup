# Rough cuts of the surveys-angle webinar videos (1080x1920). Usage: python3 build_videos.py <video> <voice>
import sys, json, subprocess, pathlib, html, base64
from playwright.sync_api import sync_playwright
D = pathlib.Path(__file__).parent; B = D / 'build'; B.mkdir(exist_ok=True)
FONT = '/Users/charlotteharris/code/BLC/videos-for-charlotte/webinar-surveys-statics/assets/inter-latin.woff2'
LOGO = '/Users/charlotteharris/code/BLC/videos-for-charlotte/webinar-surveys-statics/assets/installrhub-logo-white.svg'
FIN = '/Users/charlotteharris/code/BLC/videos-for-charlotte/webinar-surveys-statics/assets/logo-finmatch-white.svg'
MUSIC = '/Users/charlotteharris/code/BLC/videos-for-charlotte/new-angles-1114/rebuild/music/1-indie-pop.mp3'
STEPS = ["How to never rely on referrals again, and keep a constant pipeline", "The one thing that will make or break whether you win the customer",
         "I guarantee you're not doing this, and it's costing you sales", "How to use the Warm Homes Loan to crush the biggest objection and cash in on 2027"]
def _d(path, mime): return f'data:{mime};base64,' + base64.b64encode(open(path,'rb').read()).decode()
LOGO_D = _d(LOGO, 'image/svg+xml'); FIN_D = _d(FIN, 'image/svg+xml'); FONT_D = _d(FONT, 'font/woff2')
CSS = f"""<style>@font-face{{font-family:Inter;src:url({FONT_D});font-weight:100 900}}*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:transparent;font-family:Inter,Arial,sans-serif;color:#fff}}
.g{{color:#4ee08a}}.pill{{display:inline-block;background:#4ee08a;color:#0b0f0d;font-weight:900;font-size:30px;letter-spacing:.08em;padding:12px 24px;border-radius:999px}}
.lab{{position:absolute;left:60px;right:60px;top:190px;text-align:center}}.big{{font-weight:900;font-size:76px;line-height:1.05;text-shadow:0 4px 24px rgba(0,0,0,.85)}}
.box{{display:inline-block;background:rgba(11,15,13,.82);padding:18px 30px;border-radius:16px}}
.stamp{{position:absolute;left:0;right:0;top:820px;text-align:center}}.stamp span{{display:inline-block;font-weight:900;font-size:120px;padding:10px 40px;border:12px solid;border-radius:20px;transform:rotate(-8deg);background:rgba(0,0,0,.35)}}
.navy{{position:absolute;inset:0;background:radial-gradient(circle at 50% 30%,#13314a,#0b1622 70%)}}</style>"""

def png(name, body, opaque=False):
    # Every on-screen card goes through vidkit.card: it renders the PNG and stops the build on an
    # orphan word or a split green phrase (skill rule, 23 Nov).
    import vidkit  # sys.path.insert(0, '<ih-video-ads skill folder>') at the top of your build
    return vidkit.card(CSS + '<body>' + body + '</body>', B / f'{name}.png', opaque=opaque)

def dur(f):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(f)]).decode())

def label(text, pill=False, top=190):
    return (f'<div class="lab" style="top:{top}px">' + ('<div class="pill">FOR HEAT PUMP &amp; SOLAR INSTALLERS</div><br><br>' if pill else '') +
            f'<div class="box big">{text}</div></div>')

def stamp(text, col):
    return f'<div class="stamp"><span style="color:{col};border-color:{col}">{text}</span></div>'

def seg_clip(i, clip, overlay_html):
    """A real clip (portrait fills the frame; landscape sits on navy) with an overlay."""
    src = D / 'clips' / f'{clip}.mp4'; d = dur(src); ov = png(f'ov{i}', overlay_html)
    w = int(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=width', '-of', 'csv=p=0', str(src)]).decode())
    if w < 1000:
        vf = '[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1[v0];[v0][1:v]overlay=0:0'
    else:
        vf = ('[0:v]scale=1080:608,setsar=1[fg];color=c=0x0b1622:s=1080x1920:d=%f[bg];[bg][fg]overlay=0:656[v0];[v0][1:v]overlay=0:0' % d)
    out = B / f's{i}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(src), '-loop', '1', '-i', str(ov), '-filter_complex', vf + ',fps=30,format=yuv420p[v]',
                    '-map', '[v]', '-map', '0:a', '-t', f'{d:.3f}', '-c:v', 'libx264', '-crf', '20', '-c:a', 'aac', '-ar', '48000', '-ac', '2', str(out)], check=True)
    return out

def seg_vo(i, visual, vo, overlay_html, pad=0.35, audio_from=None):
    """A Seedance shot or a full card under a voiceover (or under a clip's audio when audio_from is given)."""
    a = vo if audio_from is None else D / 'clips' / f'{audio_from}.mp4'
    d = dur(a) + pad; ov = png(f'ov{i}', overlay_html, opaque=visual is None); out = B / f's{i}.mp4'
    if visual is None:
        inp = ['-loop', '1', '-i', str(ov)]; vf = '[0:v]scale=1080:1920,setsar=1'
    else:
        inp = ['-stream_loop', '-1', '-i', str(D / 'shots' / f'{visual}.mp4'), '-loop', '1', '-i', str(ov)]
        vf = '[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,eq=saturation=0.92[v0];[v0][1:v]overlay=0:0'
    ai = inp.count('-i')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-i', str(a), '-filter_complex', vf + f',fps=30,format=yuv420p[v];[{ai}:a]apad=pad_dur={pad},aresample=48000,aformat=channel_layouts=stereo[a]',
                    '-map', '[v]', '-map', '[a]', '-t', f'{d:.3f}', '-c:v', 'libx264', '-crf', '20', '-c:a', 'aac', str(out)], check=True)
    return out

def card(body):
    return '<div class="navy"></div>' + f'<div style="position:absolute;top:120px;left:0;right:0;text-align:center"><img src="{LOGO_D}" style="height:64px"></div>' + body

def steps_card(steps=None, show=4):
    steps = steps or STEPS
    items = ''.join(f'<div style="display:flex;gap:22px;align-items:flex-start;background:rgba(255,255,255,.07);border:2px solid rgba(78,224,138,.45);border-radius:18px;padding:24px 28px;margin-top:24px"><div style="flex:none;width:64px;height:64px;border-radius:50%;background:#4ee08a;color:#0b0f0d;font-weight:900;font-size:36px;display:grid;place-items:center">{n+1}</div><div style="font-size:38px;font-weight:800;line-height:1.2">{html.escape(t)}</div></div>' for n, t in enumerate(steps[:show]))
    return card(f'<div style="position:absolute;top:300px;left:70px;right:70px"><div class="pill">REVEALED LIVE</div><div style="font-weight:900;font-size:72px;line-height:1.05;margin-top:24px">Steal our <span class="g">4-step booking system</span></div>{items}</div>')

def end_card():
    return card(f'''<div style="position:absolute;top:420px;left:70px;right:70px;text-align:center"><div class="pill">FOR HEAT PUMP &amp; SOLAR INSTALLERS</div>
<div style="font-weight:900;font-size:96px;line-height:1.02;margin-top:40px">Free live<br><span class="g">webinar</span></div>
<div style="font-size:52px;font-weight:800;margin-top:40px">Wednesday 25 November<br>6:00 PM</div>
<div style="display:inline-block;background:#fbbf24;color:#0b0f0d;font-weight:900;font-size:50px;padding:30px 54px;border-radius:18px;margin-top:60px">SAVE YOUR FREE SEAT &rarr;</div>
<div style="margin-top:80px;font-size:30px;opacity:.85;display:flex;align-items:center;justify-content:center;gap:16px">In partnership with <img src="{FIN_D}" style="height:46px"></div></div>''')

def stats_card(lines):
    rows = ''.join(f'<div style="background:rgba(255,255,255,.07);border-radius:18px;padding:26px 30px;margin-top:22px;font-size:46px;font-weight:800">{l}</div>' for l in lines)
    return card(f'<div style="position:absolute;top:360px;left:70px;right:70px">{rows}</div>')

def assemble(name, segs):
    lst = B / f'{name}.txt'; lst.write_text(''.join(f"file '{s}'\n" for s in segs))
    raw = B / f'{name}-raw.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(lst), '-c', 'copy', str(raw)], check=True)
    T = dur(raw); out = D / 'out'; out.mkdir(exist_ok=True); fin = out / f'{name}.mp4'
    fc = (f'[1:a]aloop=loop=-1:size=2e9,atrim=0:{T:.2f},volume=0.35,afade=t=out:st={T-1.5:.2f}:d=1.5[m];'
          '[0:a]asplit=2[vo][sc];[m][sc]sidechaincompress=threshold=0.02:ratio=10:attack=20:release=300[md];[vo][md]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(raw), '-i', MUSIC, '-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', str(fin)], check=True)
    print(name, f'{T:.1f}s ->', fin)

def v2(voice):
    V = D / 'vo' / voice; RED, GRN = '#ff5a5a', '#4ee08a'; n = 'v2-behind-the-curtain-' + voice; s = []
    s.append(seg_clip(f'{n}-1', 'A', label('Steal our <span class="g">4-step booking system</span>', pill=True)))
    s.append(seg_clip(f'{n}-2', 'B', label('A real enquiry')))
    s.append(seg_clip(f'{n}-3', 'C', label('Low intent')))
    s.append(seg_clip(f'{n}-4', 'C2', stamp('NOT BOOKED', RED)))
    s.append(seg_clip(f'{n}-5', 'D', label('High intent')))
    s.append(seg_clip(f'{n}-6', 'D2', stamp('BOOKED', GRN)))
    s.append(seg_clip(f'{n}-7', 'D3', label('Protect your <span class="g">survey slots</span>')))
    s.append(seg_clip(f'{n}-8', 'E', label('<span class="g">Ready to quote</span> appointments')))
    s.append(seg_clip(f'{n}-9', 'I', '<div style="position:absolute;left:0;right:0;top:290px;height:230px;background:#0b1622"></div>' + label('GasWorx: <span class="g">averaging 8 a week</span>', top=330)))
    s.append(seg_vo(f'{n}-10', None, V / '07-see-system-live.mp3', steps_card()))
    s.append(seg_vo(f'{n}-11', 'phone-van', V / '08-whl-get-ready.mp3', label('Warm Homes Loan applications are <span class="g">already surging</span>', top=260)))
    s.append(seg_vo(f'{n}-12', None, V / '06-cta.mp3', end_card(), pad=1.2))
    assemble(n, s)

def v3(voice):
    V = D / 'vo' / voice; n = 'v3-834-to-845-' + voice; s = []
    clock = lambda t, sub: f'<div class="pill" style="position:absolute;left:60px;top:150px">FOR HEAT PUMP &amp; SOLAR INSTALLERS</div><div style="position:absolute;left:0;right:0;top:330px;text-align:center"><div class="box"><div style="font-weight:900;font-size:150px;font-variant-numeric:tabular-nums" class="g">{t}</div><div style="font-weight:900;font-size:54px">{sub}</div></div></div>'
    s.append(seg_vo(f'{n}-1', 'homeowner-form', None, clock('8:34', 'Form submitted'), pad=0.1, audio_from='F1'))
    s.append(seg_vo(f'{n}-2', 'phone-van', None, clock('8:35', '61 seconds later: call started'), pad=0.1, audio_from='F2'))
    s.append(seg_clip(f'{n}-3', 'F3', clock('8:45', 'Survey booked')))
    s.append(seg_vo(f'{n}-4', 'surveyor-door', None, label('A consistent <span class="g">survey diary</span>', top=260), pad=0.1, audio_from='I'))
    s.append(seg_vo(f'{n}-5', None, V / '09-that-process.mp3', stats_card(['<span class="g">2,000+</span> price-qualified surveys booked this year', 'GasWorx: averaging <span class="g">8 a week</span>', 'NIBE: <span class="g">14+ a week</span>', 'LJP: <span class="g">6+ a week</span>'])))
    s.append(seg_vo(f'{n}-6', None, V / '10-see-revealed.mp3', steps_card()))
    s.append(seg_vo(f'{n}-7', 'team-vans', V / '08-whl-get-ready.mp3', label('Warm Homes Loan applications are <span class="g">already surging</span>', top=260)))
    s.append(seg_vo(f'{n}-8', None, V / '06-cta.mp3', end_card(), pad=1.2))
    assemble(n, s)

V1STEPS = ["How to make sure you never have to rely on a referral again", "The one thing you're not doing that's losing you surveys to competitors",
           "The one thing that will make or break whether you win the customer", "How to use the Warm Homes Loan to crush the biggest objection"]
def v1(voice):
    V = D / 'vo' / voice; n = 'v1-fully-booked-' + voice; s = []
    cover = '<div style="position:absolute;left:0;right:0;top:290px;height:230px;background:#0b1622"></div>'
    s.append(seg_clip(f'{n}-1', 'K', label('LJP: so busy they need <span class="g">more engineers</span>', pill=True)))
    s.append(seg_clip(f'{n}-2', 'G', label('GasWorx, before: <span class="g">no consistent surveys</span>', top=300)))
    s.append(seg_clip(f'{n}-3', 'I', cover + label('GasWorx now: <span class="g">every week</span>', top=330)))
    s.append(seg_clip(f'{n}-4', 'H', label('More leads. <span class="g">More appointments.</span>', top=300)))
    s.append(seg_clip(f'{n}-5', 'L', label('Harvard Renewables')))
    s.append(seg_clip(f'{n}-6', 'M', label('<span class="g">Price-qualified</span> enquiries')))
    s.append(seg_vo(f'{n}-7', None, V / '01-2000-booked.mp3', stats_card(['<span class="g">2,000+</span> price-qualified surveys booked this year', 'GasWorx: averaging <span class="g">8 a week</span>', 'NIBE: <span class="g">14+ a week</span>', 'LJP: <span class="g">6+ a week</span>'])))
    s.append(seg_vo(f'{n}-8', None, V / '02-revealing-step1.mp3', steps_card(V1STEPS, 1), pad=0.15))
    s.append(seg_vo(f'{n}-9', None, V / '03-step2.mp3', steps_card(V1STEPS, 2), pad=0.15))
    s.append(seg_vo(f'{n}-10', None, V / '04-step3-4.mp3', steps_card(V1STEPS, 4)))
    s.append(seg_vo(f'{n}-11', 'phone-van', V / '05-whl-2027.mp3', label('The <span class="g">2027</span> opportunity', top=260)))
    s.append(seg_vo(f'{n}-12', None, V / '06-cta.mp3', end_card(), pad=1.2))
    assemble(n, s)

if __name__ == '__main__':
    {'v1': v1, 'v2': v2, 'v3': v3}[sys.argv[1]](sys.argv[2])
