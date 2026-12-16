const INPUT='w-full rounded-lg border border-slate-200 bg-white px-2.5 py-1.5 text-sm text-slate-900 focus:outline-none focus:ring-2 focus:ring-green-500'
const LABEL='block text-[11px] font-medium text-slate-500 mb-1'
const GHOST='inline-flex items-center gap-1 text-xs font-medium rounded-lg px-2.5 py-1.5 border border-slate-200 bg-white text-slate-600 hover:bg-slate-50'
const PRIMARY='inline-flex items-center justify-center gap-1.5 bg-green-500 text-white rounded-lg px-3 py-2 hover:bg-green-600 font-medium text-sm disabled:opacity-50'
const chip=(on)=>`rounded-full px-2.5 py-1 text-xs font-medium border ${on?'border-green-500 bg-green-50 text-green-800':'border-slate-200 bg-white text-slate-600 hover:bg-slate-50'}`
const C={ banner:{name:'Example Heating',needs:true}, plain:{name:'Sample Renewables',needs:false} }
const BROKER=(n)=>`${n} Ltd is an Introducer Appointed Representative of Example Finance Ltd. Example Finance is a credit broker, not a lender. All finance subject to status and credit checks.`
const GENERAL='Finance available, subject to status and affordability. Terms and conditions apply.'
const EXAMPLE='Representative example: cash price £4,000, deposit £0, total amount of credit £4,000, repayable by 120 monthly payments of £41.48. Total amount payable £4,977.60. Interest rate 4.51% per annum fixed. Representative 4.6% APR.'
const ADS=[
 {id:'a',t:'Heat pump 112',img:'ad112.jpg',r:1,kind:'mention'},
 {id:'b',t:'Heat pump 108',img:'ad108.jpg',r:1,kind:'mention'},
 {id:'c',t:'Heat pump 107',img:'ad107.jpg',r:1,kind:'mention',baked:true},
 {id:'d',t:'Heat pump 85',img:'ad85.jpg',r:1,kind:'price'},
 {id:'e',t:'Heat pump 133',img:'ad133.jpg',r:.8,kind:'none'},
 {id:'f',t:'Heat pump 118',img:'ad118.jpg',r:.8,kind:null},
]
const fresh=()=>({tab:'launch',client:'banner',picture:true,preview:'a',size:'square',ex:{},tags:{},baked:{},ready:{},fix:false,sent:false,card:{needs:true,up:true}})
let S=fresh()
const kindOf=a=>S.tags[a.id]||a.kind
const cl=()=>C[S.client]
// What one ad gets. A client with a banner never gets our strip. Every finance ad needs its wording somewhere.
function gets(a){
  const k=kindOf(a),x=S.ex[a.id]||{},fin=k==='mention'||k==='price',needs=cl().needs,baked=needs&&(S.baked[a.id]??!!a.baked)
  const banner=needs&&fin?(baked?'in':'add'):'none'
  // No banner: the compulsory wording always has a place (strip, ad text or both). "Nowhere" is not a choice.
  const place=x.place||(k==='price'?'pic':'text')
  const pic=needs||!fin||place==='text'?'none':k==='price'?'example':(x.pic||'broker')
  const exText=k==='price'&&(needs||place!=='pic')
  const words=k==='price'?'broker':k==='mention'?(needs?(x.words||'none'):place==='pic'?'none':(x.words||'broker')):'none'
  const strip=pic==='example'?EXAMPLE:wordsText(pic)
  return {k,fin,needs,banner,baked,pic,exText,words,strip,place,badgeAt:x.badgeAt||'bottom',stripSize:x.stripSize||'m',stripAt:x.stripAt||'bottom',logoAt:x.logoAt||'tl',badgeSize:x.badgeSize||'m',brand:{logo:false,acc:false,social:false,...(x.brand||{})},block:!k?'tag':(banner==='add'&&!S.picture)?'nopic':null}
}
const wordsText=w=>w==='broker'?BROKER(cl().name):w==='general'?GENERAL:null
const KIND={mention:'Mentions finance',price:'Shows a price or rate: 4.6% APR',none:'Not finance'}
const bannerHtml=(cls='',price=false)=>`<svg viewBox="0 0 1080 205" class="block w-full ${cls}" role="img" aria-label="Example Finance banner"><rect width="1080" height="205" fill="#fff"/><path d="M0 0H200L285 205H0Z" fill="#155e75"/><path d="M1080 0H810L895 205H1080Z" fill="#155e75"/><text x="50" y="66" font-size="25" fill="#fff" font-family="Inter">Try our</text><text x="50" y="100" font-size="30" font-weight="600" fill="#fff" font-family="Inter">Calculator</text><rect x="50" y="130" width="140" height="42" rx="10" fill="#fbbf24"/><text x="120" y="158" font-size="20" font-weight="700" text-anchor="middle" font-family="Inter">CLICK HERE</text><text x="545" y="65" font-size="42" font-weight="700" text-anchor="middle" fill="#0f172a" font-family="Inter">${price?'FROM 4.6% APR':'FINANCE AVAILABLE'}</text><text x="545" y="110" font-size="28" font-weight="600" text-anchor="middle" fill="#b45309" font-family="Inter">Spread the cost with Example Finance</text><text x="545" y="165" font-size="14" text-anchor="middle" fill="#475569" font-family="Inter">${price?"Broker's own representative example, part of the picture they sent us.":"Broker's own small print, part of the picture they sent us."}</text><text x="985" y="100" font-size="30" font-weight="700" text-anchor="middle" fill="#fff" font-family="Inter">example</text><text x="985" y="130" font-size="20" text-anchor="middle" fill="#fff" font-family="Inter">finance</text></svg>`
const POS=[['tl','Top left'],['tc','Top middle'],['tr','Top right'],['ml','Middle left'],['mc','Middle'],['mr','Middle right'],['bl','Bottom left'],['bc','Bottom middle'],['br','Bottom right']]
const at=p=>`${{t:'top:4%',m:'top:50%',b:'bottom:4%'}[p[0]]};${{l:'left:4%',c:'left:50%',r:'right:4%'}[p[1]]};transform:translate(${p[1]==='c'?'-50%':'0'},${p[0]==='m'?'-50%':'0'})`
function design(a,mark=false){
  const g=gets(a), ring=mark?'outline outline-2 outline-green-500 -outline-offset-2':'',bs={s:2.5,m:3.2,l:4}[g.badgeSize]
  const strip=g.strip?`<div class="bg-[#0c1a2b] text-slate-200 text-center px-[3%] py-[2.4cqw] ${ring}" style="font-size:${{s:1.4,m:1.9,l:2.7}[g.stripSize]}cqw;line-height:1.35">${g.strip}</div>`:''
  const badges=g.brand.acc||g.brand.social?`<div class="flex flex-col items-center gap-[1cqw] bg-white py-[1.6cqw] ${ring}">${g.brand.acc?`<div class="flex gap-[3cqw] font-bold text-slate-700" style="font-size:${bs}cqw"><span>MCS</span><span>NAPIT</span><span>TrustMark</span></div>`:''}${g.brand.social?`<div class="flex gap-[3cqw] font-semibold text-slate-700" style="font-size:${bs}cqw"><span>★★★★★ 4.9 on Google</span><span>Trustpilot</span></div>`:''}</div>`:''
  return `<div class="w-full bg-white">${g.stripAt==='top'?strip:''}${g.badgeAt==='top'?badges:''}<div class="relative"><img src="${a.img}" alt="${a.t}" class="block w-full">${g.brand.logo?`<div class="absolute rounded bg-white/95 px-[3%] py-[1.5%] font-bold text-[#0f5132] ${ring}" style="${at(g.logoAt)};font-size:${bs*1.3}cqw">${cl().name}</div>`:''}</div>
  ${g.baked?bannerHtml():''}
  ${g.badgeAt==='bottom'?badges:''}
  ${g.stripAt==='bottom'?strip:''}
  ${g.banner==='add'?(S.picture?`<div class="${ring}">${bannerHtml()}</div>`:`<div class="bg-red-50 text-red-700 text-center py-[4cqw] font-semibold" style="font-size:3.4cqw">Their banner goes here: no picture yet</div>`):''}</div>`
}
function tile(a,w){return `<div class="${w} shrink-0 overflow-hidden rounded border border-slate-200" style="container-type:inline-size">${design(a)}</div>`}
const pill=(t,tone='g')=>`<span class="inline-flex items-center rounded-full px-2 py-0.5 text-xs font-medium ${{g:'bg-green-100 text-green-800',s:'bg-slate-100 text-slate-600',r:'bg-red-100 text-red-800',b:'bg-sky-100 text-sky-800'}[tone]}">${t}</span>`
const btn=(act,label,on)=>`<button type="button" data-act="${act}" class="${chip(on)}">${label}</button>`
function row(title,who,right,body=''){return `<div class="grid gap-x-4 gap-y-1.5 sm:grid-cols-[200px_1fr] py-3"><div><div class="text-sm font-semibold text-slate-900">${title}</div><div class="text-xs text-slate-500">${who}</div></div><div class="min-w-0 space-y-1.5 text-sm text-slate-700">${right}${body}</div></div>`}
const chips=(...b)=>`<div class="flex flex-wrap items-center gap-1.5">${b.join('')}</div>`
const quote=t=>`<p class="rounded bg-slate-50 px-2 py-1.5 text-xs text-slate-600">${t}</p>`
const tag=(t,c)=>`<span class="rounded-full px-2 py-0.5 text-xs font-medium ${{must:'bg-amber-100 text-amber-800',opt:'bg-slate-100 text-slate-600'}[c]}">${t}</span>`
const SHOWS={none:'Not a finance ad',mention:'Mentions finance, no figures',price:'Shows a rate: 4.6% APR'}
const SIZES=[['s','Small'],['m','Medium'],['l','Large']]
const tweak=(l,h)=>`<div class="flex flex-wrap items-center gap-1.5"><span class="w-16 shrink-0 text-xs text-slate-500">${l}</span>${h}</div>`
// Set on the creative, so it is read here, never picked. "Fix" says what it changes first.
function fromCreative(a,g){
  const pick=['none','mention','price'].map(k=>btn(`tag:${a.id}:${k}`,{none:'Not a finance ad',mention:'Mentions finance, no figures',price:'Shows a monthly price, rate or 0%'}[k],g.k===k))
  if(!g.k)return `<div class="my-3 rounded-lg border border-red-300 bg-red-50 p-3 space-y-2 text-sm text-red-900"><p><b>This creative was never marked as finance or not.</b> Set it now and it saves to the creative in the Library, so nobody is asked again.</p>${chips(...pick)}</div>`
  return `<div class="my-3 rounded-lg bg-slate-50 px-3 py-2 text-sm text-slate-700"><div class="flex flex-wrap items-center justify-between gap-2"><span><span class="text-slate-500">From the creative:</span> <b class="text-slate-900">${SHOWS[g.k]}</b>${g.baked&&g.fin?', with their banner already in the picture':''}</span><button data-act="fix" class="text-xs text-slate-500 underline">${S.fix?'Close':"That's wrong, fix the creative"}</button></div>${S.fix?`<div class="mt-2 space-y-2 border-t border-slate-200 pt-2"><p class="text-xs text-amber-800"><b>This changes the creative in the Library</b>, for every launch from now on, not just this one.</p>${chips(...pick)}${g.needs&&g.fin?chips(btn(`baked:${a.id}:${g.baked?'':'1'}`,'Their banner is already in the picture',g.baked)):''}</div>`:''}</div>`
}
// Everything here is about the ONE ad that is open.
function settings(a,copyMode=false){
  const g=gets(a),n=cl().name,b=(k,v,l,on)=>btn(`x:${a.id}:${k}:${v}`,l,on),top=fromCreative(a,g)
  if(!g.k)return top
  const need=(ok,t)=>`<li class="flex items-start gap-1.5 ${ok?'text-green-800':'text-red-700 font-semibold'}"><span>${ok?'✓':'✗'}</span><span>${t}</span></li>`
  let fin=''
  if(g.fin){
    const where=(p,t)=>[p&&'on the picture',t&&'in the ad text'].filter(Boolean).join(' and ')
    const list=g.k==='price'?[...(g.needs?[need(g.banner==='in'||S.picture,g.banner==='in'?'Their banner: already in the picture':S.picture?'Their banner: on the picture':"Their banner: not saved yet")]:[]),need(true,`Representative example: ${where(g.pic==='example',g.exText)}`),need(true,'Broker wording: in the ad text')]
      :g.needs?[need(g.banner==='in'||S.picture,g.banner==='in'?'Their banner: already in the picture':S.picture?'Their banner: on the picture':"Their banner: not saved yet")]
      :[need(true,`Finance wording: ${where(g.pic!=='none',g.words!=='none')}`)]
    const picture=g.needs?`${tag('Compulsory','must')}${g.banner==='in'?`<p>Their banner is already in this picture, so nothing is added.</p>`:S.picture?`<div class="w-52 rounded border border-slate-200 overflow-hidden">${bannerHtml()}</div><p class="text-xs text-slate-500">Their own banner, so our strip isn't used.</p>`:`<p class="text-red-700">Their banner isn't saved yet.</p><button data-act="tab:card" class="${GHOST}">Upload it on their client card</button>`}`
      :`${g.pic==='none'?`<p class="text-slate-500">No strip: the ${g.k==='price'?'example':'wording'} is in the ad text.</p>`:g.k==='price'?`<b>Representative example</b>${quote(EXAMPLE)}`:chips(b('pic','broker','Their broker wording',g.pic==='broker'),b('pic','general','Our general line',g.pic==='general'))}${g.strip?`<div class="space-y-1.5 rounded-lg bg-slate-50 p-2">${tweak('Size',SIZES.map(([k,l])=>b('stripSize',k,l,g.stripSize===k)).join(''))}${tweak('Position',b('stripAt','bottom','Bottom',g.stripAt==='bottom')+b('stripAt','top','Top',g.stripAt==='top'))}</div>`:''}`
    const text=g.k==='price'?`<div class="flex flex-wrap items-center gap-1.5">${tag('Compulsory','must')}<b>Their broker wording</b></div>${quote(BROKER(n))}${g.exText?`<div class="flex flex-wrap items-center gap-1.5">${tag('Compulsory','must')}<b>Representative example</b></div>`:`<p class="text-xs text-slate-500">The representative example is on the strip.</p>`}${g.exText?quote(EXAMPLE):''}`
      :`${g.needs?tag('Your choice','opt'):''}${!g.needs&&g.words==='none'?`<p class="text-slate-500">No wording here: it's on the strip.</p>`:chips(...(g.needs?[b('words','none','No wording',g.words==='none')]:[]),b('words','broker','Their broker wording',g.words==='broker'),b('words','general','Our general line',g.words==='general'))}${g.words!=='none'?quote(wordsText(g.words)):''}`
    const why=g.k==='price'?'This ad shows a rate, so it must have:':g.needs?'This ad mentions finance and they have their own banner, so it must have:':'This ad mentions finance, so it must have:'
    fin=`<div class="rounded-lg border ${g.block?'border-red-300':'border-slate-200'} p-3 space-y-3 text-sm"><div><h4 class="text-sm font-semibold text-slate-900">Finance</h4><p>${why}</p><ul class="mt-1 space-y-0.5">${list.join('')}</ul></div>
    ${g.needs?'':`<div class="rounded-lg bg-slate-50 p-2.5 space-y-1.5"><div class="flex flex-wrap items-center gap-2">${tag('Compulsory','must')}<b class="text-slate-900">Where does the ${g.k==='price'?'representative example':'finance wording'} go?</b></div>${chips(b('place','pic','On our strip',g.place==='pic'),b('place','text','In the ad text',g.place==='text'),b('place','both','Both',g.place==='both'))}</div>`}
    <div class="grid gap-3 sm:grid-cols-2"><div class="space-y-2 rounded-lg border border-slate-200 p-2.5"><div><div class="font-semibold text-slate-900">${g.needs?'On the picture: their banner':'On the picture: our finance strip'}</div><div class="text-xs text-slate-500">Drawn onto the creative</div></div>${picture}</div>
    <div class="space-y-2 rounded-lg border border-slate-200 p-2.5"><div><div class="font-semibold text-slate-900">In the ad text: finance wording</div><div class="text-xs text-slate-500">Added to the end of the words above the picture</div></div>${text}</div></div></div>`
  }else fin=`<p class="text-sm text-slate-500">No finance banner, strip or wording on this one.</p>`
  const br=g.brand
  const badges=`<div class="rounded-lg border border-slate-200 p-3 space-y-2 text-sm"><div class="flex flex-wrap items-center gap-2"><h4 class="text-sm font-semibold text-slate-900">On the picture: logos and badges</h4>${tag('Your choice','opt')}</div>${chips(...['logo','acc','social'].map(k=>btn(`xb:${a.id}:${k}`,{logo:'Their logo',acc:'Accreditations',social:'Reviews and social'}[k],br[k])))}${br.logo||br.acc||br.social?`<div class="space-y-1.5 rounded-lg bg-slate-50 p-2">${tweak('Size',SIZES.map(([k,l])=>b('badgeSize',k,l,g.badgeSize===k)).join(''))}${br.logo?tweak('Logo',`<div role="group" aria-label="Where the logo goes" style="display:grid;grid-template-columns:repeat(3,28px);gap:4px">${POS.map(([k,l])=>`<button type="button" data-act="x:${a.id}:logoAt:${k}" title="${l}" aria-label="${l}" aria-pressed="${g.logoAt===k}" style="height:20px" class="rounded border ${g.logoAt===k?'bg-green-500 border-green-500':'bg-white border-slate-300'}"></button>`).join('')}</div>`):''}${br.acc||br.social?tweak('Badges',b('badgeAt','bottom','Bottom',g.badgeAt==='bottom')+b('badgeAt','top','Top',g.badgeAt==='top')):''}<p class="text-xs text-slate-500">Colour version and which badges to show stay as they are today.</p></div>`:''}</div>`
  return `${top}<div class="space-y-3">${fin}${badges}</div>`
}
const BLOCK={tag:'Not set on creative',nopic:'Banner missing',wording:'Needs wording'}
function adList(){
  return `<nav aria-label="Ads in this launch" class="flex gap-2 overflow-x-auto pb-1">${ADS.map(a=>{const g=gets(a),on=S.preview===a.id,ok=S.ready[a.id]&&!g.block;return `<button data-act="preview:${a.id}" ${on?'aria-current="true"':''} class="flex w-28 shrink-0 flex-col gap-1.5 rounded-lg border p-2 text-left ${on?'border-green-500 ring-1 ring-green-500':'border-slate-200 hover:bg-slate-50'} bg-white"><span class="block h-24 overflow-hidden">${tile(a,'w-full')}</span><span class="text-xs font-semibold text-slate-900">${a.t}</span><span class="text-xs font-medium ${g.block?'text-red-700':ok?'text-green-800':'text-amber-800'}">${g.block?BLOCK[g.block]:ok?'✓ Ready to go':'Not checked yet'}</span></button>`}).join('')}</nav>`
}
function preview(){
  const a=ADS.find(x=>x.id===S.preview),g=gets(a),w=wordsText(g.words)
  const mark=t=>`<span class="rounded bg-green-100 px-0.5">${t}</span>`
  const frame={square:'',story:'aspect-[9/16]',land:'aspect-[1.91/1]'}[S.size]
  const narrow=a.r<1?'w-[30%]':g.baked||g.banner==='add'||g.strip?'w-[40%]':'w-[52%]'
  const pic=S.size==='square'?`<div style="container-type:inline-size">${design(a,true)}</div>`:`<div class="relative overflow-hidden ${frame}"><img src="${a.img}" alt="" class="absolute inset-0 h-full w-full object-cover blur-xl scale-110"><div class="absolute inset-0 flex items-center justify-center"><div class="${S.size==='story'?'w-full':narrow}" style="container-type:inline-size">${design(a,true)}</div></div></div>`
  return `<div class="rounded-lg border border-slate-200 bg-white p-3 space-y-2 lg:sticky lg:top-4"><div class="flex flex-wrap items-center justify-between gap-2"><div class="text-sm font-semibold text-slate-900">How ${a.t} goes out</div><span class="text-xs text-slate-500">Green = added by the Hub</span></div>
  <div class="flex flex-wrap gap-1.5">${btn('size:square','Feed',S.size==='square')}${btn('size:story','Story',S.size==='story')}${btn('size:land','Landscape',S.size==='land')}</div>
  <div class="rounded-lg border border-slate-200 overflow-hidden"><div class="p-3 text-sm text-slate-800 space-y-2"><div class="text-xs font-semibold text-slate-900">${cl().name} <span class="font-normal text-slate-500">Sponsored</span></div><p>Why are so many homeowners replacing their gas boilers? Thousands of pounds are now available towards a modern heat pump.</p>${g.exText?`<p class="text-xs">${mark(EXAMPLE)}</p>`:''}${w?`<p class="text-xs">${mark(w)}</p>`:''}</div>${pic}<div class="flex items-center justify-between gap-2 bg-slate-50 px-3 py-2 text-sm font-semibold text-slate-900">Get Up to £9,000 Towards a Heat Pump<span class="rounded bg-slate-200 px-2 py-1 text-xs">Apply now</span></div></div></div>`
}
const CHANGED=`<div class="mb-4 rounded-xl border border-sky-200 bg-sky-50 p-3 text-sm text-slate-800"><b>What changed in round 5</b><ul class="list-disc pl-5 mt-1 space-y-0.5"><li>You can no longer pick "nowhere" for compulsory wording. With no banner, you pick our strip, the ad text, or both.</li><li>The logo has its 9 positions back.</li><li>Badges can go at the top or the bottom.</li></ul></ul></div>`
const isReady=a=>S.ready[a.id]&&!gets(a).block
function launch(){
  const left=ADS.filter(a=>!isReady(a)),i=ADS.findIndex(a=>a.id===S.preview),a=ADS[i],g=gets(a),others=left.filter(x=>x!==a).length
  return CHANGED+`<div class="mb-3 flex flex-wrap items-center gap-1.5 text-xs text-slate-500">Try it as ${btn('client:banner','A client with their own banner',S.client==='banner')}${btn('client:plain','A client without one',S.client==='plain')}${S.client==='banner'?btn('pic:'+(S.picture?'':'1'),'Banner not saved yet',!S.picture):''}<button data-act="start" class="underline ml-1">Start again</button></div>
  <div class="rounded-xl border border-slate-200 bg-white p-4 sm:p-5 shadow-lg space-y-4"><div class="flex items-center justify-between"><h2 class="text-base font-semibold text-slate-900">Launch 6 ads</h2><span class="text-slate-400 text-xl leading-none">×</span></div>
  <div class="grid gap-3 sm:grid-cols-3"><label class="block"><span class="${LABEL}">Client</span><select class="${INPUT}" disabled><option>${cl().name}</option></select></label><label class="block"><span class="${LABEL}">Which campaign they go into</span><select class="${INPUT}" disabled><option>Heat pump leads</option></select></label><label class="block"><span class="${LABEL}">Which ad set</span><select class="${INPUT}" disabled><option>Homeowners 35 to 65</option></select></label></div>
  <div class="space-y-2"><div class="text-sm font-semibold text-slate-900">${6-left.length} of 6 ads checked and ready</div>${adList()}</div>
  <div class="grid gap-4 lg:grid-cols-[1fr_300px]"><section class="min-w-0 rounded-lg border border-slate-200 bg-white p-3"><div class="flex flex-wrap items-baseline justify-between gap-2"><h3 class="text-base font-semibold text-slate-900">${a.t}</h3><span class="text-xs text-slate-500">Ad ${i+1} of 6. Only this ad.</span></div>${settings(a)}
  <div class="mt-3 flex flex-wrap items-center justify-end gap-2 border-t border-slate-100 pt-3">${g.block?`<span class="text-sm text-red-700">${{tag:'Set what it shows first',nopic:'Their banner is missing',wording:'Add the wording it must have first'}[g.block]}</span>`:''}${isReady(a)?`<span class="text-sm font-semibold text-green-800">✓ Ready to go</span><button data-act="unready:${a.id}" class="${GHOST}">Untick</button>`:`<button class="${PRIMARY}" data-act="ready:${a.id}" ${g.block?'disabled':''}>${others?'Ready to go, next ad':'Ready to go'}</button>`}</div></section>${preview()}</div>
  <div class="rounded-lg border border-dashed border-slate-300 p-3 text-xs text-slate-500">Main ad text, headlines, where it sends people and what happens once Meta approves: the same as today.</div>
  ${S.sent?`<div class="rounded-lg border border-green-200 bg-green-50 px-3 py-2 text-sm text-green-900">Meta is checking all 6, with everything above added. Nothing is live.</div>`:left.length?`<div role="alert" class="rounded-lg border border-amber-300 bg-amber-50 px-3 py-2 text-sm text-amber-900"><b>You can't launch yet. Still to check:</b> ${left.map(a=>a.t).join(', ')}.</div>`:''}
  <div class="flex flex-wrap items-center gap-2"><button data-act="send" class="${PRIMARY}" ${left.length||S.sent?'disabled':''}>Check all 6 with Meta</button><button class="${GHOST}">Cancel</button></div></div>`
}
function card(){
  const c=S.card
  return `<p class="mb-3 text-sm text-slate-600">Client card, Finance. One new part, number 3. The rest of the box stays as it is.</p><section class="rounded-2xl border border-slate-200 bg-white"><div class="flex items-center justify-between border-b border-slate-100 px-4 py-3"><h3 class="text-sm font-semibold text-slate-900">Finance</h3>${pill('Approved by them')}</div><div class="p-4 space-y-4">
  <div class="rounded-xl border border-slate-200 p-3 opacity-60"><div class="text-sm font-semibold text-slate-900">1. Legal statement</div><p class="text-xs text-slate-500">${BROKER('Example Heating')}</p></div>
  <div class="rounded-xl border border-slate-200 p-3 opacity-60"><div class="text-sm font-semibold text-slate-900">2. Representative example</div><p class="text-xs text-slate-500">4.6% APR over 10 years, no deposit</p></div>
  <div class="rounded-xl border-2 border-green-500 p-3 space-y-3"><div><div class="text-sm font-semibold text-slate-900">3. Finance banner</div><p class="text-xs text-slate-500">Optional. Most clients don't have one and get our finance strip instead. Add one here and it replaces our strip on their finance ads.</p></div>
  <div class="flex flex-wrap items-center gap-1.5 text-sm">Do they have their own banner? ${btn('card:needs:1','Yes',c.needs)}${btn('card:needs:','No',!c.needs)}</div>
  ${c.needs?`<div class="space-y-1.5"><div class="text-xs font-semibold text-slate-500">The banner picture</div>${c.up?`<div class="max-w-md overflow-hidden rounded border border-slate-200">${bannerHtml()}</div><div class="flex gap-2"><button class="${GHOST}">Replace</button><button data-act="card:up:" class="${GHOST}">Remove</button></div>`:`<button data-act="card:up:1" class="${GHOST}">Upload the banner they sent</button><p class="text-xs text-red-700">Until it's here, their finance ads can't launch.</p>`}</div>
  <p class="text-xs text-slate-500">Upload it once. It then goes under the picture on all their finance ads, in the Hub and in Claude. If they'd rather add it themselves, the Finance part of their portal saves to this same place.</p>`:`<p class="text-xs text-slate-500">They get our finance strip when an ad needs one.</p>`}</div>
  <div class="rounded-xl border border-dashed border-amber-400 bg-amber-50/40 p-3 space-y-1.5"><div class="flex flex-wrap items-center gap-2 text-sm font-semibold text-slate-900">4. Words their broker bans <span class="rounded-full bg-amber-100 px-2 py-0.5 text-xs font-medium text-amber-800">Optional, your call</span></div><input class="${INPUT}" value="check your eligibility, flexible, low, affordable" aria-label="Banned words"><p class="text-xs text-slate-600">Just for this client. At launch the Hub would show you if the post says one of these. It warns, it never stops you.</p></div>
  <button class="${PRIMARY}">Save</button></div></section>`
}
function claude(){
  const u=t=>`<div class="ml-auto w-fit max-w-[80%] rounded-2xl bg-slate-200 px-4 py-2 text-sm text-slate-900">${t}</div>`
  const keep=S;S=fresh();const five=ADS.slice(0,5)
  const rows=five.map(a=>{const g=gets(a),on=g.banner==='add'?'Their banner (compulsory)':g.banner==='in'?'Nothing (banner already in it)':'Nothing',p=g.k==='price'?'Representative example + broker wording (compulsory)':g.k==='mention'?'Nothing (your choice)':'Nothing';return `<tr><td class="py-1.5 pr-3 font-medium text-slate-900">${a.t}</td><td class="pr-3">${{mention:'Mentions finance',price:'Shows 4.6% APR',none:'Not finance'}[g.k]}</td><td class="pr-3">${on}</td><td>${p}</td></tr>`}).join('')
  const pics=five.map(a=>tile(a,'w-28')).join('');S=keep
  return `<p class="mb-3 text-sm text-slate-600">Same rules and same names as the Hub, ad by ad.</p><div class="rounded-2xl border border-slate-200 bg-white p-4 sm:p-6 space-y-4">${u('Launch these 5 heat pump ads for Example Heating')}
  <div class="space-y-3 text-sm text-slate-800"><p><b>Example Heating, campaign "Heat pump leads", 5 ads.</b> Nothing is live yet. They have their own finance banner, so it goes on their finance ads and our strip stays off.</p><div class="overflow-x-auto"><table class="w-full text-left text-sm"><thead class="border-b border-slate-200 text-xs text-slate-500"><tr><th class="py-1.5 pr-3">Ad</th><th class="pr-3">What it shows</th><th class="pr-3">Added to the picture</th><th>Added to the ad text</th></tr></thead><tbody class="divide-y divide-slate-100">${rows}</tbody></table></div><p>Logos and badges: off. Tell me which ads you want them on.</p><p>Here are the finished pictures:</p><div class="flex flex-wrap gap-2">${pics}</div><p><b>Nothing goes to Meta until you've said yes to all 5. Are they all ready, or is there anything to change?</b></p></div>
  ${u('Put the logo on 112, and add their broker wording to the ad text on 108')}<div class="text-sm text-slate-800"><p>Done: the logo is on Heat pump 112, and their broker wording is at the end of the ad text on Heat pump 108. The other 3 are the same. Here are the two new pictures and texts. Are all 5 ready for Meta to check, switched off?</p></div></div>`
}
function hand(){
  const a=ADS.find(x=>x.id===S.preview),g=gets(a),t=[g.exText?EXAMPLE:null,wordsText(g.words)].filter(Boolean).join(' ')
  return `<p class="mb-3 text-sm text-slate-600">When you make an ad yourself in Ads Manager, you get the same box. Anything for the picture comes on the download. Anything for the ad text is there to copy.</p><div class="grid gap-4 lg:grid-cols-[1fr_320px]"><div class="space-y-4"><section class="rounded-lg border border-slate-200 bg-white p-3"><h3 class="text-base font-semibold text-slate-900">${a.t}</h3>${settings(a,true)}</section><section class="rounded-lg border border-slate-200 bg-white p-3 space-y-2"><h3 class="text-sm font-semibold text-slate-900">Paste this at the end of the ad text</h3><p class="rounded bg-slate-50 px-2 py-1.5 text-sm">${t||'Nothing to paste for this ad.'}</p>${t?`<button class="${GHOST}">Copy</button>`:''}<div><button class="${PRIMARY}">Download all sizes, with everything on</button></div></section></div>${preview()}</div>`
}
function today(){
  const li=(h,t)=>`<li class="py-2.5"><div class="text-sm font-semibold text-slate-900">${h}</div><div class="text-sm text-slate-600">${t}</div></li>`
  return `<div class="grid gap-4 lg:grid-cols-2"><section class="rounded-2xl border border-slate-200 bg-white p-4"><h2 class="text-base font-semibold text-slate-900">What you're asked today, for every single ad</h2><ol class="divide-y divide-slate-100">
  ${li('Finance','What the picture says. Then, for a price ad, where the example goes. For an ad that only mentions finance, which of three wordings and which of two places.')}
  ${li('Logo','On or off, 9 positions, 3 sizes, 3 colour versions.')}${li('Accreditations','On or off, which ones, 3 sizes, 3 line-ups.')}${li('Reviews and social','On or off, which ones, 3 sizes, 3 line-ups.')}${li('The badge strip','Top or bottom, light or dark.')}${li('Then','"Use these on all", and scroll down to find out what was added to the post.')}</ol><p class="pt-2 text-sm text-slate-600">With 6 ads you go through that 6 times, one ad at a time, with no view of them all together.</p></section>
  <section class="rounded-2xl border border-slate-200 bg-white p-4"><h2 class="text-base font-semibold text-slate-900">Where it clashes</h2><ul class="divide-y divide-slate-100">
  ${li("There's nowhere for a client's own banner",'It has to be built into the design by hand, so every design needs a second copy.')}
  ${li('"Use these on all" can wipe a price ad\'s example','Tested: press it on an ad with no finance and the representative example comes off the price ads too, with no warning.')}
  ${li('"In the primary text" loses the example','Tested: move a price ad\'s example from the picture to the post and it goes on neither. Claude does this part correctly.')}
  ${li('The post summary only shows the first ad\'s wording','Even when the ads have different wording.')}
  ${li('Three things all look like "a banner"','The finance strip, the accreditation strip and the reviews and social strip each sit in a different box with different names.')}
  ${li('Ads made by hand','The wording has to be pasted in yourself, and the box says so in small print.')}</ul></section></div>`
}
const TABS=[['launch','1. The launch window'],['card','2. Their client card'],['claude','3. In Claude'],['hand','4. Ads made by hand'],['today',"5. What's confusing today"]]
const VIEW={launch,card,claude,hand,today}
function draw(){document.getElementById('tabs').innerHTML=TABS.map(([k,l])=>`<button data-act="tab:${k}" class="rounded-lg px-3 py-1.5 text-sm font-medium ${S.tab===k?'bg-white text-slate-900':'bg-hub-700 text-slate-200 hover:bg-hub-600'}">${l}</button>`).join('');document.getElementById('board').innerHTML=VIEW[S.tab]()}
document.addEventListener('click',e=>{const b=e.target.closest('[data-act]');if(!b)return;const [k,x,y,z]=b.dataset.act.split(':');const ex=id=>(S.ex[id]||={})
  if(k!=='preview'&&k!=='size'&&k!=='send')S.sent=false
  if(k==='tab'){S.tab=x;S.fix=false;scrollTo(0,0)};if(k==='client'){S.client=x;S.ex={};S.ready={};S.picture=true};if(k==='pic'){S.picture=!!x;S.ready={}}
  if(k==='preview'){S.preview=x;S.fix=false};if(k==='size')S.size=x;if(k==='fix')S.fix=!S.fix
  if(k==='x'){ex(x)[y]=y==='exText'?!!z:z;S.ready[x]=false};if(k==='xb'){const g=gets(ADS.find(i=>i.id===x));ex(x).brand={...g.brand,[y]:!g.brand[y]};S.ready[x]=false}
  if(k==='tag'){S.tags[x]=y;S.ready[x]=false;delete S.ex[x]};if(k==='baked'){S.baked[x]=!!y;S.ready[x]=false}
  if(k==='ready'){S.ready[x]=true;S.fix=false;const i=ADS.findIndex(a=>a.id===x),nx=[...ADS.slice(i+1),...ADS.slice(0,i)].find(a=>!isReady(a));if(nx)S.preview=nx.id};if(k==='unready')S.ready[x]=false
  if(k==='send')S.sent=true;if(k==='start')S=fresh();if(k==='card')S.card[x]=!!y
  draw()})
draw()
