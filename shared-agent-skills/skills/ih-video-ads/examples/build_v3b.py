# Video 3 round 2 (19 Nov): Brad's real 8:34 story with clean word-gap cuts, LJP + GasWorx proof, steps one at a time, Jack VO, high-energy bed.
# Usage: python3 build_v3b.py   -> out/v3b-834-to-845-jack.mp4
import subprocess, pathlib, wave, struct, math
from PIL import Image, ImageDraw
import build_videos as bv
from build_videos import D, B, png, dur, label, card, end_card, seg_vo

WEB = '/Users/charlotteharris/code/BLC/youtubevideos/Warm Homes Scheme _ 10x Your Installs with InstallrHub.mp4'
SOPH = '/Users/charlotteharris/code/BLC/videos-for-charlotte/webinar-masterclass-videos/clips/sophie_hire.mp4'
M12 = '/Users/charlotteharris/code/BLC/youtubevideos/reedit/src/MOF-VIDEO12.mp4'
MUSIC = '/Users/charlotteharris/code/BLC/videos-for-charlotte/new-angles-1114/music/d3_tech_cut.mp3'
VO = D / 'vo' / 'jack3'

def snap(src, t, lo, hi):
    """Quietest 10ms point between t+lo and t+hi in the source audio: cut there so no word gets clipped."""
    a = t + lo; tmp = B / 'snap.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-i', src, '-t', f'{hi-lo:.3f}', '-ac', '1', '-ar', '16000', str(tmp)], check=True)
    w = wave.open(str(tmp)); n = w.getnframes(); s = struct.unpack(f'<{n}h', w.readframes(n)); f = 160
    rms = [math.sqrt(sum(x*x for x in s[i:i+f]) / f) for i in range(0, n - f, f)]
    k = min(range(len(rms)), key=lambda i: rms[i]); return a + k * 0.01 + 0.005

def cut(name, src, first_word, next_word, lo=(-0.3, 0.04), hi=(-0.35, 0.12)):
    """Cut from just before first_word to just before next_word, at the quietest points, with 15ms fades."""
    a = snap(src, first_word, *lo); b = snap(src, next_word, *hi); out = B / f'cut-{name}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-i', src, '-t', f'{b-a:.3f}', '-af', f'afade=t=in:d=0.015,afade=t=out:st={b-a-0.03:.3f}:d=0.03',
                    '-c:v', 'libx264', '-crf', '18', '-c:a', 'aac', '-ar', '48000', '-ac', '2', str(out)], check=True)
    print(name, f'{a:.2f}-{b:.2f}'); return out

MASK = B / 'circle.png'
im = Image.new('L', (480, 480), 0); ImageDraw.Draw(im).ellipse((0, 0, 479, 479), fill=255); im.save(MASK)

def clock(t, sub):
    return (f'<div style="position:absolute;left:0;right:0;top:130px;text-align:center"><div class="pill">FOR HEAT PUMP &amp; SOLAR INSTALLERS</div></div>'
            f'<div style="position:absolute;left:0;right:0;top:250px;text-align:center"><div class="box"><div style="font-weight:900;font-size:150px;line-height:1;font-variant-numeric:tabular-nums" class="g">{t}</div>'
            f'<div style="font-weight:900;font-size:54px;margin-top:8px">{sub}</div></div></div>')

BRAD_TAG = '<div style="position:absolute;left:0;right:0;text-align:center;top:1765px"><div class="box" style="font-size:34px;font-weight:800;padding:10px 22px">Brad, InstallrHub</div></div>'

def seg_brad(i, clip, base, overlay_html):
    """Brad's own audio. Base = a Seedance shot (full frame) or 'slide' (his real slide from the same moment).
    His webcam sits in a circle bottom left, so viewers see him speaking."""
    d = dur(clip); ov = png(f'ov{i}', overlay_html + BRAD_TAG); out = B / f's{i}.mp4'
    cam = '[0:v]crop=170:170:1055:278,scale=480:480,setsar=1[c];[c][2:v]alphamerge[cc]'
    if base == 'slide':
        inp = ['-i', str(clip), '-loop', '1', '-i', str(ov), '-loop', '1', '-i', str(MASK)]
        bg = (f'color=c=0x0b1622:s=1080x1920:d={d:.3f}[n];[0:v]crop=880:470:40:145,scale=1080:577,setsar=1[sl];[n][sl]overlay=0:620[b0]')
    else:
        inp = ['-i', str(clip), '-loop', '1', '-i', str(ov), '-loop', '1', '-i', str(MASK), '-stream_loop', '-1', '-i', str(D / 'shots' / f'{base}.mp4')]
        bg = '[3:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1[b0]'
    fc = f'{cam};{bg};[b0][cc]overlay=300:1260[b1];[b1][1:v]overlay=0:0,fps=30,format=yuv420p[v]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', fc, '-map', '[v]', '-map', '0:a', '-t', f'{d:.3f}',
                    '-c:v', 'libx264', '-crf', '20', '-c:a', 'aac', '-ar', '48000', '-ac', '2', str(out)], check=True)
    return out

def seg_real(i, clip, overlay_html):
    """Client clip filling the frame (portrait) or on navy (landscape) with its own audio."""
    tmp = D / 'clips' / f'{i}.mp4'; tmp.write_bytes(pathlib.Path(clip).read_bytes())
    try: return bv.seg_clip(i, i, overlay_html)
    finally: tmp.unlink()

SIMPLE = ['Never rely on referrals again', 'Win the customer', 'The 3 things costing you sales', 'Use the Warm Homes Loan to close']
def step_card(n):
    rows = ''
    for k, t in enumerate(SIMPLE):
        if k >= n: break
        on = k == n - 1
        rows += (f'<div style="display:flex;gap:26px;align-items:center;border-radius:20px;padding:28px 30px;margin-top:26px;'
                 f'background:{"#4ee08a" if on else "rgba(255,255,255,.07)"};color:{"#0b0f0d" if on else "rgba(255,255,255,.55)"}">'
                 f'<div style="flex:none;font-weight:900;font-size:40px;letter-spacing:.06em">STEP {k+1}</div><div style="font-size:50px;font-weight:900;line-height:1.1">{t}</div></div>')
    return card(f'<div style="position:absolute;top:300px;left:60px;right:60px"><div class="pill">REVEALED LIVE</div>'
                f'<div style="font-weight:900;font-size:76px;line-height:1.05;margin-top:24px">Our <span class="g">4-step booking system</span></div>{rows}</div>')

def system_card():
    return card('<div style="position:absolute;top:470px;left:60px;right:60px;text-align:center"><div class="pill">REVEALED LIVE</div>'
                '<div style="font-weight:900;font-size:96px;line-height:1.02;margin-top:34px">Steal our <span class="g">4-step booking system</span></div>'
                '<div style="font-weight:900;font-size:64px;margin-top:50px"><span class="g">2,000+</span> price-qualified surveys booked this year</div></div>')

def assemble(name, segs):
    lst = B / f'{name}.txt'; lst.write_text(''.join(f"file '{s}'\n" for s in segs))
    raw = B / f'{name}-raw.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(lst), '-c', 'copy', str(raw)], check=True)
    T = dur(raw); fin = D / 'out' / f'{name}.mp4'
    fc = (f'[1:a]aloop=loop=-1:size=2e9,atrim=0:{T:.2f},volume=0.6,afade=t=out:st={T-1.5:.2f}:d=1.5[m];'
          '[0:a]asplit=2[vo][sc];[m][sc]sidechaincompress=threshold=0.03:ratio=5:attack=15:release=250[md];[vo][md]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(raw), '-i', MUSIC, '-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', str(fin)], check=True)
    print(name, f'{T:.1f}s ->', fin)

if __name__ == '__main__':
    import sys; A = 'a' in sys.argv[1:]   # 'a' = the earlier 65s version (Charlotte happy with it 19 Nov): old reveal wording, no surge line
    n = 'v3a-834-to-845-jack' if A else 'v3b-834-to-845-jack'; s = []
    # Brad, word-gap cuts (word start times from whisper; the next word's start marks the end)
    b1 = cut('b1', WEB, 2017.14, 2020.63)   # "on Tuesday morning at 8:34 Barry filled in the form"
    b2 = cut('b2', WEB, 2024.26, 2027.35)   # "61 seconds later our booking team was on the phone to him"
    b3 = cut('b3', WEB, 2040.16, 2043.94)   # "and then by 8:45 that was a survey in LJP's diary"
    b4 = cut('b4', WEB, 2366.34, 2371.89)   # "ultimately within a couple of days of the survey it was all signed off for a 14 grand heat pump install"
    k = cut('k', SOPH, 0.24, 5.00, lo=(-0.24, 0.04))   # Sophie, LJP: "business is good, but engineer-wise, we probably need to employ a few more now"
    g = cut('g', M12, 0.05, 5.38, lo=(-0.05, 0.03), hi=(-0.28, -0.04))    # GasWorx: "It's nice to look at my schedule now..."
    s.append(seg_brad(f'{n}-1', b1, 'homeowner-man', clock('8:34', 'Barry fills in the form')))
    s.append(seg_brad(f'{n}-2', b2, 'slide', clock('8:35', 'Our booking team calls')))
    s.append(seg_brad(f'{n}-3', b3, 'slide', clock('8:45', 'Survey booked')))
    s.append(seg_brad(f'{n}-4', b4, 'slide', clock('£14,188', 'LJP heat pump install, signed')))
    s.append(seg_real(f'{n}-5', k, label('LJP: so busy they need <span class="g">more engineers</span>', top=240)))
    s.append(seg_real(f'{n}-6', g, '<div style="position:absolute;left:0;right:0;top:290px;height:230px;background:#0b1622"></div>' + label('GasWorx: surveys <span class="g">every week</span>', top=330)))
    if A:
        s.append(seg_vo(f'{n}-7', None, VO / '20-thats-our-system.mp3', system_card(), pad=0.2))
        for i in range(4):
            s.append(seg_vo(f'{n}-{8+i}', None, VO / f'2{i+1}-step{i+1}.mp3', step_card(i + 1), pad=0.2))
        s.append(seg_vo(f'{n}-12', None, D / 'vo' / 'jack' / '06-cta.mp3', end_card(), pad=1.2))
        assemble(n, s); sys.exit()
    s.append(seg_vo(f'{n}-7', None, VO / '20d-revealing-all-live.mp3', system_card(), pad=0.15))
    # "And we're going to tell you how to: one, ...", straight into the steps, one card each
    for i, f in enumerate(['30-tell-you-how-1', '31-two', '32-three-trim', '33-four']):
        s.append(seg_vo(f'{n}-{8+i}', None, VO / f'{f}.mp3', step_card(i + 1), pad=0.15))
    s.append(seg_vo(f'{n}-11b', 'team-vans', VO / '26-whl-cash-in.mp3', label('Warm Homes Loan applications are <span class="g">already surging</span>', pill=True, top=200), pad=0.2))
    s.append(seg_vo(f'{n}-12', None, D / 'vo' / 'jack' / '06-cta.mp3', end_card(), pad=1.2))
    assemble(n, s)
