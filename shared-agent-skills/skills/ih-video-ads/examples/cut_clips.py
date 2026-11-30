# Cut each exact quoted line from its source recording using whisper.cpp word timings.
import json, re, subprocess, pathlib
Y = '/Users/charlotteharris/code/BLC/youtubevideos'
OUT = pathlib.Path(__file__).parent / 'clips'
SRC = {
 'M2': (f'{Y}/reedit/src/MOF-VIDEO2.mp4', f'{Y}/mashup/bank/M2.json'),
 'M6': (f'{Y}/reedit/src/MOF-VIDEO6.mp4', f'{Y}/mashup/bank/M6.json'),
 'M12': (f'{Y}/reedit/src/MOF-VIDEO12.mp4', f'{Y}/mashup/bank/M12.json'),
 'M21': (f'{Y}/reedit/src/MOF-VIDEO21.mp4', f'{Y}/mashup/bank/M21.json'),
 'HIRE': (f'{Y}/When Should You Hire a Sales Rep for Your Solar or Heat Pump Business_.mp4', f'{Y}/_work/tx/When Should You Hire a Sales Rep for Your Solar or Heat Pump Business_.json'),
 'SOPH': ('/Users/charlotteharris/code/BLC/videos-for-charlotte/webinar-masterclass-videos/clips/sophie_hire.mp4', str(pathlib.Path(__file__).parent / 'tx' / 'sophie_hire.json')),
 'WEB': (f'{Y}/Warm Homes Scheme _ 10x Your Installs with InstallrHub.mp4', f'{Y}/_work/tx/Warm Homes Scheme _ 10x Your Installs with InstallrHub.json'),
}
LINES = [
 ('A', 'M6', "We'll pull back the curtain on exactly how we qualify our leads"),
 ('B', 'M6', "So what exactly would it do"),
 ('C', 'M6', "there's no real problem that he's looking to solve here"),
 ('C2', 'M6', "There's no buying signals. He just wants a bit more information"),
 ('D', 'M6', "This boiler is on its way out. So he's looking to get this installed in the next month or two"),
 ('D2', 'M6', "He's already got a big solar system and battery"),
 ('D3', 'M6', "Your survey slots should be reserved for those higher intent leads"),
 ('E', 'M21', "So all you ever see from us is ready to quote appointments rather than just generic leads"),
 ('I', 'M12', "It's nice to look at my schedule now, and I've got three or four bookings for surveys each and every week"),
 ('L', 'M2', "They've been our best leads since we've started this business"),
 ('M', 'M2', "Every single one of them have been understood what a heat pump is"),
 ('G', 'HIRE', "that was the biggest issue that we had was the lack of consistent surveys"),
 ('H', 'HIRE', "the number of leads and appointments we've discussed in the previous video has increased quite a lot in the last couple of months working with us"),
 ('K', 'SOPH', "Yeah, business is good, but engineer-wise, we probably need to employ a few more now"),
 ('F1', 'WEB', "on tuesday morning at 8 34 barry filled in the form"),
 ('F2', 'WEB', "61 seconds later our booking team was on the phone"),
 ('F3', 'WEB', "by 8 45 that was a survey in ljp's diary"),
]
norm = lambda s: re.sub(r"[^a-z0-9']", '', s.lower().replace('’', "'"))
def words(js):
    d = json.load(open(js)); out = []
    for seg in d['transcription']:
        for t in seg.get('tokens', []):
            tx = t['text']
            if tx.startswith('[_') or not tx.strip(): continue
            if tx.startswith(' ') or not out: out.append([tx.strip(), t['offsets']['from'], t['offsets']['to']])
            else: out[-1][0] += tx; out[-1][2] = t['offsets']['to']
    return [(norm(w), a, b) for w, a, b in out if norm(w)]
cache = {}
ONLY = set(__import__('sys').argv[1:])
for key, src, phrase in LINES:
    if ONLY and key not in ONLY: continue
    vid, js = SRC[src]
    if src not in cache: cache[src] = words(js)
    W = cache[src]; P = [norm(x) for x in phrase.split() if norm(x)]
    best = None
    for i in range(len(W)):
        k = 0; j = i
        while j < len(W) and k < len(P) and W[j][0] == P[k]: j += 1; k += 1
        if k == len(P): best = (W[i][1], W[j-1][2]); break
    if not best:
        # fuzzy: first and last word anchors
        firsts = [i for i, w in enumerate(W) if w[0] == P[0]]
        for i in firsts:
            for j in range(i, min(i + len(P) + 6, len(W))):
                if W[j][0] == P[-1] and j - i >= len(P) - 3: best = (W[i][1], W[j][2]); break
            if best: break
    if not best: print('NOT FOUND', key, phrase); continue
    a, b = best[0] / 1000 - 0.12, best[1] / 1000 + 0.25
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.2f}', '-i', vid, '-t', f'{b-a:.2f}', '-c:v', 'libx264', '-crf', '18', '-c:a', 'aac', str(OUT / f'{key}.mp4')], check=True)
    print(key, src, f'{a:.2f}-{b:.2f}', phrase[:50])
