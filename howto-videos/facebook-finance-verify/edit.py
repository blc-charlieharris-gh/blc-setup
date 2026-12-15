"""Facebook: get verified for finance ads (Charlotte 12-15). Run: ./build.sh <Hub dev server url>
Screens are verify.html (HTML copy of live Meta read 15 Dec 2026) and the real portal's Finance page (portal.mjs).
The code steps (shots 9) are words only: they can't be seen without sending a real business's FCA number.
Each shot lasts its voice line (voice/vN.mp3) + PAD. Music: the ih-video-ads warm bed, ducked under the voice."""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "renders")
VERSION = "v1"
PAD = 0.7          # breath after each line
LEAD = 0.4         # silence before each line
MUSIC = os.path.expanduser("~/.claude/skills/ih-video-ads/music/warm-bed-video26.mp3")
MUSIC_VOL = 0.22
W, H, FPS = 3840, 2160, 30   # 4K master; screens are rendered at 2x so text stays crisp
K = W / 1920                # zoom centres below are in 1080p pixels

# shot: (video, overlay png or None, zoom (factor, centre x, centre y) or None)
SHOTS = {
    1: ("clips/bg.mp4", "work/card_intro.png", None),
    2: ("clips/bg.mp4", "work/card_before.png", None),
    3: ("clips/s3.mp4", "work/cap3.png", (1.35, 711, 480)),
    4: ("clips/s4.mp4", "work/cap4.png", (1.25, 1152, 560)),
    5: ("clips/s5.mp4", "work/cap5.png", None),
    6: ("clips/s6.mp4", "work/cap6.png", (1.3, 960, 660)),
    7: ("clips/s7.mp4", "work/cap7.png", None),
    8: ("clips/s8.mp4", "work/cap8.png", (1.5, 960, 560)),
    9: ("clips/bg.mp4", "work/card_code.png", None),
    10: ("clips/s10.mp4", "work/cap10.png", (1.5, 640, 720)),
    11: ("clips/bg.mp4", "work/card_outro.png", None),
}
CARDS = (1, 2, 9, 11)


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))


def build():
    os.makedirs(OUT, exist_ok=True)
    args, f, vl, al, t, k = ["ffmpeg", "-v", "error", "-y"], [], [], [], 0.0, 0

    def inp(*a):
        nonlocal k
        args.extend(a)
        k += 1
        return k - 1

    for n, (clip, cap, zoom) in SHOTS.items():
        clip, voice = f"{HERE}/{clip}", f"{HERE}/voice/v{n}.mp3"
        d = LEAD + dur(voice) + PAD
        c = dur(clip)
        vi = inp("-stream_loop", "-1", "-i", clip) if n in CARDS else inp("-i", clip)
        ai = inp("-i", voice)
        speed = c / d if c > d and n not in CARDS else 1.0
        z = "drawbox=color=black@0.35:t=fill," if n in CARDS else ""  # dim the bokeh so the words read
        if n == 11:
            z = "trim=start=4,setpts=PTS-STARTPTS," + z  # a different stretch of bokeh from the intro
        if zoom:  # crop around the action so the words read on a phone
            fz, cx, cy = zoom
            cx, cy = round(cx * K), round(cy * K)
            cw, ch = round(W / fz / 2) * 2, round(H / fz / 2) * 2
            z = f"crop={cw}:{ch}:{max(0, min(W - cw, cx - cw // 2))}:{max(0, min(H - ch, cy - ch // 2))},"
        pad = 0.0 if n in CARDS else max(0.0, d - c / speed) + 0.1
        f.append(f"[{vi}:v]setpts=PTS-STARTPTS,{z}setpts=PTS/{speed:.4f},scale={W}:{H}:flags=lanczos,fps={FPS},setsar=1,"
                 f"tpad=stop_mode=clone:stop_duration={pad:.3f},trim=0:{d:.3f},setpts=PTS-STARTPTS[v{n}]")
        lab = f"[v{n}]"
        if cap and os.path.exists(f"{HERE}/{cap}"):
            ci = inp("-i", f"{HERE}/{cap}")
            start = 0.0 if n in CARDS else LEAD
            f.append(f"[{ci}:v]scale={W}:{H}[c{n}];{lab}[c{n}]overlay=0:0:enable='gte(t,{start:.2f})'[w{n}]")
            lab = f"[w{n}]"
        vl.append(lab)
        f.append(f"[{ai}:a]aresample=44100,aformat=channel_layouts=stereo,adelay={int(LEAD*1000)}|{int(LEAD*1000)},apad,atrim=0:{d:.3f}[a{n}]")
        al.append(f"[a{n}]")
        t += d
    mi = inp("-stream_loop", "-1", "-i", MUSIC)
    f.append("".join(vl) + f"concat=n={len(vl)}:v=1:a=0,fade=t=in:st=0:d=0.4,fade=t=out:st={t-0.6:.2f}:d=0.6[vout]")
    f.append("".join(al) + f"concat=n={len(al)}:v=0:a=1,asplit=2[voice][sc]")
    f.append(f"[{mi}:a]aresample=44100,aformat=channel_layouts=stereo,atrim=0:{t:.3f},volume={MUSIC_VOL},afade=t=in:d=1,afade=t=out:st={t-2:.2f}:d=2[bed]")
    f.append("[bed][sc]sidechaincompress=threshold=0.03:ratio=5:attack=15:release=250[duck]")
    f.append("[voice][duck]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[aout]")
    out = f"{OUT}/facebook-finance-verify-4k-{VERSION}.mp4"
    args += ["-filter_complex", ";".join(f), "-map", "[vout]", "-map", "[aout]", "-c:v", "libx264", "-crf", "14", "-preset", "slow",
             "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out]
    subprocess.run(args, check=True)
    hd = f"{OUT}/facebook-finance-verify-1080p-{VERSION}.mp4"  # downscaled from the 4K master: sharper than rendering at 1080p
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", out, "-vf", "scale=1920:1080:flags=lanczos", "-c:v", "libx264", "-crf", "20",
                    "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", hd], check=True)
    print(out, hd, f"{t:.1f}s")


if __name__ == "__main__":
    build()
