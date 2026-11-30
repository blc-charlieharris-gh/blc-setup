# Surveys video 2 (19 Nov): "Fully booked vs hoping for a referral". Charlotte's script, Jack VO over real footage,
# plain spoken-word captions instead of title cards. Usage: python3 build_v4.py -> out/v4-fully-booked-or-hoping-jack.mp4
import subprocess, pathlib
import build_v3b as v
from build_videos import D, B, png, dur, end_card, seg_vo

VC = '/Users/charlotteharris/code/BLC/videos-for-charlotte'
SH = {k: f'{VC}/webinar-surveys-videos/shots/{k}.mp4' for k in ['phone-van', 'surveyor-door', 'team-vans', 'homeowner-man']}
SH.update({k: f'{VC}/webinar-nationals-1119/video/s_{k}.mp4' for k in ['laptop', 'vans', 'garden', 'drone', 'waiting']})
SH['homeowner-form'] = f'{VC}/webinar-surveys-videos/shots/homeowner-form.mp4'
SH['grid'] = f'{VC}/new-angles-1114/yt/broll/installer-grid.mp4'
J4, J3 = D / 'vo' / 'jack4', D / 'vo' / 'jack3'

def cap(text, name=None):
    """Plain caption, lower third, like spoken subtitles. Optional small name tag for real people."""
    c = (f'<div style="position:absolute;left:70px;right:70px;top:1330px;text-align:center;font-weight:900;font-size:66px;line-height:1.12;'
         f'text-shadow:0 0 6px #000,0 3px 18px rgba(0,0,0,.9),0 0 2px #000">{text}</div>') if text else ''
    if name:
        c += f'<div style="position:absolute;left:60px;top:1700px;font-weight:800;font-size:36px;text-shadow:0 0 6px #000,0 2px 12px #000">{name}</div>'
    return c

def part(i, src, d, html, ss=0.0, layout='fill'):
    """d seconds of footage (muted) with an overlay. layout 'fill' crops to 9:16; 'web' puts Brad's 16:9 webinar on navy."""
    ov = png(f'ov{i}', html); out = B / f'p{i}.mp4'
    if layout == 'web':
        vf = f'color=c=0x0b1622:s=1080x1920:d={d:.3f}[n];[0:v]scale=1080:608,setsar=1[w];[n][w]overlay=0:560[b]'
    else:
        vf = '[0:v]tpad=stop_mode=clone:stop_duration=10,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1[b]'
    loop = []   # never loop or restart a shot; tpad holds the last frame if a line runs a touch long
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *loop, '-ss', f'{ss:.3f}', '-i', src, '-loop', '1', '-i', str(ov), '-filter_complex', vf + ';[b][1:v]overlay=0:0,fps=30,format=yuv420p[v]',
                    '-map', '[v]', '-t', f'{d:.3f}', '-an', '-c:v', 'libx264', '-crf', '20', str(out)], check=True)
    return out

def seg_multi(i, audio, parts, pad=0.15, a0=0.0, a1=None):
    """One voice take (from a0 to a1) over several shots. parts = [(src, end_time_in_take, caption_html, ss, layout)]."""
    a1 = a1 or dur(audio); total = a1 - a0 + pad; t = a0; vids = []
    for k, (src, end, html, ss, layout) in enumerate(parts):
        end = min(end, a1); d = (end - t) + (pad if k == len(parts) - 1 else 0)
        vids.append(part(f'{i}-{k}', src, d, html, ss, layout)); t = end
    lst = B / f'm{i}.txt'; lst.write_text(''.join(f"file '{x}'\n" for x in vids)); vv = B / f'm{i}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(lst), '-c', 'copy', str(vv)], check=True)
    out = B / f's{i}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(vv), '-ss', f'{a0:.3f}', '-t', f'{a1-a0:.3f}', '-i', str(audio),
                    '-filter_complex', f'[1:a]apad=pad_dur={pad},aresample=48000,aformat=channel_layouts=stereo[a]', '-map', '0:v', '-map', '[a]',
                    '-t', f'{total:.3f}', '-c:v', 'copy', '-c:a', 'aac', str(out)], check=True)
    return out

def seg_person(i, clip, name, crop):
    """A real client clip, zoomed to fill the frame (crop = w:h:x:y on the 720x1280 source), their own voice, a small name tag."""
    ov = png(f'ov{i}', cap(None, name)); out = B / f's{i}.mp4'; d = dur(clip)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(clip), '-loop', '1', '-i', str(ov), '-filter_complex',
                    f'[0:v]crop={crop},scale=1080:1920,setsar=1[b];[b][1:v]overlay=0:0,fps=30,format=yuv420p[v]', '-map', '[v]', '-map', '0:a',
                    '-t', f'{d:.3f}', '-c:v', 'libx264', '-crf', '20', '-c:a', 'aac', '-ar', '48000', '-ac', '2', str(out)], check=True)
    return out

if __name__ == '__main__':
    n = 'v4-fully-booked-or-hoping-jack'; s = []; F = 'fill'
    s.append(seg_multi(f'{n}-1', J4 / 'h1-ever-wondered.mp3', [
        (SH['surveyor-door'], 2.6, cap('Ever wondered why some installers are <span class="g">fully booked</span>'), 0, F),
        (SH['phone-van'], 99, cap('while others go week to week, <span class="g">hoping for a referral?</span>'), 0, F)]))
    s.append(seg_multi(f'{n}-2', J4 / 'h2-not-cheapest.mp3', [
        (SH['laptop'], 1.9, cap('It’s not because they’re the cheapest.'), 0, F),
        (SH['vans'], 2.95, cap('Or the biggest.'), 0, F),
        (SH['team-vans'], 99, cap('Or even the best at what they do.'), 0, F)]))
    s.append(seg_multi(f'{n}-3', J4 / 'h3-very-simple.mp3', [
        (SH['homeowner-man'], 4.2, cap('It’s actually very simple. The installers who book more <span class="g">price-qualified surveys</span>'), 0, F),
        (v.WEB, 99, cap('follow a simple survey booking system.'), 2016.0, 'web')], a1=6.55))   # Brad's real "enquiry to booked survey" slide
    g = v.cut('g', v.M12, 0.05, 5.38, lo=(-0.05, 0.03), hi=(-0.28, -0.04))
    k = v.cut('k', v.SOPH, 0.24, 5.00, lo=(-0.24, 0.04))
    s.append(seg_person(f'{n}-4', g, 'Stuart, GasWorx', '495:880:112:400'))   # crop drops the old '4-5 pre-booked' caption
    s.append(seg_person(f'{n}-5', k, 'Sophie, LJP Plumbing &amp; Heating', '495:880:112:200'))   # crop drops the letterbox bars
    s.append(seg_multi(f'{n}-6', J4 / 'h3-very-simple.mp3', [
        (v.WEB, 99, cap('And we’re revealing that exact system, <span class="g">live.</span>'), 60.0, 'web')], a0=6.55))   # Brad's real webinar title slide
    # each step on its own shot, none used anywhere else in the video
    steps = [('30-tell-you-how-1', 1.8, (v.WEB, 400.0, 'web'), 'never rely on referrals again, and keep a constant pipeline'),
             ('31-two', 0.9, (SH['homeowner-form'], 0, F), 'the one thing that will make or break whether you win the customer'),
             ('32-three-trim', 0.9, (SH['waiting'], 0, F), 'the three things costing you sales'),
             ('33-four', 1.1, (SH['garden'], 0, F), 'use the Warm Homes Loan to crush the biggest objection')]
    for j, (f, t_num, (src, ss, lay), words) in enumerate(steps):
        lead = 'And we’re going to tell you how to:' if j == 0 else ''
        s.append(seg_multi(f'{n}-7{j}', J3 / f'{f}.mp3', [
            (src, t_num, cap(lead), ss, lay),
            (src, 99, cap(f'<span class="g">{j+1}.</span> {words[0].upper() + words[1:]}'), ss + t_num, lay)]))
    s.append(seg_multi(f'{n}-8', J3 / '26-whl-cash-in.mp3', [
        (SH['drone'], 2.75, cap('Warm Homes Loan applications are <span class="g">already surging</span>'), 0, F),
        (SH['grid'], 99, cap('We’ll show local installers how to <span class="g">cash in on 2027</span>'), 0, F)]))
    s.append(seg_vo(f'{n}-9', None, D / 'vo' / 'jack' / '06-cta.mp3', end_card(), pad=1.2))
    v.assemble(n, s)
