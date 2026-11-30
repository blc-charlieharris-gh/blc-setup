"""Small helpers for InstallrHub video ad builds (see SKILL.md, section 6).

Import:  sys.path.insert(0, '<this skill folder>'); import vidkit
Cards:   vidkit.card(html, 'out/ov3.png')  renders an on-screen text card (1080x1920 PNG) and STOPS the
         build if it has an orphan word, a green phrase cut off onto another line, a split word or
         text off the frame (the shared check in ../ih-static-ads/check_orphans.py). Render every
         caption, stamp, title and end card through this, never a bare Playwright screenshot.
Shell:   python3 vidkit.py check out/video.mp4 [more.mp4 ...]

Needs ffmpeg/ffprobe and whisper-cli (whisper.cpp, e.g. `brew install whisper-cpp`) with a ggml model
in ~/.cache/whisper, or set VIDKIT_WHISPER_MODEL to the model file.
"""
import json, math, os, pathlib, struct, subprocess, sys, tempfile, wave

TMP = pathlib.Path(tempfile.gettempdir()) / 'vidkit'
TMP.mkdir(exist_ok=True)


class OrphanWords(Exception):
    """An on-screen card failed the orphan check. The message lists every problem."""


def card(html, out, w=1080, h=1920, opaque=False, allow=False):
    """Render one on-screen text card to a PNG and check it (Charlotte 23 Nov: orphan words keep
    getting through on video text). `html` is a full page or a body fragment with its own CSS.
    Raises OrphanWords listing the problems unless allow=True (then it only prints them).
    Fix with &nbsp; inside phrases, <br> where the sense breaks, text-wrap: balance, or a smaller size."""
    from playwright.sync_api import sync_playwright
    here = pathlib.Path(__file__).resolve().parent
    sys.path.insert(0, str(here)); sys.path.insert(0, str(here.parent / 'ih-static-ads'))
    from check_orphans import JS
    if '<html' not in html.lower() and '<!doctype' not in html.lower():
        html = '<!doctype html><meta charset=utf-8>' + html
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': w, 'height': h})
        pg.set_content(html); pg.wait_for_timeout(300)
        pg.screenshot(path=str(out), omit_background=not opaque)
        probs = pg.query_selector('body').evaluate(JS)
        b.close()
    if probs:
        msg = f'{pathlib.Path(out).name}: ' + '; '.join(probs)
        if not allow: raise OrphanWords(msg)
        print('ORPHAN CHECK:', msg)
    return pathlib.Path(out)


def dur(f):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(f)]).decode())


def _wav(src, start, length, out):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{max(start, 0):.3f}', '-i', str(src), '-t', f'{length:.3f}',
                    '-ac', '1', '-ar', '16000', str(out)], check=True)
    w = wave.open(str(out)); n = w.getnframes()
    return struct.unpack(f'<{n}h', w.readframes(n))


def _rms(s, f=160):
    return [math.sqrt(sum(x * x for x in s[i:i + f]) / f) for i in range(0, max(len(s) - f, 1), f)]


def snap(src, t, lo=-0.3, hi=0.1):
    """Quietest 10ms point between t+lo and t+hi in the source audio. Cut there so no word is clipped."""
    a = max(t + lo, 0)
    rms = _rms(_wav(src, a, hi - lo, TMP / 'snap.wav'))
    k = min(range(len(rms)), key=lambda i: rms[i])
    return a + k * 0.01 + 0.005


def cut(src, first_word, next_word, out, lo=(-0.3, 0.04), hi=(-0.35, 0.12)):
    """Cut from just before first_word to just before next_word (whisper start times), both snapped to
    the quietest point in the gap, with short fades. Returns (out, start, end). Always check() the result."""
    a = snap(src, first_word, *lo); b = snap(src, next_word, *hi)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-i', str(src), '-t', f'{b - a:.3f}',
                    '-af', f'afade=t=in:d=0.015,afade=t=out:st={b - a - 0.03:.3f}:d=0.03',
                    '-c:v', 'libx264', '-crf', '18', '-c:a', 'aac', '-ar', '48000', '-ac', '2', str(out)], check=True)
    return out, a, b


def _model():
    if os.environ.get('VIDKIT_WHISPER_MODEL'):
        return os.environ['VIDKIT_WHISPER_MODEL']
    for d in [pathlib.Path.home() / '.cache' / 'whisper', pathlib.Path('/opt/homebrew/share/whisper.cpp')]:
        ms = sorted(p for p in d.glob('ggml-*.bin') if 'for-tests' not in p.name) if d.exists() else []
        if ms:
            return str(ms[-1])
    sys.exit('No whisper model found: put a ggml model in ~/.cache/whisper')


def words(path):
    """Word list [(word, start, end)] from whisper-cli on the file's audio."""
    w = TMP / (pathlib.Path(path).stem + '.wav')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(path), '-ac', '1', '-ar', '16000', str(w)], check=True)
    subprocess.run(['whisper-cli', '-m', _model(), '-f', str(w), '-ojf', '-of', str(w.with_suffix('')), '-np'],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    out = []
    for seg in json.load(open(w.with_suffix('.json')))['transcription']:
        for t in seg.get('tokens', []):
            tx = t['text']
            if tx.startswith('[_') or not tx.strip():
                continue
            if tx.startswith(' ') or not out:
                out.append([tx.strip(), t['offsets']['from'] / 1000, t['offsets']['to'] / 1000])
            else:
                out[-1][0] += tx; out[-1][2] = t['offsets']['to'] / 1000
    return out


def check(path):
    """Re-transcribe a cut or a finished video and show what to listen for: the words with times, and the
    loudness of the first and last 40ms. Loud edges (over about 300) usually mean a clipped word."""
    d = dur(path); s = _wav(path, 0, d, TMP / 'edge.wav'); f = 640
    head = math.sqrt(sum(x * x for x in s[:f]) / f); tail = math.sqrt(sum(x * x for x in s[-f:]) / f)
    ws = words(path)
    print(f'\n{path}  ({d:.2f}s)  edge loudness start {head:.0f}, end {tail:.0f}'
          + ('   <-- LOUD EDGE, listen' if max(head, tail) > 300 else ''))
    print('  ' + ' '.join(f'{w}[{a:.1f}]' for w, a, _ in ws))
    return ws


def hold_shot(src, seconds, out, ss=0.0):
    """`seconds` of a shot (muted) at 1080x1920. If the shot is shorter, the last frame is held: never looped."""
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.3f}', '-i', str(src), '-vf',
                    'tpad=stop_mode=clone:stop_duration=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,format=yuv420p',
                    '-t', f'{seconds:.3f}', '-an', '-c:v', 'libx264', '-crf', '20', str(out)], check=True)
    return out


def duck_mix(video, music, out, bed=0.6, fade=1.5):
    """Lay a no-vocal music bed under the video's speech: looped to length, ducked by a sidechain on the
    speech so it dips under every word and lifts in the gaps, faded out at the end."""
    T = dur(video)
    fc = (f'[1:a]aloop=loop=-1:size=2e9,atrim=0:{T:.2f},volume={bed},afade=t=out:st={T - fade:.2f}:d={fade}[m];'
          '[0:a]asplit=2[vo][sc];[m][sc]sidechaincompress=threshold=0.03:ratio=5:attack=15:release=250[md];'
          '[vo][md]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(video), '-i', str(music), '-filter_complex', fc,
                    '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', str(out)], check=True)
    return out


if __name__ == '__main__':
    if len(sys.argv) < 3 or sys.argv[1] != 'check':
        sys.exit('usage: python3 vidkit.py check <file.mp4> [more ...]')
    for p in sys.argv[2:]:
        check(p)
