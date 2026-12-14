/* ONG Happy Mum's — script commun à toutes les pages */
{
const menuBtn=document.getElementById('menuBtn'),nav=document.getElementById('navlinks');
if(menuBtn&&nav){
 const BP=1080; /* même seuil que la feuille de style (max-width:1080px) */
 const setState=open=>{nav.classList.toggle('open',open);menuBtn.setAttribute('aria-expanded',String(open));menuBtn.setAttribute('aria-label',open?'Fermer le menu':'Ouvrir le menu');menuBtn.textContent=open?'×':'☰';document.body.classList.toggle('menu-open',open)};
 const close=(back)=>{if(!nav.classList.contains('open'))return;setState(false);if(back)menuBtn.focus()};
 menuBtn.addEventListener('click',()=>{const open=!nav.classList.contains('open');setState(open);if(open){const f=nav.querySelector('a,button');if(f)f.focus()}});
 addEventListener('keydown',e=>{if(e.key==='Escape')close(true)});
 addEventListener('resize',()=>{if(innerWidth>BP)close(false)});
}
/* Apparition douce des blocs */
const els=document.querySelectorAll('.reveal');
if('IntersectionObserver' in window){
 const io=new IntersectionObserver(en=>en.forEach(x=>{if(x.isIntersecting){x.target.classList.add('visible');io.unobserve(x.target)}}),{threshold:.12});
 els.forEach(el=>io.observe(el));
}else els.forEach(el=>el.classList.add('visible'));
/* Formulaire de contact : envoi réel via Netlify Forms.
   Le message de confirmation ne s'affiche que si le serveur répond OK. */
const form=document.getElementById('contactForm');
if(form){
 const status=document.getElementById('formStatus'),btn=form.querySelector('button[type=submit]');
 const sujet=new URLSearchParams(location.search).get('sujet');
 if(sujet){const sel=form.querySelector('#subject');[...sel.options].forEach(o=>{if(o.value===sujet||o.text===sujet)sel.value=o.value})}
 const say=(cls,html)=>{status.className='form-status '+cls;status.innerHTML=html};
 form.addEventListener('submit',async e=>{
  e.preventDefault();
  if(!form.checkValidity()){form.reportValidity();return}
  btn.disabled=true;const label=btn.innerHTML;btn.textContent='Envoi en cours…';status.className='form-status';
  try{
   const res=await fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams(new FormData(form)).toString()});
   if(!res.ok)throw new Error(res.status);
   form.reset();
   say('ok',"<b>Merci, votre message a bien été envoyé.</b> L'équipe Happy Mum's vous répondra par e-mail.");
  }catch(err){
   say('err',"<b>Le message n'a pas pu être envoyé.</b> Vérifiez votre connexion et réessayez, ou écrivez-nous sur <a href=\"https://wa.me/message/XBW374TYVRKBL1\" target=\"_blank\" rel=\"noopener noreferrer\">WhatsApp</a> (+225 07 13 51 26 98).");
  }finally{btn.disabled=false;btn.innerHTML=label}
 });
}
/* Année du pied de page */
document.querySelectorAll('[data-year]').forEach(n=>n.textContent=new Date().getFullYear());
}
/* Filtres de la page Actualités (année et thème) */
(function(){
 const box=document.getElementById('newsFilters'),grid=document.getElementById('newsGrid');
 if(!box||!grid)return;
 box.hidden=false;
 const cards=[...grid.querySelectorAll('.news-card')],count=document.getElementById('nfCount'),empty=document.getElementById('nfEmpty');
 let year='',theme='';
 function apply(){
  let n=0;
  cards.forEach(c=>{const ok=(!year||c.dataset.fy===year)&&(!theme||c.dataset.ft===theme);c.hidden=!ok;if(ok){n++;c.classList.add('visible')}});
  count.textContent=n+(n>1?' récits':' récit');
  empty.hidden=n>0;
 }
 function set(attr,val){
  box.querySelectorAll('.nf-btn['+attr+']').forEach(b=>{const on=b.getAttribute(attr)===val;b.classList.toggle('is-active',on);b.setAttribute('aria-pressed',on)});
 }
 box.addEventListener('click',e=>{
  const b=e.target.closest('.nf-btn');if(!b)return;
  if(b.hasAttribute('data-fy')){year=b.dataset.fy;set('data-fy',year)}
  else{theme=b.dataset.ft;set('data-ft',theme)}
  apply();
 });
 document.getElementById('nfReset').addEventListener('click',()=>{year='';theme='';set('data-fy','');set('data-ft','');apply()});
 apply();
})();
/* Vidéo d'accueil : lue une fois sans le son, puis elle se range. Bouton Fermer, et « Revoir » dans le hero */
(function(){
 const v=document.getElementById('welcomeVideo');if(!v)return;
 const sec=v.closest('.welcome-video'),play=document.getElementById('wvPlay'),sound=document.getElementById('wvSound'),close=document.getElementById('wvClose'),reopen=document.getElementById('wvReopen');
 const reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
 let seen=false;try{seen=sessionStorage.getItem('hmWvClosed')==='1'}catch(e){}
 function ui(){
  const p=!v.paused;play.textContent=p?'❚❚':'▶';play.setAttribute('aria-label',p?'Mettre la vidéo en pause':'Lire la vidéo');
  sound.innerHTML=v.muted?'🔇 <span>Activer le son</span>':'🔊 <span>Couper le son</span>';sound.setAttribute('aria-label',v.muted?'Activer le son':'Couper le son');
 }
 function hide(instant){
  v.pause();try{sessionStorage.setItem('hmWvClosed','1')}catch(e){}
  if(reopen)reopen.hidden=false;
  if(instant||reduce||!reopen||!window.requestAnimationFrame){sec.hidden=true;return}
  const frame=sec.querySelector('.wv-frame'),r=frame.getBoundingClientRect(),h=sec.offsetHeight;
  const b=reopen.getBoundingClientRect(),tx=b.left,ty=b.top-h;          /* position du bouton une fois la vidéo rangée */
  const clone=frame.cloneNode(true);clone.querySelectorAll('video').forEach(x=>{x.removeAttribute('id');x.pause()});
  try{const cv=clone.querySelector('video');cv.currentTime=v.currentTime}catch(e){}
  clone.classList.add('wv-flying');Object.assign(clone.style,{left:r.left+'px',top:r.top+'px',width:r.width+'px',height:r.height+'px'});
  document.body.appendChild(clone);
  sec.style.height=h+'px';sec.offsetHeight;sec.classList.add('wv-closing');sec.style.height='0px';
  requestAnimationFrame(()=>requestAnimationFrame(()=>{
   const sc=Math.max(b.height/r.height,.06);
   clone.style.transform=`translate(${tx-r.left}px,${ty-r.top}px) scale(${sc})`;clone.style.opacity='0';clone.style.borderRadius='999px';
  }));
  setTimeout(()=>{clone.remove();sec.hidden=true;sec.classList.remove('wv-closing');sec.style.height='';reopen.classList.add('wv-arrive');setTimeout(()=>reopen.classList.remove('wv-arrive'),1200)},720);
 }
 function show(){
  sec.hidden=false;if(reopen)reopen.hidden=true;v.currentTime=0;v.muted=false;
  sec.scrollIntoView({behavior:reduce?'auto':'smooth',block:'center'});v.play().catch(()=>{v.muted=true;v.play().catch(()=>{})});ui();
 }
 if(seen){hide(true)}else if(!reduce){v.play().catch(()=>{})}
 play.addEventListener('click',()=>{v.dataset.user='1';v.paused?v.play().catch(()=>{}):v.pause()});
 sound.addEventListener('click',()=>{v.muted=!v.muted;if(!v.muted&&v.paused)v.play().catch(()=>{});ui()});
 close.addEventListener('click',()=>hide(false));
 if(reopen)reopen.addEventListener('click',show);
 v.addEventListener('ended',()=>setTimeout(()=>hide(false),1200));
 v.addEventListener('play',ui);v.addEventListener('pause',ui);
 if('IntersectionObserver' in window){new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting&&!v.paused&&v.muted)v.pause();else if(e.isIntersecting&&v.paused&&v.muted&&!reduce&&!v.dataset.user&&!v.ended&&!sec.hidden)v.play().catch(()=>{})}),{threshold:.25}).observe(v)}
 ui();
})();
