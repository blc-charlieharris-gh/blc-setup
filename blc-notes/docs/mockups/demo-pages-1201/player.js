// Video player: YouTube cards open in a pop-up on localhost / installrhub.com (new tab anywhere else),
// portrait clips ([data-clip]) play our own file. Same as the Inside pages.
(function(){
const inline=/localhost|127\.0\.0\.1|installrhub\.com/.test(location.hostname);
const m=document.getElementById('modal'),box=document.getElementById('box');
function close(){m.classList.remove('on');box.innerHTML='';box.className='box'}
document.addEventListener('click',e=>{
  const c=e.target.closest('[data-clip]');
  if(c){e.preventDefault();box.className='box tall';box.innerHTML=`<video src="${c.dataset.clip}" controls autoplay playsinline></video>`;m.classList.add('on');return}
  const t=e.target.closest('[data-v]');
  if(t&&inline){e.preventDefault();box.innerHTML=`<iframe src="https://www.youtube-nocookie.com/embed/${t.dataset.v}?autoplay=1&rel=0" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen title="Video"></iframe>`;m.classList.add('on');return}
  if(e.target===m||e.target.closest('.x'))close();
});
document.addEventListener('keydown',e=>{if(e.key==='Escape')close()});
})();
