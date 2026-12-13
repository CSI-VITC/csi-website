/* Small, opt-in UI sounds. Nothing plays until the visitor enables sound. */
(function(){'use strict';
  var KEY='csi-ui-sound-enabled';
  var enabled=false,ctx=null;
  try{enabled=window.localStorage.getItem(KEY)==='1';}catch(e){}
  function audioContext(){var C=window.AudioContext||window.webkitAudioContext;if(!C)return null;if(!ctx)ctx=new C();if(ctx.state==='suspended')ctx.resume();return ctx;}
  function blip(kind){if(!enabled)return;var ac=audioContext();if(!ac)return;var now=ac.currentTime,osc=ac.createOscillator(),gain=ac.createGain();osc.type='sine';osc.frequency.setValueAtTime(kind==='toggle'?620:480,now);osc.frequency.exponentialRampToValueAtTime(kind==='toggle'?820:590,now+.045);gain.gain.setValueAtTime(.0001,now);gain.gain.exponentialRampToValueAtTime(.018,now+.008);gain.gain.exponentialRampToValueAtTime(.0001,now+.075);osc.connect(gain);gain.connect(ac.destination);osc.start(now);osc.stop(now+.08);}
  function updateButton(btn){btn.setAttribute('aria-pressed',String(enabled));btn.setAttribute('aria-label',enabled?'Turn interface sounds off':'Turn interface sounds on');btn.innerHTML='<span aria-hidden="true">'+(enabled?'♪':'♫')+'</span><span>SOUND <span class="sound-state">'+(enabled?'ON':'OFF')+'</span></span>';}
  function mount(){var header=document.querySelector('.site-header .header-inner');if(!header||document.querySelector('.csi-sound-toggle'))return;var btn=document.createElement('button');btn.type='button';btn.className='csi-sound-toggle';btn.setAttribute('aria-pressed','false');btn.addEventListener('click',function(){enabled=!enabled;try{window.localStorage.setItem(KEY,enabled?'1':'0');}catch(e){}updateButton(btn);if(enabled)blip('toggle');});updateButton(btn);var nav=document.querySelector('.site-header .primary-nav');if(nav){nav.appendChild(btn);}else{header.appendChild(btn);}}
  function bindSounds(){document.addEventListener('click',function(e){if(e.target.closest('.csi-sound-toggle'))return;if(e.target.closest('a,button,[role="button"],.tech-card'))blip('action');},{passive:true});}
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',function(){mount();bindSounds();});else{mount();bindSounds();}
})();
