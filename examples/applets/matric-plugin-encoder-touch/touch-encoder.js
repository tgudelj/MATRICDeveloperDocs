(() => {
  'use strict';
  const left = document.getElementById('left'), center = document.getElementById('center'), right = document.getElementById('right');
  const controlId = location.hash.slice(1);
  let enabled = false, held = null, parentOrigin = '*';

  function send(type, values = {}) {
    parent.postMessage({messageId:'cce-' + controlId,payload:{EventName:'input',Data:{type,...values}}},parentOrigin);
  }
  function available() { return enabled && document.visibilityState !== 'hidden'; }
  function rotate(ticks) { if (available()) send('dialRotate',{ticks,pressed:held !== null}); }
  function press(id) {
    if (!available() || held !== null) return;
    held = id; center.setAttribute('aria-pressed','true'); send('dialDown');
  }
  function release() {
    if (held === null) return;
    const id = held; held = null; center.setAttribute('aria-pressed','false'); send('dialUp');
    if (typeof id === 'number' && center.hasPointerCapture(id)) center.releasePointerCapture(id);
  }
  for (const [element,ticks] of [[left,-1],[right,1]]) {
    element.addEventListener('pointerdown',event => {
      if (!available() || event.button !== 0) return;
      event.preventDefault(); element.focus(); rotate(ticks);
    });
    // Native buttons produce detail=0 for keyboard and assistive-technology activation.
    element.addEventListener('click',event => { if (event.detail === 0) rotate(ticks); });
  }
  center.addEventListener('pointerdown',event => {
    if (!available() || held !== null || event.button !== 0) return;
    event.preventDefault(); center.focus(); center.setPointerCapture(event.pointerId); press(event.pointerId);
  });
  for (const name of ['pointerup','pointercancel','lostpointercapture']) center.addEventListener(name,event => { if (held === event.pointerId) release(); });
  center.addEventListener('keydown',event => {
    if (event.key === ' ' || event.key === 'Enter') { event.preventDefault(); if (!event.repeat) press('keyboard'); }
  });
  center.addEventListener('keyup',event => {
    if (event.key === ' ' || event.key === 'Enter') { event.preventDefault(); if (held === 'keyboard') release(); }
  });
  center.addEventListener('blur',() => { if (held === 'keyboard') release(); });
  for (const name of ['blur','pagehide']) window.addEventListener(name,release);
  document.addEventListener('visibilitychange',() => { if (document.visibilityState === 'hidden') release(); });
  window.addEventListener('message',event => {
    if (event.source !== parent || event.data?.messageId !== 'TOUCHSTRIPUPDATE') return;
    if (event.origin && event.origin !== 'null') parentOrigin = event.origin;
    const payload = event.data.payload || {}, display = payload.display;
    const active = payload.enabled === true && display?.version === 1 && display.width === 200 && display.height === 100;
    if (!active) release(); enabled = active;
    document.body.classList.toggle('disabled',!enabled);
    for (const element of [left,center,right]) element.setAttribute('aria-disabled',String(!enabled));
  });
})();
