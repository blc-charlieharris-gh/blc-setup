"""IH creatives 21 Nov: video build kit. Cards and overlays are HTML (same CSS as the approved mock-ups)
rendered to 1080x1920 PNGs with headless Chrome; clips cut on word gaps with vidkit; music ducked."""
import subprocess, pathlib, json, sys, hashlib, os
sys.path.insert(0, '/Users/charlotteharris/.claude/skills/ih-video-ads'); import vidkit
D = pathlib.Path(__file__).parent; W = D / 'work'; W.mkdir(exist_ok=True)
CHROME = os.path.expanduser('~/Library/Caches/ms-playwright/chromium_headless_shell-1223/chrome-headless-shell-mac-arm64/chrome-headless-shell')  # headless shell: no Dock icon or windows
CSS = (D / 'style.css').read_text(); FONT = (D / 'font.html').read_text()
ASSET = '/Users/charlotteharris/code/BLC/docs/mockups/'
CLIPS = '/Users/charlotteharris/code/BLC/videos-for-charlotte/Client footage - all clips/'
MC = '/Users/charlotteharris/code/BLC/videos-for-charlotte/webinar-masterclass-videos/clips/'
MUSIC = '/Users/charlotteharris/code/BLC/videos-for-charlotte/new-angles-1114/music/d3_tech_cut.mp3'
dur = vidkit.dur

def png(name, cls, inner, transparent=False):
    """Render <div class="vf {cls}">inner</div> at full 1080x1920."""
    h = W / f'{name}.html'; out = W / f'{name}.png'
    bg = 'transparent' if transparent else '#000'
    h.write_text(f'<!doctype html><html><head><meta charset="utf-8"><base href="file://{ASSET}">{FONT}<style>{CSS}\n'
                 f'html,body{{margin:0;padding:0;background:{bg};overflow:hidden}} .vf{{transform:none!important;{"background:transparent!important;" if transparent else ""}}}</style></head>'
                 f'<body><div class="vf {cls}">{inner}</div></body></html>')
    import tempfile as _tf
    _prof = _tf.mkdtemp(prefix='chr', dir=str(W))
    args = [CHROME, '--disable-gpu', '--hide-scrollbars', f'--user-data-dir={_prof}', '--no-first-run', '--window-size=1080,1920', '--virtual-time-budget=5000',
            f'--screenshot={out}', f'file://{h}']
    if transparent: args.insert(4, '--default-background-color=00000000')
    for attempt in range(3):   # headless Chrome very occasionally exits non-zero: retry
        r = subprocess.run(args, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if r.returncode == 0 and out.exists(): break
    else: raise RuntimeError(f'Chrome could not render {name}')
    import shutil as _sh; _sh.rmtree(_prof, ignore_errors=True)
    overflow_check(h, name)
    orphan_check(h, name)
    return out

ORPHANS = []
def orphan_check(h, name):
    """Charlotte 23 Nov: no word alone on a line, no green phrase split, no split word (ih-static-ads check)."""
    r = subprocess.run(['/usr/bin/python3', os.path.expanduser('~/.claude/skills/ih-static-ads/check_orphans.py'), str(h), '--size', '1080x1920'],
                       capture_output=True, text=True)
    bad = [l.split(': ', 1)[-1] for l in r.stdout.splitlines() if ': ' in l and not l.rstrip().endswith(': ok')]
    if r.returncode not in (0, 1): bad = ['(orphan check did not run) ' + r.stderr[-200:]]
    if bad: ORPHANS.append((name, bad)); print('  ORPHAN', name, bad[:3], flush=True)

CHECK_JS = """<script>window.addEventListener('load',()=>setTimeout(()=>{const bad=[];document.querySelectorAll('.vf *').forEach(e=>{const r=e.getBoundingClientRect();
if(!r.width||!e.textContent.trim())return; if(r.right>1081||r.left<-1||r.bottom>1921||(e.scrollWidth>e.clientWidth+3&&e.clientWidth>0))
bad.push((e.className||e.tagName)+':'+e.textContent.trim().slice(0,40)+' ['+Math.round(r.left)+','+Math.round(r.right)+','+Math.round(r.bottom)+']');});
const p=document.createElement('pre');p.id='ovf';p.textContent=JSON.stringify(bad);document.body.appendChild(p);},800));</script>"""
OVERFLOWS = []
def overflow_check(h, name):
    t = h.read_text().replace('</body>', CHECK_JS + '</body>'); c = h.with_name(h.stem + '_chk.html'); c.write_text(t)
    dom = subprocess.run([CHROME, '--disable-gpu', '--window-size=1080,1920', '--virtual-time-budget=6000', '--dump-dom', f'file://{c}'],
                         capture_output=True, text=True).stdout
    import re, json as _j
    m = re.search(r'<pre id="ovf">(.*?)</pre>', dom, re.S)
    bad = _j.loads(m.group(1).replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>').replace('&quot;', '"')) if m else ['(check did not run)']
    if bad: OVERFLOWS.append((name, bad)); print('  OVERFLOW', name, bad[:3], flush=True)

ENC = ['-c:v', 'libx264', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-ar', '48000', '-ac', '2']

def card(name, image, seconds, audio=None, a0=0.0):
    """A still image for `seconds`, with an optional voice take (from a0) or silence."""
    out = W / f'{name}.mp4'
    ain = ['-ss', f'{a0:.3f}', '-i', str(audio)] if audio else ['-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo']
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-i', str(image), *ain, '-filter_complex',
                    '[0:v]scale=1080:1920,setsar=1,format=yuv420p[v];[1:a]apad,aresample=48000[a]', '-map', '[v]', '-map', '[a]',
                    '-t', f'{seconds:.3f}', *ENC, str(out)], check=True)
    return out

def clip(name, src, a, b, box=None, bg=None, over=None, crop=None, gray=False, audio=True):
    """Part of a real clip from a to b (seconds, already snapped), with its own sound.
    box=(x,y,w,h): place the clip in that box over `bg` (a PNG); else fill 9:16 (optional crop=w:h:x:y on the source).
    over: transparent PNG laid on top (captions, name tags, frames)."""
    out = W / f'{name}.mp4'; d = b - a
    ins = ['-ss', f'{a:.3f}', '-t', f'{d:.3f}', '-i', str(src)]
    f = '[0:v]' + (f'crop={crop},' if crop else '')
    if box:
        x, y, w, h = box
        f += f'scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},setsar=1' + (',hue=s=0,eq=contrast=1.2' if gray else '') + '[c];'
        ins += ['-loop', '1', '-i', str(bg)]
        f += f'[1:v]scale=1080:1920[bg];[bg][c]overlay={x}:{y}[v0];'; nxt = 2
    else:
        f += 'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1' + (',hue=s=0,eq=contrast=1.2' if gray else '') + '[v0];'; nxt = 1
    if over:
        ins += ['-loop', '1', '-i', str(over)]; f += f'[v0][{nxt}:v]overlay=0:0[v1];'; last = 'v1'
    else: last = 'v0'
    f += f'[{last}]fps=30,format=yuv420p[v]'
    if audio: f += f';[0:a]afade=t=in:d=0.02,afade=t=out:st={max(d-0.04,0):.3f}:d=0.04,aresample=48000,aformat=channel_layouts=stereo[a]'
    else: ins += ['-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo']; f += f';[{nxt + (1 if over else 0)}:a]anull[a]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', f, '-map', '[v]', '-map', '[a]', '-t', f'{d:.3f}', *ENC, str(out)], check=True)
    return out

def clipfit(name, src, a, b, box=(0, 0, 1080, 1920), bg=None, over=None, crop=None, gray=False, caps=None, mute_with=None, a_vo=0.0):
    """Whole frame of the clip, never cropped into a face: fitted inside `box` over a blurred, darkened copy of itself.
    Its own sound. bg: PNG behind the box (else black). over: transparent PNG on top."""
    out = W / f'{name}.mp4'; d = b - a; x, y, w, h = box
    ins = ['-ss', f'{a:.3f}', '-t', f'{d:.3f}', '-i', str(src)]
    g = ',hue=s=0,eq=contrast=0.88:brightness=0.07:gamma=1.15' if gray else ''
    f = '[0:v]' + (f'crop={crop},' if crop else '') + f'setsar=1{g},split[s1][s2];'
    f += f'[s1]scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},boxblur=24:2,eq=brightness=-0.08[bl];'
    f += f'[s2]scale={w}:{h}:force_original_aspect_ratio=decrease[fg];[bl][fg]overlay=(W-w)/2:(H-h)/2[c];'
    if bg: ins += ['-loop', '1', '-i', str(bg)]; f += '[1:v]scale=1080:1920[base];'; nxt = 2
    else: f += 'color=c=black:s=1080x1920:d=%.3f[base];' % d; nxt = 1
    f += f'[base][c]overlay={x}:{y}[v0];'
    last = 'v0'
    if over: ins += ['-loop', '1', '-i', str(over)]; f += f'[{last}][{nxt}:v]overlay=0:0[vo{nxt}];'; last = f'vo{nxt}'; nxt += 1
    for (cp, t0, t1) in (caps or []):
        ins += ['-loop', '1', '-i', str(cp)]; f += f"[{last}][{nxt}:v]overlay=0:0:enable='between(t,{t0:.3f},{t1:.3f})'[vo{nxt}];"; last = f'vo{nxt}'; nxt += 1
    f += f'[{last}]fps=30,format=yuv420p[v];'
    if mute_with:
        ins += ['-ss', f'{a_vo:.3f}', '-i', str(mute_with)]; f += f'[{nxt}:a]apad,aresample=48000,aformat=channel_layouts=stereo[a]'
    else:
        f += f'[0:a]afade=t=in:d=0.02,afade=t=out:st={max(d-0.04,0):.3f}:d=0.04,aresample=48000,aformat=channel_layouts=stereo[a]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', f, '-map', '[v]', '-map', '[a]', '-t', f'{d:.3f}', *ENC, str(out)], check=True)
    return out

def snapcut(src, first_word, next_word):
    """Snap a cut to the quiet gaps around whisper times; returns (a, b)."""
    return vidkit.snap(src, first_word, -0.3, 0.04), vidkit.snap(src, next_word, -0.35, 0.12)

def join(name, parts, music=True, bed=0.55, track=None, bed_db=-12):
    """Concat, level the speech to -15 LUFS, then lay the music well under it (bed_db below full scale) with a hard
    sidechain dip under every word (voice or clip), lifting a little in the gaps. Limiter at the end; no loudnorm on the mix."""
    lst = W / f'{name}.txt'; lst.write_text(''.join(f"file '{p}'\n" for p in parts))
    raw = W / f'{name}_raw.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(lst), *ENC, str(raw)], check=True)
    out = D / 'out' / f'{name}.mp4'
    if not music:
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(raw), '-af', 'loudnorm=I=-14:TP=-1.5', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', str(out)], check=True)
        return out
    T = dur(raw); vol = 10 ** (bed_db / 20)
    fc = (f'[0:a]loudnorm=I=-15:TP=-2:LRA=9,aresample=48000[sp];[sp]asplit=2[vo][sc];'
          f'[1:a]aloop=loop=-1:size=2e9,atrim=0:{T:.2f},loudnorm=I=-16,volume={vol:.4f},afade=t=out:st={T - 1.5:.2f}:d=1.5[m];'
          '[m][sc]sidechaincompress=threshold=0.01:ratio=12:attack=5:release=350:makeup=1[md];'
          '[vo][md]amix=inputs=2:normalize=0,alimiter=limit=0.89[a]')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(raw), '-i', str(track or MUSIC), '-filter_complex', fc,
                    '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', str(out)], check=True)
    return out

BR = '/Users/charlotteharris/code/BLC/videos-for-charlotte/webinar-25nov-for-hub/b-roll/'
# Hub product shots that carry captions from other ads ('Step 5 of 5', 'Step 3 of 5'): crop the top band off
BRCROP = {'7a0c144e': 'iw:ih*0.70:0:ih*0.30', '10f1e96c': 'iw:ih*0.70:0:ih*0.30'}
FILL = []   # per-video pool of spare B-roll: a line longer than its shot runs on into the next one instead of freezing
def _seg(src, seconds, ss, dim, crop, out):
    """One shot, 1080x1920. Cropped shots (burned captions removed) are fitted at full width over a blurred copy: never zoomed in."""
    if crop:
        vf = (f'crop={crop},setsar=1,split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=24:2,eq=brightness=-0.1[bl];'
              f'[b]scale=1080:1920:force_original_aspect_ratio=decrease[fg];[bl][fg]overlay=(W-w)/2:(H-h)/2,')
    else:
        vf = 'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,'
    vf = '[0:v]' + vf + f'tpad=stop_mode=clone:stop_duration=60,eq=brightness=-{dim},fps=30,format=yuv420p[v]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.3f}', '-i', str(src), '-filter_complex', vf, '-map', '[v]',
                    '-t', f'{seconds:.3f}', '-an', '-c:v', 'libx264', '-crf', '20', str(out)], check=True)
    return out

def broll_bg(src, seconds, ss=0.0, dim=0.0, crop=None):
    """Muted B-roll filling 1080x1920 for `seconds`. If the shot runs out, carries on into spare shots from FILL
    (each used once); only holds the last frame if the pool is empty. Never loops."""
    ss = max(0.0, min(ss, dur(src) - 1.0))   # never seek past the end of a short shot
    cropf = lambda p: crop if (crop and p == src) else BRCROP.get(next((k for k in BRCROP if k in str(p)), ''), None)
    parts = []; left = seconds; cur, cur_ss = src, ss
    while True:
        avail = dur(cur) - cur_ss
        take = left if (avail >= left - 0.25 or not FILL) else avail
        if take < left and left - take < 1.8: take = max(1.8, left - 1.8)   # never leave a sliver of the next shot
        o = W / f'br_{pathlib.Path(cur).stem}_{cur_ss:.1f}_{take:.2f}_{dim}_{bool(cropf(cur))}_fit.mp4'
        if not o.exists(): _seg(cur, take, cur_ss, dim, cropf(cur), o)
        parts.append(o); left -= take
        if left <= 0.01: break
        cur, cur_ss = FILL.pop(0), 0.0
    if len(parts) == 1: return parts[0]
    out = W / f'brc_{abs(hash(tuple(map(str, parts)))) % 10**10}.mp4'
    lst = W / (out.stem + '.txt'); lst.write_text(''.join(f"file '{x}'\n" for x in parts))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(lst), '-c', 'copy', str(out)], check=True)
    return out

def over_broll(name, broll, seconds, over=None, audio=None, a0=0.0, clipsrc=None, ca=0.0, cb=0.0, box=None, crop=None, ss=0.0, dim=0.0):
    """B-roll background (muted) + optional real clip in a box (its own sound) + optional PNG overlay + optional VO audio."""
    out = W / f'{name}.mp4'
    d = (cb - ca) if clipsrc else seconds
    bg = broll_bg(broll, d, ss, dim)
    ins = ['-i', str(bg)]; f = ''; cur = '0:v'; k = 1
    if clipsrc:
        x, y, w, h = box; ins += ['-ss', f'{ca:.3f}', '-t', f'{d:.3f}', '-i', str(clipsrc)]
        f += f'[{k}:v]' + (f'crop={crop},' if crop else '') + f'setsar=1,scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h}[c];[{cur}][c]overlay={x}:{y}[v{k}];'
        cur = f'v{k}'; aidx = k; k += 1
    if over:
        ins += ['-loop', '1', '-i', str(over)]; f += f'[{cur}][{k}:v]overlay=0:0[v{k}];'; cur = f'v{k}'; k += 1
    if clipsrc:
        f += f'[{aidx}:a]afade=t=in:d=0.02,afade=t=out:st={max(d-0.04,0):.3f}:d=0.04,aresample=48000,aformat=channel_layouts=stereo[a]'
    elif audio:
        ins += ['-ss', f'{a0:.3f}', '-i', str(audio)]; f += f'[{k}:a]apad,aresample=48000,aformat=channel_layouts=stereo[a]'; k += 1
    else:
        ins += ['-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo']; f += f'[{k}:a]anull[a]'
    f = f + f';[{cur}]fps=30,format=yuv420p[v]' if f else f'[{cur}]fps=30,format=yuv420p[v]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', f.lstrip(';'), '-map', '[v]', '-map', '[a]', '-t', f'{d:.3f}', *ENC, str(out)], check=True)
    return out

def still(src, t, name, crop=None):
    """A frame of a clip as a PNG (for the 'photo + stamp' beats)."""
    out = W / f'{name}.png'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.3f}', '-i', str(src), '-frames:v', '1', '-vf', (f'crop={crop},' if crop else '') + 'scale=1080:-2', str(out)], check=True)
    return out
