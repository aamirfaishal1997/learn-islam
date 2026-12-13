<div id="saybar" role="status"><span id="saytxt">Playing…</span><button id="saystop">■ Stop</button></div>
<script>
{
  const synth = window.speechSynthesis, bar = document.getElementById('saybar'), txt = document.getElementById('saytxt');
  let curBtn = null, queue = [];
  const voiceFor = lang => (synth ? synth.getVoices() : []).find(v => (v.lang || '').toLowerCase().replace('_','-').startsWith(lang));
  function stop(){ queue = []; try { synth && synth.cancel(); } catch(e){} bar.classList.remove('on'); if (curBtn) curBtn.classList.remove('playing'); curBtn = null; }
  function next(lang, v){
    if (!queue.length){ stop(); return; }
    const u = new SpeechSynthesisUtterance(queue.shift());
    u.lang = lang === 'ur' ? 'ur-PK' : 'en-US'; if (v) u.voice = v; u.rate = lang === 'ur' ? .95 : 1;
    u.onend = () => next(lang, v); u.onerror = () => stop();
    synth.speak(u);
  }
  function say(text, lang, btn){
    stop();
    if (!synth || !window.SpeechSynthesisUtterance){ txt.textContent = 'This browser cannot read aloud.'; bar.classList.add('on'); setTimeout(stop, 3500); return; }
    const v = voiceFor(lang === 'ur' ? 'ur' : 'en');
    txt.textContent = (lang === 'ur' && !v) ? 'No Urdu voice found on this device. Trying anyway…' : (lang === 'ur' ? 'اردو سنائی جا رہی ہے…' : 'Playing…');
    queue = (text.replace(/\s+/g,' ').match(/[^.!?۔؟]+[.!?۔؟]*\s*/g) || [text]).reduce((a, s) => {
      if (a.length && (a[a.length-1] + s).length < 220) a[a.length-1] += s; else a.push(s); return a; }, []);
    curBtn = btn; btn.classList.add('playing'); bar.classList.add('on');
    next(lang, v);
  }
  document.getElementById('saystop').addEventListener('click', stop);
  addEventListener('hashchange', stop);
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-say]'); if (!b) return;
    if (b === curBtn){ stop(); return; }
    const kind = b.dataset.say, box = b.closest('.sec,.hc,.ent');
    if (kind === 'story'){
      const ent = document.querySelector('.ent');
      const text = [ent.querySelector('h2').textContent + '.'].concat([...ent.querySelectorAll('.part')].map(p => p.querySelector('h4').textContent + '. ' + p.querySelector('p').textContent)).join(' ');
      say(text, 'en', b); return;
    }
    if (kind === 'ur'){
      const el = box && box.querySelector('.ur,.hur'); if (!el) return;
      const c = el.cloneNode(true); c.querySelectorAll('.num').forEach(n => n.remove()); say(c.textContent, 'ur', b); return;
    }
    const el = box && box.querySelector('.en .txt, .htx'); if (!el) return;
    const c = el.cloneNode(true); c.querySelectorAll('sup').forEach(n => n.remove()); say(c.textContent, 'en', b);
  });
}
</script>
