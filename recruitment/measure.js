// No persistent identifiers. Only a short-lived set of flags stays in this tab.
(() => {
  'use strict';
  if (location.origin !== 'https://www.hunterfoomedia.com' ||
      location.pathname !== '/recruitment/' ||
      navigator.globalPrivacyControl || navigator.doNotTrack === '1' ||
      /bot\b|crawler|spider|prerender|preview|headless/i.test(navigator.userAgent)) return;
  const video = document.querySelector('#player video');
  // Keep attribution local to this tab. No raw query string or contact ID is sent.
  const tags = new URLSearchParams(location.search).getAll('utm_campaign');
  const tag = tags.length === 1 && ['agency01','agency02'].includes(tags[0]) ? tags[0] : '';
  const key = 'hfm.recruitment.counts.v1' + (tag ? '.' + tag : '');
  const headers = {'X-HFM-Stats':'1'};
  if (tag) headers['X-HFM-Campaign'] = tag;
  const ttl = 30*60*1000;
  let state;
  try { state = JSON.parse(sessionStorage.getItem(key)); } catch {}
  function record(event) {
    if (document.visibilityState !== 'visible' || document.prerendering) return;
    const now = Date.now();
    const day = new Date(now + 28800000).toISOString().slice(0,10);
    if (!state || state.day !== day || !Number.isFinite(state.last) ||
        now - state.last >= ttl || now < state.last) state = {day};
    state.last = now;
    const order = event === 'finish' ? ['visit','play','finish'] : ['visit',event];
    for (const name of order) {
      if (state[name]) continue;
      state[name] = true;
      try {
        fetch('/recruitment/metrics', {
          method:'POST', headers, body:name,
          credentials:'omit', referrerPolicy:'no-referrer', mode:'same-origin',
          cache:'no-store', keepalive:true, redirect:'error'
        }).catch(()=>{});
      } catch {}
    }
    try { sessionStorage.setItem(key,JSON.stringify(state)); } catch {}
  }
  function visible() {
    record(video && !video.paused && video.readyState >= 3 ? 'play' : 'visit');
  }
  visible();
  document.addEventListener('visibilitychange',visible);
  document.addEventListener('prerenderingchange',visible);
  window.addEventListener('pageshow',visible);
  if (video) {
    video.addEventListener('playing',()=>record('play'));
    video.addEventListener('ended',()=>{
      if (!Number.isFinite(video.duration) || video.duration <= 0) return;
      // played contains the union of played intervals, excluding skipped gaps.
      const played = video.played;
      let secs = 0;
      for (let i=0;i<played.length;i++) secs += played.end(i)-played.start(i);
      if (secs >= video.duration*0.95) record('finish');
    });
  }
  const booking = e => {
    if (!e.isTrusted || e.defaultPrevented || (e.type === 'auxclick' && e.button !== 1)) return;
    const link = e.target.closest?.('a[href]');
    if (link && link.href === window.hfmBooking?.bookingUrl) record('book');
  };
  document.addEventListener('click',booking);
  document.addEventListener('auxclick',booking);
})();
