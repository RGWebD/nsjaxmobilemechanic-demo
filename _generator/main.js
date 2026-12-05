(()=>{
const $=(s,c=document)=>c.querySelector(s),$$=(s,c=document)=>[...c.querySelectorAll(s)];
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
// intro: once per session, home only
const intro=$('#intro');
if(intro){let seen=false;try{seen=sessionStorage.getItem('nsjIntro')}catch(e){}
 if(seen||RM){intro.remove()}else{try{sessionStorage.setItem('nsjIntro','1')}catch(e){}
  const end=()=>{intro.classList.add('done');setTimeout(()=>intro.remove(),900);document.removeEventListener('keydown',esc)};
  const esc=e=>{if(e.key==='Escape')end()};document.addEventListener('keydown',esc);intro.addEventListener('click',end);setTimeout(end,2900)}}
// header + progress + parallax var
const hdr=$('.hdr'),bar=$('.mbar'),prog=$('.progress');
const onScroll=()=>{const y=scrollY,h=document.documentElement.scrollHeight-innerHeight;
 hdr&&hdr.classList.toggle('sc',y>30);bar&&bar.classList.toggle('show',y>420);
 prog&&prog.style.setProperty('--sp',h>0?(y/h).toFixed(4):0);
 $$('.ctaband').forEach(c=>{const r=c.getBoundingClientRect();const p=1-(r.top+r.height/2)/innerHeight;c.style.setProperty('--p',Math.max(-1,Math.min(1,p)).toFixed(3))})};
addEventListener('scroll',onScroll,{passive:true});onScroll();
// mobile menu
const bg=$('.burger'),mn=$('#mnav');
if(bg&&mn){bg.addEventListener('click',()=>{const o=bg.getAttribute('aria-expanded')==='true';bg.setAttribute('aria-expanded',!o);mn.hidden=o;document.body.style.overflow=o?'':'hidden'});
 addEventListener('keydown',e=>{if(e.key==='Escape'&&!mn.hidden){bg.click();bg.focus()}})}
// dropdown
$$('.dd').forEach(d=>{const b=$('.dd-btn',d);b.addEventListener('click',e=>{e.stopPropagation();const o=d.classList.toggle('open');b.setAttribute('aria-expanded',o)});
 document.addEventListener('click',e=>{if(!d.contains(e.target)){d.classList.remove('open');b.setAttribute('aria-expanded','false')}});
 d.addEventListener('keydown',e=>{if(e.key==='Escape'){d.classList.remove('open');b.setAttribute('aria-expanded','false');b.focus()}})});
// split headings
$$('.split').forEach(h=>{if(h.dataset.done)return;h.dataset.done=1;const walk=n=>{[...n.childNodes].forEach(c=>{if(c.nodeType===3){const f=document.createDocumentFragment();c.textContent.split(/(\s+)/).forEach(t=>{if(!t)return;if(/^\s+$/.test(t)){f.appendChild(document.createTextNode(t))}else{const s=document.createElement('span');s.className='w';s.textContent=t;f.appendChild(s)}});c.replaceWith(f)}else if(c.nodeType===1)walk(c)})};walk(h);
 $$('.w',h).forEach((w,i)=>w.style.transitionDelay=(i*55)+'ms');requestAnimationFrame(()=>setTimeout(()=>h.classList.add('go'),intro&&document.body.contains(intro)?2300:80))});
// reveals
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
$$('[data-r]').forEach((el,i)=>{el.style.transitionDelay=((i%3)*90)+'ms';io.observe(el)});
// counters
const co=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;co.unobserve(e.target);const el=e.target,to=parseFloat(el.dataset.count),d=+el.dataset.dec||0;if(RM){el.textContent=to.toFixed(d);return}
 const t0=performance.now(),dur=1400;const step=t=>{const k=Math.min(1,(t-t0)/dur),v=to*(1-Math.pow(1-k,3));el.textContent=v.toFixed(d);if(k<1)requestAnimationFrame(step);else el.textContent=to.toFixed(d)};requestAnimationFrame(step)}),{threshold:.4});
$$('[data-count]').forEach(el=>co.observe(el));
// dispatch clock (America/New_York)
const dps=$$('[data-dispatch]');
if(dps.length){const tick=()=>{const now=new Date();const f=new Intl.DateTimeFormat('en-US',{timeZone:'America/New_York',hour:'numeric',minute:'2-digit',weekday:'long',hour12:true}).formatToParts(now);const g=k=>(f.find(p=>p.type===k)||{}).value||'';
 dps.forEach(d=>{$('[data-hh]',d).textContent=g('hour');$('[data-mm]',d).textContent=g('minute');$('[data-ap]',d).textContent=g('dayPeriod');$('[data-day]',d).textContent=g('weekday')})};tick();setInterval(tick,10000)}
// symptom dash
$$('[data-sym]').forEach(w=>{const tabs=$$('[role=tab]',w),pin=$('.cpin',w);let auto=null,touched=false;
 const sel=(t,focus)=>{tabs.forEach(x=>{const on=x===t;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;$('#'+x.getAttribute('aria-controls')).hidden=!on});
  const [px,py]=t.dataset.pin.split(',');pin&&pin.setAttribute('transform',`translate(${px} ${py})`);
  w.removeAttribute('data-brake');void w.offsetWidth;w.setAttribute('data-brake','');if(focus)t.focus()};
 tabs.forEach((t,i)=>{t.addEventListener('click',()=>{touched=true;clearInterval(auto);sel(t)});
  t.addEventListener('keydown',e=>{let j=null;if(e.key==='ArrowRight'||e.key==='ArrowDown')j=(i+1)%tabs.length;if(e.key==='ArrowLeft'||e.key==='ArrowUp')j=(i-1+tabs.length)%tabs.length;if(e.key==='Home')j=0;if(e.key==='End')j=tabs.length-1;if(j!==null){e.preventDefault();touched=true;clearInterval(auto);sel(tabs[j],true)}})});
 if(!RM){const vo=new IntersectionObserver(es=>es.forEach(e=>{clearInterval(auto);if(e.isIntersecting&&!touched){auto=setInterval(()=>{const k=tabs.findIndex(x=>x.getAttribute('aria-selected')==='true');sel(tabs[(k+1)%tabs.length])},3800)}}),{threshold:.4});vo.observe(w);
  w.addEventListener('pointerenter',()=>clearInterval(auto));w.addEventListener('focusin',()=>clearInterval(auto))}});
// tilt
if(!RM&&matchMedia('(hover:hover)').matches){$$('.tilt').forEach(c=>{c.addEventListener('pointermove',e=>{const r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;c.style.transform=`perspective(900px) rotateX(${(-y*5).toFixed(2)}deg) rotateY(${(x*6).toFixed(2)}deg) translateY(-3px)`});c.addEventListener('pointerleave',()=>c.style.transform='')});
 $$('[data-mag]').forEach(b=>{b.addEventListener('pointermove',e=>{const r=b.getBoundingClientRect();b.style.transform=`translate(${((e.clientX-r.left)/r.width-.5)*8}px,${((e.clientY-r.top)/r.height-.5)*8}px)`});b.addEventListener('pointerleave',()=>b.style.transform='')})}
// sms links: iOS uses &body
const iOS=/iP(hone|ad|od)/.test(navigator.userAgent);
const smsHref=body=>`sms:+19049344230${body?(iOS?'&':'?')+'body='+encodeURIComponent(body):''}`;
const f=$('.smsform');if(f){f._build=()=>{const v=n=>(f.elements[n].value||'').trim();const lines=[`Hi, I need a mobile mechanic.`,v('nm')&&`Name: ${v('nm')}`,v('veh')&&`Vehicle: ${v('veh')}`,`Service: ${v('sv')}`,v('loc')&&`Location: ${v('loc')}`,v('msg')&&`What it's doing: ${v('msg')}`].filter(Boolean);return smsHref(lines.join('\n'))};
 f.addEventListener('submit',e=>{e.preventDefault();location.href=f._build()})}
// lightbox
const lb=$('.tlb');if(lb){const items=$$('.gi'),im=$('img',lb);let k=0,last=null;
 const show=i=>{k=(i+items.length)%items.length;im.src=items[k].dataset.full;im.alt=items[k].dataset.alt};
 const open=i=>{last=document.activeElement;show(i);lb.hidden=false;document.body.style.overflow='hidden';$('.tlb-x',lb).focus()};
 const close=()=>{lb.hidden=true;document.body.style.overflow='';im.removeAttribute('src');last&&last.focus()};
 items.forEach((b,i)=>b.addEventListener('click',()=>open(i)));$('.tlb-x',lb).onclick=close;$('.tlb-p',lb).onclick=()=>show(k-1);$('.tlb-n',lb).onclick=()=>show(k+1);
 lb.addEventListener('click',e=>{if(e.target===lb)close()});
 addEventListener('keydown',e=>{if(lb.hidden)return;if(e.key==='Escape')close();if(e.key==='ArrowLeft')show(k-1);if(e.key==='ArrowRight')show(k+1);if(e.key==='Tab'){const f=$$('button',lb);const a=f.indexOf(document.activeElement);e.preventDefault();f[(a+(e.shiftKey?-1:1)+f.length)%f.length].focus()}});
 let sx=null;lb.addEventListener('touchstart',e=>sx=e.touches[0].clientX,{passive:true});lb.addEventListener('touchend',e=>{if(sx===null)return;const dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>40)show(k+(dx<0?1:-1));sx=null})}
// demo tab
const dm=$('.demo');if(dm){try{if(sessionStorage.getItem('nsjDemoX'))dm.remove()}catch(e){}$('.demo-x',dm)&&$('.demo-x',dm).addEventListener('click',()=>{dm.remove();try{sessionStorage.setItem('nsjDemoX','1')}catch(e){}})}
})();
