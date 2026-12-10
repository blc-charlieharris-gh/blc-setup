import re, html, difflib, json
import sys
D=(sys.argv[1] if len(sys.argv)>1 else '.').rstrip('/')+'/'
def load_cur(f):
    raw=open(D+f).read().split('==========',1)[1]; out={}
    for blk in raw.split('=========='):
        blk=blk.strip()
        if not blk: continue
        m=re.match(r'EMAIL (\d+)\s+\((.*?)\)\nSubject: (.*?)\n\n(.*)',blk,re.S)
        out[int(m[1])]=dict(when=m[2],subj=m[3],body=m[4].split('\n-----------')[0].strip())
    return out
def load_j(f):
    out={}
    for blk in open(D+f).read().split('@@@'):
        m=re.match(r'EMAIL (\d+)\nCut: (.*?)\nSubject: (.*?)\n\n(.*)',blk.strip(),re.S)
        out[int(m[1])]=dict(cut=m[2],subj=m[3],body=m[4].strip())
    return out
tok=lambda s: re.findall(r'\n\n|\n|[^\s]+|[ \t]+',s)
def render(ts): return ''.join('</p><p>' if t=='\n\n' else '<br>' if t=='\n' else t for t in ts)
def diff(a,b):
    A,B=tok(a),tok(b); sm=difflib.SequenceMatcher(None,A,B,autojunk=False); L=R=''
    esc=lambda ts:[x if x in('\n','\n\n') else html.escape(x) for x in ts]
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        a_,b_=render(esc(A[i1:i2])),render(esc(B[j1:j2]))
        if op=='equal': L+=a_; R+=b_
        else:
            if a_.strip(): L+=f'<del>{a_}</del>'
            if b_.strip(): R+=f'<ins>{b_}</ins>'
    return '<p>'+L+'</p>','<p>'+R+'</p>'
wc=lambda s: len(re.findall(r'\S+',s))
facts=lambda s:{x for x in re.findall(r'https?://[^\s)]+|£[\d,]+k?|\d[\d,.]*\+?%?',s) if not re.fullmatch(r'\d\.',x)}-{'10'}
def tab(key,label,who,cur,jer,notes):
    cards='';ta=tb=0;lost_all=[]
    for n in sorted(cur):
        c,j=cur[n],jer[n]; L,R=diff(c['body'],j['body']); a,b=wc(c['body']),wc(j['body']); ta+=a; tb+=b
        W={'1':'one','2':'two','3':'three','4':'four','5':'five'}
        lost=sorted(x for x in facts(c['body']+' '+c['subj'])-facts(j['body']+' '+j['subj']) if not (x in W and re.search(r'\b'+W[x]+r'\b',j['body'],re.I))); lost_all+=lost
        subj=(f'<div class="subj"><span class="k">Subject</span> <del>{html.escape(c["subj"])}</del> <ins>{html.escape(j["subj"])}</ins></div>' if c['subj']!=j['subj'] else f'<div class="subj"><span class="k">Subject</span> {html.escape(c["subj"])}</div>')
        pct=round(100*(a-b)/a) if a else 0
        lostline=(f'<p class="warn">Figures or links not in the suggested version: {html.escape(", ".join(lost))}</p>' if lost else '')
        cards+=f'''<section class="email" id="{key}-{n}"><header><h2>Email {n}</h2><span class="when">{html.escape(c["when"])}</span><span class="wc">{a} → {b} words{f", {pct}% shorter" if pct>0 else ""}</span></header>
{subj}<p class="why"><b>Jeremy:</b> {html.escape(j["cut"])}</p>{lostline}
<div class="cols"><div class="col"><h3>Now</h3><div class="mail">{L}</div></div><div class="col"><h3>Suggested</h3><div class="mail">{R}</div></div></div></section>'''
    nav=''.join(f'<button type="button" data-go="{key}-{n}">{n}</button>' for n in sorted(cur))
    stats=f'<div class="stats"><div><b>{len(cur)} emails</b><span>{html.escape(who)}</span></div><div><b>{ta:,} → {tb:,}</b><span>words</span></div><div><b>{round(100*(ta-tb)/ta)}%</b><span>shorter overall</span></div><div><b>{"None" if not lost_all else len(lost_all)}</b><span>figures or links lost</span></div></div>'
    nl=''.join(f'<li>{x}</li>' for x in notes)
    return f'''<div class="tab" id="tab-{key}" data-tab="{key}" hidden><div class="intro">{stats}</div>
<nav class="nav" aria-label="{html.escape(label)} emails">{nav}<span class="key"><del>taken out</del> &nbsp; <ins>added</ins></span></nav>
<main><div class="notes"><h2>Worth a look</h2><ul>{nl}</ul></div>{cards}</main></div>'''
TABS=json.load(open(D+'tabs.json'))
built=[];btns=''
for t in TABS:
    built.append(tab(t['key'],t['label'],t['who'],load_cur(t['cur']),load_j(t['jer']),t['notes']))
    btns+=f'<a class="tb" href="#{t["key"]}" data-t="{t["key"]}">{html.escape(t["label"])}</a>'
first=TABS[0]['key']
page=open(D+'compare-shell.html').read().replace('@@TABS@@',btns).replace('@@BODY@@',''.join(built)).replace('@@FIRST@@',first)
open(D+'index-compare.html','w').write(page)
print('built',[t['key'] for t in TABS])
