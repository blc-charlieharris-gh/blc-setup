import html, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape
IAR = ("Elect Building and Maintenance Limited is an Introducer Appointed Representative (FRN: 1065048) of Phoenix Financial "
       "Consultants Limited (Phoenix). Phoenix is a credit broker, not a lender. Phoenix is authorised and regulated by the "
       "Financial Conduct Authority (FRN: 539195), and offers finance from its panel of lenders. All finance subject to status and credit checks.")
NB = "New Phoenix banner without the calculator."
# old ad number, file, changes
ADS = [
 (2, "hp82", [NB]),
 (3, "hp81", ["Green bar “4.6% APR Warm Homes Loan” now reads “Pay monthly”, so no rate appears outside the banner.", NB]),
 (4, "hp85", ["Yellow “Warm Homes Loan from 4.6% APR” bubble removed.", NB]),
 (5, "hp40", [NB]), (6, "hp34", [NB]), (7, "hp33", [NB]), (8, "hp31", [NB]),
 (9, "hp70", [NB]), (10, "hp47", [NB]), (11, "hp46", [NB]), (12, "hp84", [NB]),
]

def card(n, f, changes):
    lis = ''.join(f'<li>{E(c)}</li>' for c in changes)
    return f'''<figure><img class="ad" src="pdfimg4/elect-ad{n:02d}-{f}-4x5.jpg">
<figcaption><b>Ad {n}</b> &middot; Heat pump {f[2:]} &middot; 1080 x 1350 (4:5)</figcaption>
<div class="ch"><span>What changed</span><ul>{lis}</ul></div>
<div class="pt"><span>Added to the end of the primary text</span>{E(IAR)}</div></figure>'''

cards = [card(*a) for a in ADS]
pages = ''.join(f'<section class="page grid">{"".join(cards[k:k+2])}</section>' for k in range(0, len(cards), 2))

cover = f'''<section class="page cover"><div>
<img src="../logo/ebm.png" class="clogo">
<h1>Heat pump ads: Phoenix final changes</h1>
<p class="sub">Elect Building &amp; Maintenance &middot; 11 adverts &middot; version 3 &middot; 2 December 2026</p>
<h2>What Phoenix asked for</h2>
<ul><li>Use the new Finance Banner without the calculator tool.</li>
<li>Remove the yellow bubble quoting 4.6% APR. Rates can only appear inside the Phoenix banner, with no APR anywhere else on the advert.</li></ul>
<h2>What we have changed</h2>
<ul><li><b>Every advert now carries the new Phoenix banner</b> without the calculator, directly underneath the picture.</li>
<li><b>Advert 4:</b> the yellow 4.6% APR bubble is gone.</li>
<li><b>Advert 3:</b> the green bar that read “4.6% APR Warm Homes Loan” now reads “Pay monthly”, so this advert has no rate outside the banner either.</li>
<li><b>The only APR on any advert is now the one inside Phoenix’s banner.</b> Nothing else has changed since the last version.</li></ul>
<h2>Post text</h2>
<p>Every post text still ends with the Phoenix status wording below, with no rate in it.</p>
<p class="q">{E(IAR)}</p>
</div></section>'''


css = '''@page{size:297mm 210mm;margin:0}*{box-sizing:border-box}
body{margin:0;font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;color:#1e293b;-webkit-print-color-adjust:exact;print-color-adjust:exact;background:#e9ebee}
.page{width:297mm;height:210mm;background:#fff;page-break-after:always;overflow:hidden;margin:0 auto}
@media screen{.page{margin:6mm auto;box-shadow:0 1mm 4mm rgba(0,0,0,.1)}}
.grid{display:flex;justify-content:space-evenly;align-items:flex-start;padding:6mm 6mm}
figure{margin:0;display:flex;flex-direction:column;gap:2mm;width:118mm}
.ad{width:100mm;margin:0 auto;display:block;box-shadow:0 1mm 4mm rgba(0,0,0,.18)}
figcaption{font-size:8.5pt;color:#475569;text-align:center}figcaption b{color:#0f172a}
.ch{font-size:7.2pt;line-height:1.4;color:#334155;background:#f1f5f9;border-left:2px solid #0369a1;padding:2mm 3mm}
.ch span{display:block;font-weight:700;color:#0369a1;text-transform:uppercase;letter-spacing:.05em;font-size:6.3pt;margin-bottom:.8mm}
.pt{font-size:6.8pt;line-height:1.4;color:#334155;background:#f1f5f9;border-left:2px solid #64748b;padding:2mm 3mm}
.pt span{display:block;font-weight:700;color:#475569;text-transform:uppercase;letter-spacing:.05em;font-size:6.3pt;margin-bottom:.8mm}
.ch ul{margin:0;padding-left:4mm}.ch li{margin:0 0 .6mm}
.cover{padding:12mm 24mm}.clogo{height:12mm;background:#0c1a2b;padding:3mm 5mm;border-radius:2mm}
.cover h1{font-size:18pt;margin:4mm 0 1mm}.cover .sub{color:#64748b;margin:0 0 3mm}
.cover h2{font-size:10.5pt;color:#0369a1;margin:3.5mm 0 1mm}.cover p,.cover li{font-size:8.7pt;line-height:1.45;margin:0 0 1.3mm}.cover .q{font-style:italic;color:#475569}
.cover ul{margin:0 0 1mm;padding-left:5mm}.cover .note{background:#f1f5f9;border-radius:2mm;padding:2.5mm 4mm;margin-top:2.5mm}
.prob{line-height:0}.prob img{width:150mm;display:block;box-shadow:0 .5mm 2mm rgba(0,0,0,.15)}'''

out = os.path.join(D, 'build', 'elect-ads-v4.html')
open(out, 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><title>Elect heat pump ads, Phoenix final changes</title><style>{css}</style></head><body>{cover}{pages}</body></html>')
print(out)
