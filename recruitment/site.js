'use strict';
const $ = id => document.getElementById(id);
const player = $('player'), film = player.querySelector('video'), replay = $('replay');
let focusReturn;
function showMovie(event){
  event.preventDefault();
  focusReturn = event.currentTarget;
  const tall = matchMedia('(orientation:portrait) and (max-width:900px)').matches;
  const src = 'assets/Agency-V4.1-Website' + (tall ? '' : '-Wide') + '.mp4';
  film.classList.toggle('tall',tall);
  if (film.getAttribute('src') !== src) film.src = src;
  player.showModal();
  film.play().catch(()=>{ film.controls = true; });
}
document.querySelectorAll('[data-play]').forEach(b=>b.addEventListener('click',showMovie));
function closeMovie(){film.pause();player.close()}
player.querySelector('.x').onclick=closeMovie;
player.addEventListener('click',e=>{if(e.target===player)closeMovie()});
player.addEventListener('close',()=>{film.pause();if(focusReturn)focusReturn.focus({preventScroll:true});});
player.querySelector('a').onclick=()=>{focusReturn=null;closeMovie()};
film.onended=()=>{replay.hidden=false;film.controls=false};
film.onplay=()=>{film.controls=true;replay.hidden=true};
replay.onclick=()=>{film.currentTime=0;film.play()};
const steps = document.querySelectorAll('.steps button');
steps.forEach(btn=>btn.onclick=()=>steps.forEach(b=>{
  const active = btn===b;
  b.setAttribute('aria-pressed',String(active));
  $(b.getAttribute('aria-controls')).hidden=!active;
}));
const settings = window.hfmBooking;
function allowedLink(str){
  try {
    const u=new URL(str);
    if(u.protocol!=='https:'||u.username||u.password||u.port)return false;
    if(u.hostname==='calendar.google.com')return /\/appointments\/schedules\/[^/]+/.test(u.pathname);
    if(u.hostname==='calendar.app.google')return u.pathname.length>4;
    return u.hostname==='calendly.com' && u.pathname.split('/').filter(Boolean).length>=2;
  } catch{return false}
}
if(allowedLink(settings.bookingUrl)){
  $('manual').hidden=true;
  $('direct').hidden=false;
  $('calendarLink').href=settings.bookingUrl;
  document.querySelectorAll('a[href="#call"]').forEach(a=>{
    a.href=settings.bookingUrl;
    a.target='_blank';
    a.rel='noopener noreferrer';
    a.setAttribute('aria-label','Book a 15-minute call with Hunter in a new tab');
  });
  document.querySelectorAll('.outline').forEach(a=>{a.firstChild.nodeValue='Book a 15-min call '});
  if(new URL(settings.bookingUrl).hostname!=='calendly.com'){
    $('direct').querySelector('p').textContent='Choose a time on Google Calendar. You’ll receive a Google Meet link when you confirm.';
  }
}else{
  const day=86400000,sg=8*3600000;
  const today=()=>Math.floor((Date.now()+sg)/day);
  const starts=[840,870,900,930,960,990];
  const possible=(d,t)=>d*day+t*60000-sg>=Date.now()+14400000;
  function working(from){
    let d=from;
    while([0,6].includes(new Date(d*day).getUTCDay())||!possible(d,990))d++;
    return d;
  }
  let start=working(today()),chosen=start,dates=[];
  
  const fmt=(d,options)=>new Date(d*day).toLocaleDateString('en-GB',{timeZone:'UTC',...options});
  const longDate=d=>fmt(d,{weekday:'short',day:'numeric',month:'short',year:'numeric'});
  const hour=m=>String(Math.floor(m/60)).padStart(2,'0')+':'+String(m%60).padStart(2,'0');
  const note=$('status').textContent;
  let message='';
  function update(){
    const time=Number($('time').value);
    const when=longDate(chosen)+' · '+hour(time)+'–'+hour(time+15)+' SGT';
    $('summary').textContent=when;
    $('status').textContent=note;
    $('manualCopy').hidden=true;
    message='Hi Hunter, I am interested in AI for my recruitment agency. Could we have a 15-minute video call on '+when+'? Please confirm the time and send the meeting link. Thank you!';
    $('waLink').href='https://wa.me/'+settings.whatsapp+'?text='+encodeURIComponent(message);
    $('emailLink').href='mailto:'+settings.email+'?subject='+encodeURIComponent('CALL | Recruitment agency AI')+'&body='+encodeURIComponent(message);
    Array.from($('days').children).forEach((b,i)=>b.setAttribute('aria-pressed',String(chosen===dates[i])));
  }
  function pick(){
    const previous=$('time').value;
    const valid=starts.filter(t=>possible(chosen,t));
    $('time').replaceChildren(...valid.map(m=>new Option(hour(m),String(m))));
    if(valid.includes(Number(previous)))$('time').value=previous;
    update();
  }
  function render(){
    const month=d=>fmt(d,{month:'short'}), year=d=>fmt(d,{year:'numeric'});
    dates=[start];
    while(dates.length<5)dates.push(working(dates[dates.length-1]+1));
    const last=dates[4];
    $('month').textContent=month(start)+(year(start)!==year(last)?' '+year(start):'')+(month(start)!==month(last)?' / '+month(last):'')+' '+year(last);
    $('days').replaceChildren();
    for(let i=0;i<5;i++){
      const d=dates[i],b=document.createElement('button');
      b.type='button'; b.setAttribute('aria-label',longDate(d));
      b.textContent=fmt(d,{weekday:'short'});
      const n=document.createElement('strong'); n.textContent=fmt(d,{day:'numeric'});b.append(n);
      b.onclick=()=>{chosen=d;pick()};$('days').append(b);
    }
    $('prev').disabled=start<=working(today());pick();
  }
  $('prev').onclick=()=>{start=working(Math.max(start-7,today()));chosen=start;render()};
  $('next').onclick=()=>{start=working(start+7);chosen=start;render()};
  $('time').onchange=update;
  function current(e){
    if($('time').value && possible(chosen,Number($('time').value)))return true;
    e.preventDefault();start=chosen=working(today());render();$('status').textContent='Please choose a new time at least four hours ahead.';return false;
  }
  for(const id of ['waLink','emailLink'])$(id).onclick=e=>{if(current(e))$('status').textContent='Send the message in your app. Your call is only booked when Hunter confirms it.'};
  $('copy').onclick=async e=>{
    if(!current(e))return;
    try{await navigator.clipboard.writeText(message);$('status').textContent='Copied. Send the request to '+settings.email+' and wait for confirmation.'}
    catch{const area=$('manualCopy');area.hidden=false;area.value=message;area.focus();area.select();$('status').textContent='Copy this request and send it to '+settings.email+'.'}
  };
  render();
}

