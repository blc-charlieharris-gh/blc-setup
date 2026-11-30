import html, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape
IAR = ("Elect Building and Maintenance Limited is an Introducer Appointed Representative (FRN: 1065048) of Phoenix Financial "
       "Consultants Limited (Phoenix). Phoenix is a credit broker, not a lender. Phoenix is authorised and regulated by the "
       "Financial Conduct Authority (FRN: 539195), and offers finance from its panel of lenders. All finance subject to status and credit checks.")
BTN = "“Check your eligibility” button now reads “Find out more”."
# old ad number, file, changes
ADS = [
 (2, "hp82", ["“Low, flexible payments” now reads “Spread the cost”.", BTN]),
 (3, "hp81", ["Keeps “4.6% APR Warm Homes Loan”, with the Phoenix banner directly underneath.", BTN]),
 (4, "hp85", ["No wording changes. Keeps “Warm Homes Loan from 4.6% APR”, with the Phoenix banner directly underneath."]),
 (5, "hp40", ["“Plans from £53 a month” now reads “Spread the cost”.", BTN]),
 (6, "hp34", ["“From £53 a month” now reads “Spread the cost”."]),
 (7, "hp33", ["“From £53 a month” now reads “Pay monthly”."]),
 (8, "hp31", ["Headline “More affordable than you think” now reads “A warmer home this winter”.",
              "Green badge now reads “Spread the cost”.", "Price tag now reads “Air source heat pump, up to £9,000 grant”, with no monthly amount."]),
 (9, "hp70", ["Answer now reads “Yes! You can spread the cost and pay monthly, plus eligible homes can get up to £9,000 support!”"]),
 (10, "hp47", ["“From £63 a month” now reads “Spread the cost”.", BTN]),
 (11, "hp46", ["“From £63 a month” now reads “Spread the cost”.", BTN]),
 (12, "hp84", ["No wording changes. Phoenix banner added underneath."]),
]

def card(n, f, changes):
    lis = ''.join(f'<li>{E(c)}</li>' for c in changes)
    return f'''<figure><img class="ad" src="pdfimg/elect-ad{n:02d}-{f}-4x5.jpg">
<figcaption><b>Ad {n}</b> &middot; Heat pump {f[2:]} &middot; 1080 x 1350 (4:5)</figcaption>
<div class="ch"><span>What changed</span><ul>{lis}</ul></div>
<div class="pt"><span>Added to the end of the primary text</span>{E(IAR)}</div></figure>'''

cards = [card(*a) for a in ADS]
pages = ''.join(f'<section class="page grid">{"".join(cards[k:k+2])}</section>' for k in range(0, len(cards), 2))

cover = f'''<section class="page cover"><div>
<img src="../logo/ebm.png" class="clogo">
<h1>Heat pump ads: updated after Phoenix feedback</h1>
<p class="sub">Elect Building &amp; Maintenance &middot; 11 adverts &middot; version 3 &middot; 27 November 2026</p>
<h2>What Phoenix asked for</h2>
<ul><li>Any APR, rate or monthly amount only alongside Phoenix’s approved Finance Banner, with the banner on the advert.</li>
<li>No “flexible”, and none of the other words on pages 5 to 7 of Phoenix’s Media Approval Process guide.</li></ul>
<h2>What we have changed</h2>
<ul><li><b>Phoenix’s Finance Banner is now on every advert</b>, directly underneath the picture. It replaces our own representative example.</li>
<li><b>No monthly amounts.</b> Every “from £53 a month” and “from £63 a month” is gone, replaced with “Spread the cost” or “Pay monthly”.</li>
<li><b>The 4.6% APR stays on adverts 3 and 4 only</b>, with the banner directly underneath, as page 5 of Phoenix’s guide allows (“use the banner under / above any image or wording you want to reference to a % rate”).</li>
<li><b>Words on Phoenix’s list are gone:</b> “low, flexible payments”, “more affordable than you think” and “check your eligibility”.</li>
<li><b>Advert 1 is withdrawn.</b> The adverts keep their original numbers so they match the earlier version.</li>
<li><b>Every advert is now 1080 x 1350 (4:5)</b>, the Facebook and Instagram feed size, so the banner fits underneath.</li></ul>
<h2>Post text</h2>
<p>Every post text ends with the Phoenix status wording below. It is shown under each advert too.</p>
<p class="q">{E(IAR)}</p>
</div></section>'''

problem = '''<section class="page cover"><div>
<h1>Two problems with the banner on a Facebook or Instagram advert</h1>
<p class="sub">We need Phoenix’s help with both before these adverts go live</p>
<div class="prob"><img src="../banner/horizontal.png"></div>
<h2>1. The “Try our Finance Calculator: Click here” button cannot work on an advert</h2>
<p>A Facebook or Instagram advert has one tap action. Tapping anywhere on the advert, including the banner, opens our enquiry form, not Phoenix’s calculator. Someone who taps “Click here” expecting a calculator gets a form instead. That misleads the customer, and Meta rejects adverts showing buttons that do nothing. We also cannot put the calculator link on the advert itself: links in the post text cannot be tapped on most placements, and the advert’s own button has to open the form.</p>
<h2>2. The banner is too small for an advert</h2>
<p>The horizontal banner is 701 pixels wide. Adverts are 1,080 pixels wide, so it has to be stretched by about half again, and Phoenix’s small print blurs on a phone. You can see this on the adverts that follow. The vertical banner is 132 pixels wide and cannot be used at advert size at all.</p>
<h2>What we are asking Phoenix for</h2>
<ul><li><b>A version of the Finance Banner for social media adverts without the calculator panel</b> (or with “Click here” removed), at least 1,080 pixels wide. We cannot crop or change the banner ourselves without Phoenix’s approval.</li>
<p class="note">Once Phoenix sends a banner without the calculator panel, we will swap it into every advert. Nothing else on the adverts changes.</p>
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

out = os.path.join(D, 'build', 'elect-ads-v3.html')
open(out, 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><title>Elect heat pump ads v3</title><style>{css}</style></head><body>{cover}{problem}{pages}</body></html>')
print(out)
