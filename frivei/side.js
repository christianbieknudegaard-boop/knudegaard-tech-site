const $=i=>document.getElementById(i),ro=matchMedia('(prefers-reduced-motion:reduce)').matches
if(ro)document.querySelector('.helt video').pause(),document.querySelector('.helt video').removeAttribute('autoplay')
// Opplesing der ordet som leses, markeres
const les=$('les'),lyd=$('lyd'),film=$('laerer'),kn=$('spill'),tekst=les.textContent;let i=-1,ramme
const merk=n=>{if(n===i)return;i=n;if(n<0){les.textContent=tekst;return}const[,a,l]=ORD[n],m=document.createElement('mark');m.textContent=tekst.slice(a,a+l);les.replaceChildren(tekst.slice(0,a),m,tekst.slice(a+l))}
const tikk=()=>{let n=-1;for(const[t]of ORD){if(t>lyd.currentTime+.04)break;n++}merk(Math.max(0,n));ramme=requestAnimationFrame(tikk)}
const stopp=()=>{lyd.pause();lyd.currentTime=0;cancelAnimationFrame(ramme);merk(-1);kn.textContent=M.lytt;if(film){film.pause();film.currentTime=Math.max(0,(film.duration||1)-.05)}}
kn.onclick=async()=>{if(!lyd.paused)return stopp();try{await lyd.play()}catch{return}kn.textContent=M.stopp;if(film&&!ro){film.currentTime=START+lyd.currentTime;film.play()}tikk()}
lyd.onended=stopp
document.querySelectorAll('.prikk').forEach(b=>b.onclick=()=>{$('ark').dataset.bunn=b.dataset.b;document.querySelectorAll('.prikk').forEach(x=>x.setAttribute('aria-pressed',x===b))})
$('storre').onclick=e=>e.currentTarget.setAttribute('aria-pressed',$('ark').classList.toggle('stort'))
// Krysset: den røde kommer fra høyre og skal først
const bla=$('bla'),rod=$('rod'),si=t=>$('kmeld').textContent=t;let kjort=false
rod.onclick=()=>{if(kjort)return;kjort=true;rod.classList.add('kjor');rod.classList.remove('vent');rod.disabled=true;si(M.sa)}
bla.onclick=()=>{if(!kjort){bla.classList.remove('stans');void bla.offsetWidth;bla.classList.add('stans');rod.classList.add('vent');return si(M.feil)}bla.classList.add('kjor');bla.disabled=true;si(M.rett);$('igjen').hidden=false}
$('igjen').onclick=()=>{kjort=false;for(const b of[bla,rod]){b.classList.remove('kjor','stans','vent');b.disabled=false}$('igjen').hidden=true;si(M.start);rod.focus({preventScroll:true})}
