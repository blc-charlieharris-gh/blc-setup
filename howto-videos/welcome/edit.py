"""Facebook: set up a business portfolio first (chapter, Charlotte 11-03). Re-run: python3 edit.py
Screens (shots 2-7) are exact renders of work/pay.html (build.sh: work/anim.mjs -> clips/sN.mp4); Seedance only makes the
word-free background (../shared/bg.mp4) under the intro/outro, whose words are overlays (work/cap_intro/outro.png).
Each shot lasts its voice line (voice/vN.mp3) + PAD; the clip is sped up to fit, or holds its last frame."""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "renders")
VERSION = "v4"
PAD = 0.7          # breath after each line
LEAD = 0.4         # silence before each line
MUSIC_VOL = 0.12
W, H, FPS = 1920, 1080, 30   # recorded at 1080p from the real portal
K = W / 1920                # zoom centres below are in 1080p pixels

# shot: (video, overlay png or None, zoom (factor, centre x, centre y) or None)
SHOTS = {
    1: ("../shared/bg.mp4", "work/cap_intro.png", None),
    2: ("clips/s2.mp4", "work/cap2.png", (1.5, 960, 520)),
    3: ("clips/s3.mp4", "work/cap3.png", (1.4, 960, 470)),
    4: ("clips/s4.mp4", "work/cap4.png", (1.4, 960, 590)),
    5: ("clips/s5.mp4", "work/cap5.png", None),
    6: ("clips/s6.mp4", "work/cap6.png", None),
    7: ("clips/s7.mp4", "work/cap7.png", None),
    8: ("clips/s8.mp4", "work/cap8.png", (1.3, 1200, 480)),
    9: ("clips/s9.mp4", "work/cap9.png", None),
    10: ("clips/s10.mp4", "work/cap10.png", None),
    11: ("clips/s11.mp4", "work/cap11.png", None),
    12: ("clips/s12.mp4", "work/cap12.png", (1.25, 1000, 480)),
    13: ("clips/s13.mp4", "work/cap13.png", (1.25, 1000, 480)),
    14: ("clips/s14.mp4", "work/cap14.png", (1.3, 640, 400)),
    15: ("clips/s15.mp4", "work/cap15.png", None),
    16: ("../shared/bg.mp4", "work/cap_outro.png", None),
}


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
        vi, ai = inp("-i", clip), inp("-i", voice)
        speed = c / d if c > d and n not in (1, 16) else 1.0
        z = "drawbox=color=black@0.35:t=fill," if n in (1, 16) else ""  # dim the bokeh so the words read
        if zoom:  # crop around the action so pop-up text reads on a phone
            fz, cx, cy = zoom
            cx, cy = round(cx * K), round(cy * K)
            cw, ch = round(W / fz / 2) * 2, round(H / fz / 2) * 2
            z = f"crop={cw}:{ch}:{max(0, min(W - cw, cx - cw // 2))}:{max(0, min(H - ch, cy - ch // 2))},"
        f.append(f"[{vi}:v]setpts=PTS/{speed:.4f},{z}scale={W}:{H}:flags=lanczos,fps={FPS},setsar=1,"
                 f"tpad=stop_mode=clone:stop_duration={max(0.0, d - c / speed) + 0.1:.3f},trim=0:{d:.3f},setpts=PTS-STARTPTS[v{n}]")
        lab = f"[v{n}]"
        if cap and os.path.exists(f"{HERE}/{cap}"):
            ci = inp("-i", f"{HERE}/{cap}")
            start = 0.0 if n in (1, 16) else LEAD
            f.append(f"[{ci}:v]scale={W}:{H}:flags=lanczos[c{n}];{lab}[c{n}]overlay=0:0:enable='gte(t,{start:.2f})'[w{n}]")
            lab = f"[w{n}]"
        vl.append(lab)
        f.append(f"[{ai}:a]aresample=44100,adelay={int(LEAD*1000)}|{int(LEAD*1000)},apad,atrim=0:{d:.3f}[a{n}]")
        al.append(f"[a{n}]")
        t += d
    mi = inp("-stream_loop", "-1", "-i", f"{HERE}/../shared/bed.mp3")
    f.append("".join(vl) + f"concat=n={len(vl)}:v=1:a=0,fade=t=in:st=0:d=0.4,fade=t=out:st={t-0.6:.2f}:d=0.6[vout]")
    f.append("".join(al) + f"concat=n={len(al)}:v=0:a=1[voice]")
    f.append(f"[{mi}:a]aresample=44100,atrim=0:{t:.3f},volume={MUSIC_VOL},afade=t=in:d=1,afade=t=out:st={t-2:.2f}:d=2[bed]")
    f.append("[voice][bed]amix=inputs=2:duration=first:normalize=0[aout]")
    out = f"{OUT}/welcome-to-installrhub-1080p-{VERSION}.mp4"
    args += ["-filter_complex", ";".join(f), "-map", "[vout]", "-map", "[aout]", "-c:v", "libx264", "-crf", "14", "-preset", "slow",
             "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out]
    subprocess.run(args, check=True)
    print(out, f"{t:.1f}s")


if __name__ == "__main__":
    build()
