// The sheets come off when asked, and a coin picks one of the machines that work.
const aisle = document.getElementById('aisle'), still = matchMedia('(prefers-reduced-motion: reduce)');
for (const b of aisle.querySelectorAll('button')) {
  const m = b.closest('.machine'), about = document.getElementById(b.getAttribute('aria-controls'));
  b.onclick = () => {
    const off = m.classList.toggle('bare');
    b.setAttribute('aria-expanded', off);
    b.textContent = off ? 'Put it back' : 'Lift the sheet';
    about.hidden = !off;
  };
}
const ready = [...aisle.querySelectorAll('.ready')], coin = document.getElementById('coin'), chose = document.getElementById('chose');
function one(n) {                                   // no machine more likely than another
  const most = 2 ** 32 - (2 ** 32 % n), r = new Uint32Array(1);
  do crypto.getRandomValues(r); while (r[0] >= most);
  return r[0] % n;
}
const wait = (ms) => new Promise((go) => setTimeout(go, ms));
coin.onclick = async () => {
  coin.disabled = true;
  chose.textContent = '';
  const last = one(ready.length), light = (m) => ready.forEach((o) => o.classList.toggle('picked', o === m));
  aisle.classList.add('choosing');
  aisle.scrollIntoView({ behavior: still.matches ? 'auto' : 'smooth', block: 'center' });
  if (!still.matches) for (let i = 0, steps = ready.length * 3 + last; i <= steps; i++) { light(ready[i % ready.length]); await wait(110 + i * 14); }
  light(ready[last]);
  ready[last].scrollIntoView({ behavior: still.matches ? 'auto' : 'smooth', block: 'nearest', inline: 'center' });
  chose.textContent = `${ready[last].querySelector('h2').textContent} it is.`;
  ready[last].querySelector('.go').focus({ preventScroll: true });
  coin.disabled = false;
};
aisle.addEventListener('pointerdown', () => { aisle.classList.remove('choosing'); });
