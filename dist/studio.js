'use strict';
const el=id=>document.getElementById(id);
let selected='',audio,sound=false;
const seats=['1A',...['2','3','4','5'].flatMap(row=>['A','B','C'].map(letter=>row+letter))];
function chime(freq=440){if(!sound||!audio)return;const t=audio.currentTime,o=audio.createOscillator(),g=audio.createGain();o.type='sine';o.frequency.setValueAtTime(freq,t);o.frequency.exponentialRampToValueAtTime(freq*1.45,t+.14);g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(.065,t+.016);g.gain.exponentialRampToValueAtTime(.0001,t+.24);o.connect(g);g.connect(audio.destination);o.start();o.stop(t+.25);}
el('sound').onclick=async()=>{try{audio??=new AudioContext();await audio.resume();sound=!sound;el('sound').textContent='♫  Sound '+(sound?'on':'off');el('sound').setAttribute('aria-pressed',sound);chime();}catch{el('sound').textContent='Sound unavailable';}};
el('issue').onclick=()=>{el('passSeat').textContent=selected;el('pass').showModal();chime(570);};el('close').onclick=()=>el('pass').close();
const vista=el('vista'),vc=vista.getContext('2d'),travel=el('travel');
const phonePortrait = matchMedia('(max-width: 700px) and (orientation: portrait)');
function selectRoadView() {
 const source = phonePortrait.matches ? 'road-portrait.webp' : 'road.webp';
 if (roadImage.getAttribute('src') !== source) roadImage.src = source;
}
phonePortrait.addEventListener('change', () => { if(el('windowView').open) selectRoadView(); });
const roadImage=new Image();roadImage.onload=()=>{if(el('windowView').open)paintView();};
function paintView(){
 if(!roadImage.naturalWidth)return;
 const w=vista.clientWidth,h=vista.clientHeight,k=Math.min(devicePixelRatio,2);vista.width=Math.round(w*k);vista.height=Math.round(h*k);vc.setTransform(k,0,0,k,0,0);
 const zoom=Math.max(w/roadImage.width,h/roadImage.height)*1.40,sw=w/zoom,sh=h/zoom,sx=(roadImage.width-sw)*Number(travel.value)/1000,sy=(roadImage.height-sh)*.5;
 vc.drawImage(roadImage,sx,sy,sw,sh,0,0,w,h);
}
el('watch').onclick=()=>{el('pass').close();el('viewSeat').textContent='LAGOS TO ABUJA / SEAT '+selected+' / IMAGINED LANDSCAPE';el('windowView').showModal();selectRoadView();paintView();};travel.oninput=paintView;el('back').onclick=()=>el('windowView').close();new ResizeObserver(()=>{if(el('windowView').open)paintView();}).observe(vista);

const pins = el('pins');
const locations = {'1A':[56.7,22.7]};
[34.5,45.2,56.2,67.2].forEach((y,row) => {
 ['A','B','C'].forEach((letter,i) => { locations[(row+2)+letter] = [[41.9,47.7,57.1][i],y]; });
});
for(const [id,[x,y]] of Object.entries(locations)){
 const pin = document.createElement('button');
 pin.textContent=id;
 pin.setAttribute('aria-label','Select seat '+id+' on model');
 pin.setAttribute('aria-pressed','false');
 pin.style.left=((x*12.8-416)/448*100)+'%';
 pin.style.top=y+'%';
 pin.onclick=()=>choose(id);
 pins.append(pin);
}
const reduced = matchMedia('(prefers-reduced-motion: reduce)');
function startBooking(event){
 event?.preventDefault();
 el('cabin').scrollIntoView({behavior: reduced.matches ? 'instant' : 'smooth'});
}
el('enter').onclick=startBooking;
function choose(id){
 selected=id;el('seatlabel').textContent='Seat '+id+' · '+(id.endsWith('B')?'Aisle':'Window');
 el('issue').disabled=false;
 for(const b of [...el('seats').children,...pins.children])b.setAttribute('aria-pressed',b.textContent===id);
 chime(350);
}
for(const id of seats){
 const b=document.createElement('button');b.textContent=id;b.setAttribute('aria-label','Seat '+id);
 b.setAttribute('aria-pressed','false');b.onclick=()=>choose(id);el('seats').append(b);
}
const stage=el('stage'), air=el('air'), water=el('water');
const windowLayer=stage.querySelector('.porthole'), sky=stage.querySelector('.sky'), ground=stage.querySelector('.ground');
const takeoff=el('takeoff'), clouds=el('cloudCopy'), arrival=el('arrival'), meter=el('meter');
const boat=water.querySelector('img');
const limit=value=>Math.min(1, Math.max(0,value));
function ease(from,to,p){
 const x=limit((p-from)/(to-from));
 return x*x*(3-2*x);
}
let frame=0, lastProgress=-1, locationLabel='';
function syncScenes(){
 frame=0;
 const bounds=air.getBoundingClientRect(), stageHeight=stage.clientHeight;
 const landscape=water.getBoundingClientRect();
 const p=limit(-bounds.top / Math.max(1,bounds.height-stageHeight));
 if(lastProgress!==p){
  lastProgress=p;
  const opening=ease(0,.46,p), landing=ease(.45,.87,p);
  windowLayer.style.opacity=1-ease(.21,.43,p);
  sky.style.opacity=1-landing;
  windowLayer.style.transform=reduced.matches?'none':'scale('+(1+2.9*opening)+')';
  sky.style.transform=reduced.matches?'none':'translateY('+(-7*landing)+'%) scale('+(1.12+.11*opening)+')';
  ground.style.transform=reduced.matches?'none':'translateY('+(5*(1-landing))+'%) scale('+(1+.13*landing)+')';
  takeoff.style.opacity=1-ease(.015,.18,p);
  takeoff.inert=p>.15;
  clouds.style.opacity=ease(.22,.39,p)*(1-ease(.46,.64,p));
  arrival.style.opacity=ease(.67,.82,p);
  arrival.inert=p<.75;
  meter.style.transform='scaleX('+p+')';
  const label=p<.29?'At the window':p<.68?'Above the clouds':'At the terminal';
  if(label!==locationLabel){el('location').textContent=label;locationLabel=label;}
 }
 if(!reduced.matches && landscape.top<innerHeight && landscape.bottom>0){
  const w=limit((innerHeight-landscape.top)/(innerHeight+landscape.height));
  boat.style.transform='translate3d('+(2-4*w)+'%,'+(4-8*w)+'%,0) scale(1.13)';
 }else if(reduced.matches)boat.style.transform='none';
}
function scheduleScenes(){if(!frame)frame=requestAnimationFrame(syncScenes);}
window.addEventListener('scroll',scheduleScenes,{passive:true});
window.addEventListener('resize',scheduleScenes);
reduced.addEventListener('change',()=>{lastProgress=-1;scheduleScenes();});
syncScenes();
