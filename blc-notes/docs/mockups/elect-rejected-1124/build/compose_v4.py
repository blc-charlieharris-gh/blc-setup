"""Compose Elect-only feed ads (1080x1350, 4:5): picture on top, Phoenix horizontal banner underneath, Elect logo on the picture.
Renders each with headless Chrome. Output: final-v4/elect-adNN-hpXX-4x5.png"""
import os, subprocess
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
W, H = 1080, 1350
BANNER_H = round(1080 * 329 / 1697)  # 209, plain banner 2 Dec
PIC_H = H - BANNER_H                # 1147
# old ad number, file, source, logo css (relative to the picture box)
ADS = [
    (2, "hp82", "v2/hp82.png", "bottom:3.5%;left:4%;width:30%"),
    (3, "hp81", "v4/hp81.png", "top:1.6%;right:3%;width:27%"),
    (4, "hp85", "v4/hp85.png", "bottom:13%;left:4%;width:30%"),
    (5, "hp40", "v2/hp40.png", "bottom:1.6%;left:3%;width:25%"),
    (6, "hp34", "v2/hp34.png", "bottom:2.5%;left:5%;width:34%"),
    (7, "hp33", "v2/hp33.png", "top:3.5%;right:4%;width:30%"),
    (8, "hp31", "v2/hp31.png", "bottom:3.5%;left:4%;width:30%"),
    (9, "hp70", "v2/hp70.png", "top:2%;right:5%;width:34%"),
    (10, "hp47", "v2/hp47.png", "bottom:3.5%;right:4%;width:30%"),
    (11, "hp46", "v2/hp46.png", "bottom:3.5%;right:4%;width:30%"),
    (12, "hp84", "ad/hp84.jpg", "bottom:3%;right:3%;width:38%"),
]

def page(src, logo):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#fff}}
.pic{{position:relative;width:{W}px;height:{PIC_H}px;overflow:hidden;background:#0c1a2b}}
.bg{{position:absolute;inset:-60px;background:url('{src}') center/cover;filter:blur(40px) brightness(.75)}}
.fit{{position:absolute;left:50%;top:0;height:100%;transform:translateX(-50%)}}
.sq{{position:absolute;left:0;top:0;width:{W}px;height:{W}px}}
.box{{position:absolute;left:0;top:0;right:0;bottom:0}}
.logo{{position:absolute;background:#0c1a2b;border-radius:14px;padding:16px 22px;line-height:0;box-shadow:0 3px 14px rgba(0,0,0,.35)}}.logo img{{width:100%}}
.gap{{background:#fff}}
.bn{{display:block;width:{W}px;height:{BANNER_H}px}}
</style></head><body>'''

def build(n, key, src, logo):
    srcp = os.path.join(D, src)
    w, h = [int(x) for x in subprocess.check_output(["sips", "-g", "pixelWidth", "-g", "pixelHeight", srcp]).decode().split()[-3::2]]
    url = "file://" + srcp
    if abs(w - h) < 5:
        # square: picture 1080x1080, white gap, banner. Logo positioned inside the 1080 square.
        pad = (PIC_H - W) // 2
        body = (f'<div class="pic"><div class="bg" style="background-image:url(\'{url}\')"></div>'
                f'<div style="position:absolute;left:0;top:{pad}px;width:{W}px;height:{W}px"><img class="sq" src="{url}">'
                f'<div class="logo" style="{logo}"><img src="file://{D}/logo/ebm.png"></div></div></div>')
    else:
        fw = round(w * PIC_H / h)
        body = (f'<div class="pic"><div class="bg" style="background-image:url(\'{url}\')"></div>'
                f'<div style="position:absolute;left:{(W - fw)//2}px;top:0;width:{fw}px;height:{PIC_H}px"><img src="{url}" style="width:100%;height:100%;display:block">'
                f'<div class="logo" style="{logo}"><img src="file://{D}/logo/ebm.png"></div></div></div>')
    html = page(url, logo) + body + f'<img class="bn" src="file://{D}/banner/plain-no-calculator.png"></body></html>'
    tmp = os.path.join(D, "build", f"_c_{key}.html")
    open(tmp, "w").write(html)
    out = os.path.join(D, "final-v4", f"elect-ad{n:02d}-{key}-4x5.png")
    subprocess.run([CHROME, "--headless", "--disable-gpu", "--hide-scrollbars", f"--window-size={W},{H}",
                    "--force-device-scale-factor=1", f"--screenshot={out}", "file://" + tmp],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    os.remove(tmp)
    print(out)

os.makedirs(os.path.join(D, "final-v4"), exist_ok=True)
for a in ADS:
    build(*a)
