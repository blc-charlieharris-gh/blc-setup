import html, os
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IAR=("Elect Building and Maintenance Limited is an Introducer Appointed Representative (FRN: 1065048) of Phoenix Financial "
     "Consultants Limited (Phoenix). Phoenix is a credit broker, not a lender. Phoenix is authorised and regulated by the "
     "Financial Conduct Authority (FRN: 539195), and offers finance from its panel of lenders. All finance subject to status and credit checks.")
def ex(price,pay,total):
    return (f"Representative example: cash price £{price:,}, deposit £0, total amount of credit £{price:,}, repayable by 120 monthly "
            f"payments of £{pay}. Total amount payable £{total}. Interest rate 4.51% per annum fixed. Representative 4.6% APR.")
EX={53:ex(5100,"52.87","6,344.40"),63:ex(6000,"62.20","7,464.00"),'apr':ex(4500,"46.65","5,598.00")}
LABEL={53:"From £53 a month",63:"From £63 a month",'apr':"From 4.6% APR",None:"No figures"}
# file, figure, picture ratio h/w, width mm, logo css, band mode
ADS=[("hp83",'apr',1,104,"bottom:3.5%;left:4%","below"),("hp82",None,1,104,"bottom:3.5%;left:4%",None),
     ("hp81",'apr',1,104,"top:1.6%;right:3%;width:27%","below"),("hp85",'apr',1,104,"bottom:13%;left:4%","below"),
     ("hp40",53,1,104,"bottom:1.6%;left:3%;width:25%","below"),("hp34",53,1.5,86,"bottom:3%;left:4%","below"),
     ("hp33",53,1,104,"top:3.5%;right:4%","below"),("hp31",53,1,104,"bottom:3.5%;left:4%","below"),
     ("hp70",63,16/9,74,"top:3%;right:5%","over"),("hp47",63,1,104,"bottom:3.5%;right:4%","below"),
     ("hp46",63,1,104,"bottom:3.5%;right:4%","below"),("hp84",None,1403/1121,98,"bottom:3%;right:3%;width:42%",None)]
def card(i,f,fig,ratio,w,logo,mode):
    band=f'<div class="band {mode}"><p>{html.escape(EX[fig])}</p></div>' if fig else ''
    # squares: band sized so the whole ad is 4:5 (1080 x 1350)
    bh=f'style="height:{w*0.25:.1f}mm"' if (fig and mode=="below" and ratio==1) else ''
    bh=''
    if bh: band=band.replace('<div class="band below">',f'<div class="band below" {bh}>')
    size=("1080 x 1080 + band" if ratio==1 and fig else "1080 x 1080 (1:1)" if ratio==1 else
          "1080 x 1920 (9:16)" if mode=="over" else "1080 x 1620 + band" if ratio==1.5 else "1080 x 1350 (4:5)")
    return f'''<figure style="width:{w}mm"><div class="cv"><div class="pic"><img class="art" src="../ad/{f}.jpg">
<div class="logo" style="{logo}"><img src="../logo/ebm.png"></div>{band if mode=="over" else ""}</div>{band if mode=="below" else ""}</div>
<figcaption><b>Ad {i} of 12</b> &middot; Heat pump {f[2:]} &middot; {LABEL[fig]}</figcaption>
<div class="pt"><span>Added to the end of the primary text</span>{html.escape(IAR)}</div></figure>'''
cards=[card(i,*a) for i,a in enumerate(ADS,1)]
pages=''.join(f'<section class="page grid">{cards[k]}{cards[k+1]}</section>' for k in range(0,12,2))
cover=f'''<section class="page cover"><div>
<img src="../logo/ebm.png" class="clogo">
<h1>Heat pump ads for finance approval</h1>
<p class="sub">Elect Building &amp; Maintenance &middot; 12 adverts &middot; 24 November 2026</p>
<p>Each advert is shown as it will run on Facebook and Instagram. The finance wording is split between the advert and the post text:</p>
<ul><li><b>On the advert:</b> the Elect Building &amp; Maintenance logo, and the representative example on every advert that shows a monthly amount or an APR, placed with the figure.</li>
<li><b>At the end of the post text:</b> the Phoenix wording below, on every finance advert. If the post text itself mentions a monthly amount or an APR, the representative example is added there too.</li></ul>
<h2>Testing price angles</h2>
<p>The adverts show different monthly amounts (from £53 and from £63 a month) and an APR-led angle, so we can test which price angle brings in the most enquiries. The amounts are based on your average prices: £4,000 to £4,500 for a 2 to 4 bed oil home after the grant, and £5,500 to £6,000 for a gas home. Every amount shown is at or above what a typical customer would pay, never below it. Each advert runs with a few different headlines and post texts, so they are not shown here. Every post text ends with the Phoenix wording below.</p>
<h2>Phoenix wording, at the end of every post text</h2><p class="q">{html.escape(IAR)}</p>
<h2>Representative examples, on the advert</h2>
<ul><li><b>From £53 a month</b> (4 adverts): {html.escape(EX[53])}</li>
<li><b>From £63 a month</b> (3 adverts): {html.escape(EX[63])}</li>
<li><b>From 4.6% APR</b>, no monthly figure (3 adverts): {html.escape(EX['apr'])}</li></ul>
<p>The 2 adverts with no figures carry no representative example; their post text still ends with the Phoenix wording.</p>
<p class="note">Worked on a Warm Homes Loan at 4.6% APR over 10 years (120 months) with no deposit and no fees. If the loan term, deposit or fees differ, we will update every figure before launch.</p>
</div></section>'''
css='''@page{size:297mm 210mm;margin:0}*{box-sizing:border-box}
body{margin:0;font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;color:#1e293b;-webkit-print-color-adjust:exact;print-color-adjust:exact;background:#e9ebee}
.page{width:297mm;height:210mm;background:#fff;page-break-after:always;overflow:hidden;margin:0 auto}
@media screen{.page{margin:6mm auto;box-shadow:0 1mm 4mm rgba(0,0,0,.1)}}
.grid{display:flex;justify-content:space-evenly;align-items:center;padding:6mm}
figure{margin:0;display:flex;flex-direction:column;gap:2.5mm}
figcaption{font-size:8.5pt;color:#475569;text-align:center}figcaption b{color:#0f172a}
.cv{container-type:inline-size;width:100%;background:#0c1a2b;box-shadow:0 1mm 4mm rgba(0,0,0,.18);overflow:hidden}
.pic{position:relative;line-height:0}.art{width:100%;display:block}
.logo{position:absolute;width:34%;background:#0c1a2b;border-radius:1.4cqw;padding:1.6cqw 2.2cqw;line-height:0;box-shadow:0 .3mm 1.5mm rgba(0,0,0,.3)}.logo img{width:100%}
.band{background:#0c1a2b;color:#e2e8f0;text-align:center;font-weight:500;line-height:1.38;font-size:2.05cqw;line-height:1.3;display:flex;align-items:center;justify-content:center;padding:1.5cqw 2.5cqw 1.7cqw}
.band p{margin:0}.band.over{position:absolute;left:0;right:0;bottom:0;background:rgba(12,26,43,.94);font-size:2.7cqw;line-height:1.3;padding:2cqw 3cqw 2.6cqw}
.pt{font-size:6.8pt;line-height:1.4;color:#334155;background:#f1f5f9;border-left:2px solid #0369a1;padding:2mm 3mm}
.pt span{display:block;font-weight:700;color:#0369a1;text-transform:uppercase;letter-spacing:.05em;font-size:6.3pt;margin-bottom:.8mm}
.cover{padding:13mm 24mm}.clogo{height:12mm;background:#0c1a2b;padding:3mm 5mm;border-radius:2mm}
.cover h1{font-size:20pt;margin:4mm 0 1mm}.cover .sub{color:#64748b;margin:0 0 3mm}
.cover h2{font-size:10.5pt;color:#0369a1;margin:3.5mm 0 1mm}.cover p,.cover li{font-size:8.7pt;line-height:1.45;margin:0 0 1.3mm}.cover .q{font-style:italic}
.cover ul{margin:0 0 1mm;padding-left:5mm}.cover .note{background:#f1f5f9;border-radius:2mm;padding:2.5mm 4mm;margin-top:2.5mm}'''
open(os.path.join(D,'build','elect-ads.html'),'w').write(f'<!doctype html><html><head><meta charset="utf-8"><title>Elect heat pump ads</title><style>{css}</style></head><body>{cover}{pages}</body></html>')
print('ok')
