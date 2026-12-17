/* 피닉스인터랙티브 — 화면 동작 (외부 라이브러리 없음) */
(function(){
'use strict';
var d=document,calm=matchMedia('(prefers-reduced-motion: reduce)').matches,fine=matchMedia('(pointer:fine)').matches;

// 머리: 스크롤하면 바탕을 깐다
var hdr=d.querySelector('.hdr');
function hs(){if(hdr)hdr.classList.toggle('solid',scrollY>30);}
hs();addEventListener('scroll',hs,{passive:true});

// 메뉴
var mb=d.querySelector('.mbtn'),sh=d.getElementById('sheet');
if(mb&&sh){mb.addEventListener('click',function(){var on=sh.classList.toggle('on');mb.setAttribute('aria-expanded',on);d.body.style.overflow=on?'hidden':'';if(hdr)hdr.classList.toggle('solid',on||scrollY>30);});
sh.addEventListener('click',function(e){if(e.target.closest('a')){sh.classList.remove('on');mb.setAttribute('aria-expanded',false);d.body.style.overflow='';}});
d.addEventListener('keydown',function(e){if(e.key==='Escape'&&sh.classList.contains('on'))mb.click();});}

// 등장 — IntersectionObserver 가 안 오는 화면에서도 보이게 스크롤 검사
var rv=[].slice.call(d.querySelectorAll('.rv'));
function chk(){var h=innerHeight;rv=rv.filter(function(el){var r=el.getBoundingClientRect();if(r.top<h*0.94&&r.bottom>0){el.classList.add('in');return false;}return true;});}
chk();addEventListener('scroll',chk,{passive:true});addEventListener('resize',chk);setTimeout(chk,300);

// ── 불씨: 아래에서 피어오르는 금빛 불티 (마우스 쪽으로 살짝 끌림)
[].forEach.call(d.querySelectorAll('canvas.embers'),function(cv){
  if(calm)return;
  var cx=cv.getContext('2d'),W=0,H=0,dpr=Math.min(devicePixelRatio||1,2),P=[],mx=-1,my=-1,run=false,host=cv.parentNode;
  var big=cv.id==='heroEmbers',N=big?(innerWidth<700?45:90):(innerWidth<700?18:36);
  function size(){var r=host.getBoundingClientRect();W=r.width;H=r.height;cv.width=W*dpr;cv.height=H*dpr;cx.setTransform(dpr,0,0,dpr,0,0);}
  function spawn(p,first){p.x=Math.random()*W;p.y=first?Math.random()*H:H+10;p.r=Math.random()*1.8+.5;p.vy=-(Math.random()*.6+.25)*(big?1:.7);p.vx=(Math.random()-.5)*.25;p.life=0;p.max=Math.random()*400+300;p.h=Math.random()*30+20;return p;}
  for(var i=0;i<N;i++)P.push(spawn({},true));
  function tick(){
    if(!run)return;
    cx.clearRect(0,0,W,H);cx.globalCompositeOperation='lighter';
    for(var i=0;i<P.length;i++){var p=P[i];
      p.life++;p.x+=p.vx+Math.sin((p.life+i*20)/40)*.25;p.y+=p.vy;
      if(mx>=0){var dx=mx-p.x,dy=my-p.y,dd=dx*dx+dy*dy;if(dd<26000){p.x+=dx*.006;p.y+=dy*.004;}}
      var a=Math.min(1,p.life/40)*Math.max(0,1-p.life/p.max);
      var g=cx.createRadialGradient(p.x,p.y,0,p.x,p.y,p.r*6);
      g.addColorStop(0,'hsla('+p.h+',100%,70%,'+a+')');g.addColorStop(1,'hsla('+p.h+',100%,50%,0)');
      cx.fillStyle=g;cx.beginPath();cx.arc(p.x,p.y,p.r*6,0,7);cx.fill();
      if(p.y<-20||p.life>p.max)spawn(p,false);
    }
    requestAnimationFrame(tick);
  }
  size();addEventListener('resize',size);
  host.addEventListener('pointermove',function(e){var r=host.getBoundingClientRect();mx=e.clientX-r.left;my=e.clientY-r.top;});
  host.addEventListener('pointerleave',function(){mx=my=-1;});
  new IntersectionObserver(function(es){var on=es[0].isIntersecting;if(on&&!run){run=true;requestAnimationFrame(tick);}else if(!on)run=false;}).observe(host);
});

// ── 히어로 모니터: 레벨 미터 · 타임코드 · 마우스 기울기
var mon=d.querySelector('.monitor');
if(mon){
  var bars=[].slice.call(mon.querySelectorAll('.meter i')),tc=d.getElementById('tc'),vid=mon.querySelector('video'),t0=performance.now();
  var lv=bars.map(function(){return .2;});
  (function loop(t){
    var s=(t-t0)/1000;
    bars.forEach(function(b,k){
      var target=calm?.35:Math.max(.08,Math.min(1,.42+.32*Math.sin(s*3.1+k*.55)+.22*Math.sin(s*7.3+k*1.7)+(Math.random()-.5)*.35-(k/bars.length)*.18));
      lv[k]+= (target-lv[k])*(target>lv[k]?.6:.12);
      b.style.setProperty('--h',lv[k].toFixed(3));
    });
    if(tc){var f=Math.floor(s*30)%30,ss=Math.floor(s)%60,mm=Math.floor(s/60)%60,hh=Math.floor(s/3600);tc.textContent=[hh,mm,ss,f].map(function(n){return ('0'+n).slice(-2);}).join(':');}
    if(!calm)requestAnimationFrame(loop);
  })(t0);
  if(calm&&vid){vid.removeAttribute('autoplay');vid.pause();}
  if(fine&&!calm){
    var hero=mon.closest('.hero');
    hero.addEventListener('pointermove',function(e){var b=hero.getBoundingClientRect();var x=(e.clientX-b.left)/b.width-.5,y=(e.clientY-b.top)/b.height-.5;mon.style.setProperty('--ry',(-7+x*10)+'deg');mon.style.setProperty('--rx',(3-y*6)+'deg');});
    hero.addEventListener('pointerleave',function(){mon.style.removeProperty('--ry');mon.style.removeProperty('--rx');});
  }
}

// ── 인사말: 스크롤에 맞춰 한 줄씩 밝아진다
var wt=d.getElementById('wtext');
if(wt){
  var wl=[].slice.call(wt.querySelectorAll('.wl'));
  function wread(){
    var mid=innerHeight*.62,last=-1;
    wl.forEach(function(l,k){var r=l.getBoundingClientRect();var on=r.top<mid;l.classList.toggle('on',on||calm);if(on)last=k;});
    wl.forEach(function(l,k){l.classList.toggle('now',k===last);});
  }
  wread();addEventListener('scroll',wread,{passive:true});addEventListener('resize',wread);
}

// ── 마우스를 따라가는 빛 (서비스 카드 · 조명 사진)
if(fine){
  d.addEventListener('pointermove',function(e){
    var el=e.target.closest&&e.target.closest('.svc,.spot,.spotlit');if(!el)return;
    var r=el.getBoundingClientRect();el.style.setProperty('--mx',(e.clientX-r.left)+'px');el.style.setProperty('--my',(e.clientY-r.top)+'px');
  },{passive:true});
}

// ── 조명 장면 바꾸기 (대문)
var spot=d.getElementById('spot');
if(spot){
  var sim=spot.querySelector('img'),sbs=[].slice.call(spot.querySelectorAll('.sw button')),si=0,auto=null;
  function sset(k){si=k;sbs.forEach(function(b,j){b.setAttribute('aria-pressed',j===k);});sim.classList.add('swap');setTimeout(function(){sim.src=sbs[k].getAttribute('data-img');sim.alt=sbs[k].textContent;sim.onload=function(){sim.classList.remove('swap');};},280);}
  sbs.forEach(function(b,k){b.addEventListener('click',function(){clearInterval(auto);sset(k);});});
  if(!calm)auto=setInterval(function(){sset((si+1)%sbs.length);},4200);
  if(!fine&&!calm){var ang=0;(function sweep(){ang+=.012;spot.style.setProperty('--mx',(50+32*Math.sin(ang))+'%');spot.style.setProperty('--my',(42+18*Math.sin(ang*1.7))+'%');requestAnimationFrame(sweep);})();}
}

// ── 장비: 분류 거르기 + 담기 (기기에 보관, 견적 문의로 넘김)
var eqg=d.getElementById('eqgrid');
var KEY='phx-rack';
function rackGet(){try{return JSON.parse(localStorage.getItem(KEY)||'[]');}catch(e){return [];}}
function rackSet(a){try{localStorage.setItem(KEY,JSON.stringify(a));}catch(e){}}
if(eqg){
  var cart=d.getElementById('cart'),cn=d.getElementById('cartN'),cl=d.getElementById('cartList'),cg=d.getElementById('cartGo');
  var names={};[].forEach.call(eqg.querySelectorAll('.eq'),function(c){names[c.getAttribute('data-code')]=c.querySelector('h3').textContent;});
  function draw(){
    var a=rackGet().filter(function(c){return names[c];});
    cn.textContent=a.length;
    cl.innerHTML=a.length?a.map(function(c){return '<li><span>'+names[c]+'</span><button type="button" data-rm="'+c+'" aria-label="'+names[c]+' 빼기">✕</button></li>';}).join(''):'<li class="empty">장비 카드의 「담기」를 눌러 보세요</li>';
    cg.href='contact.html?eq='+a.join(',')+'#form';
    cart.classList.toggle('has',a.length>0);
    [].forEach.call(eqg.querySelectorAll('.eq'),function(c){var on=a.indexOf(c.getAttribute('data-code'))>=0;c.classList.toggle('picked',on);var b=c.querySelector('.add');b.setAttribute('aria-pressed',on);b.querySelector('span').textContent=on?'담음':'담기';});
  }
  eqg.addEventListener('click',function(e){var b=e.target.closest('[data-add]');if(!b)return;var c=b.getAttribute('data-add'),a=rackGet(),k=a.indexOf(c);if(k>=0)a.splice(k,1);else a.push(c);rackSet(a);draw();cart.classList.remove('bump');void cart.offsetWidth;cart.classList.add('bump');});
  cl.addEventListener('click',function(e){var b=e.target.closest('[data-rm]');if(!b)return;rackSet(rackGet().filter(function(c){return c!==b.getAttribute('data-rm');}));draw();});
  d.getElementById('cartClr').addEventListener('click',function(){rackSet([]);draw();});
  draw();
  filt(d.querySelector('.filters'),eqg,'.eq');
}

function filt(bar,grid,sel){
  if(!bar)return;var fb=[].slice.call(bar.querySelectorAll('button'));
  fb.forEach(function(b){b.addEventListener('click',function(){
    fb.forEach(function(x){x.setAttribute('aria-pressed',x===b);});
    var f=b.getAttribute('data-f');
    [].forEach.call(grid.querySelectorAll(sel),function(p){var on=f==='all'||p.getAttribute('data-c')===f;p.hidden=!on;if(on)p.classList.add('in');});
  });});
}

// ── 갤러리: 분류 + 사진 크게 보기
var pf=d.getElementById('pf');
if(pf){
  var data=JSON.parse(pf.getAttribute('data-p')||'[]');
  filt(d.querySelector('.filters'),pf,'.pj');
  var h=decodeURIComponent((location.hash||'').slice(1)),hit=h&&d.getElementById(h);
  if(hit&&hit.classList.contains('pj')){hit.classList.add('hit','in');}
  var lb=d.getElementById('lb'),li=lb.querySelector('img'),lc=lb.querySelector('figcaption'),cur=0,set=[],ev=null,last=null;
  function paint(){li.src=set[cur];li.alt=ev.n+' '+(cur+1);lc.innerHTML=ev.n+'<small>'+ev.c+' · '+(cur+1)+' / '+set.length+'</small>';}
  function open(k){ev=data[k];if(!ev||!ev.i.length)return;last=d.activeElement;set=ev.i.map(function(c){return 'assets/img/p/'+c+'.webp';});cur=0;paint();lb.classList.add('on');d.body.style.overflow='hidden';lb.querySelector('.x').focus();}
  function close(){lb.classList.remove('on');d.body.style.overflow='';if(last)last.focus();}
  pf.addEventListener('click',function(e){var p=e.target.closest('button.pj');if(p)open(+p.getAttribute('data-k'));});
  lb.querySelector('.x').addEventListener('click',close);
  lb.querySelector('.pv').addEventListener('click',function(){cur=(cur+set.length-1)%set.length;paint();});
  lb.querySelector('.nx').addEventListener('click',function(){cur=(cur+1)%set.length;paint();});
  lb.addEventListener('click',function(e){if(e.target===lb)close();});
  d.addEventListener('keydown',function(e){if(!lb.classList.contains('on'))return;
    if(e.key==='Escape')close();else if(e.key==='ArrowRight')lb.querySelector('.nx').click();else if(e.key==='ArrowLeft')lb.querySelector('.pv').click();});
  var sx=0;lb.addEventListener('touchstart',function(e){sx=e.touches[0].clientX;},{passive:true});
  lb.addEventListener('touchend',function(e){var dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>50)lb.querySelector(dx<0?'.nx':'.pv').click();});
}

// ── 견적 문의 양식
var fm=d.getElementById('form');
if(fm&&fm.querySelector('[name=cats]')){
  var qs=new URLSearchParams(location.search),names2={};
  try{names2=JSON.parse(fm.getAttribute('data-eq')||'{}');}catch(e){}
  var catMap={light:'light',video:'video',stage:'stage',cast:'cast',sound:'sound'};
  var qc=qs.get('cat');if(qc&&catMap[qc]){var c0=fm.querySelector('input[name=cats][value="'+catMap[qc]+'"]');if(c0)c0.checked=true;}
  var picks=(qs.get('eq')||'').split(',').filter(function(c){return names2[c];});
  if(!picks.length&&!qs.get('who')&&location.hash==='#form'&&!qc){picks=rackGet().filter(function(c){return names2[c];});}
  var who=qs.get('who');if(who&&names2[who])picks.push(who);
  if(picks.length){
    var pk=d.getElementById('picked');pk.hidden=false;pk.querySelector('ul').innerHTML=picks.map(function(c){return '<li>'+names2[c]+'</li>';}).join('');
    var snd=fm.querySelector('input[name=cats][value="'+(who&&picks.length===1?'cast':'sound')+'"]');if(snd)snd.checked=true;
  }
  var msg=fm.querySelector('.fmsg');
  function say(t,c){msg.textContent=t;msg.className='fmsg '+(c||'');}
  fm.addEventListener('submit',function(e){
    e.preventDefault();
    if(fm.website.value)return;
    if(!fm.name.value.trim()||!fm.phone.value.trim()){say('성함과 연락처를 적어 주세요.','err');return;}
    if(!/[0-9]{9,}/.test(fm.phone.value.replace(/\D/g,''))){say('연락처를 다시 확인해 주세요.','err');return;}
    if(!fm.agree.checked){say('개인정보 이용 동의에 체크해 주세요.','err');return;}
    var cs=[].map.call(fm.querySelectorAll('input[name=cats]:checked'),function(c){return c.getAttribute('data-n');}).join(', ');
    var eqs=picks.map(function(c){return names2[c];}).join(', ');
    var text='[피닉스인터랙티브 견적 문의]\n성함/회사: '+fm.name.value+'\n연락처: '+fm.phone.value+'\n이메일: '+(fm.email.value||'-')+'\n필요한 것: '+(cs||'-')+'\n담은 장비·섭외: '+(eqs||'-')+'\n행사명: '+(fm.event.value||'-')+'\n날짜: '+(fm.date.value||'미정')+'\n예상 인원: '+(fm.people.value||'-')+'\n장소: '+(fm.place.value||'-')+'\n내용: '+(fm.msg.value||'-');
    var ep=fm.getAttribute('data-endpoint');
    if(ep){
      say('보내는 중입니다…');
      fetch(ep,{method:'POST',headers:{'Content-Type':'text/plain;charset=utf-8'},body:JSON.stringify({name:fm.name.value,phone:fm.phone.value,email:fm.email.value,service:'홈페이지 견적 문의 · '+(cs||'행사'),message:text,page:location.href,website:fm.website.value})})
      .then(function(r){return r.json();}).then(function(j){if(j&&j.ok){say('문의가 접수되었습니다. 곧 연락드리겠습니다.','ok');fm.reset();rackSet([]);}else throw 0;})
      .catch(function(){say('전송에 실패했습니다. 전화 '+fm.getAttribute('data-tel')+' 로 연락 주세요.','err');});
    }else{
      // 문의 서버가 연결되기 전: 메일 앱으로 내용을 넘긴다
      say('메일 앱이 열립니다. 내용을 확인하고 보내 주세요.','ok');
      location.href='mailto:'+fm.getAttribute('data-email')+'?subject='+encodeURIComponent('[홈페이지 견적 문의] '+fm.name.value)+'&body='+encodeURIComponent(text);
    }
  });
}
})();
