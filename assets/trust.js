(() => {
  const ft = document.querySelector('.ft');
  const st = document.querySelector('.ft-sticker');
  if (!ft || !st) return;
  const N = 6;
  let t = 0;
  try { t = Number(localStorage.getItem('mf-trust')) || 0; } catch (e) {}
  const apply = () => { if (t) ft.dataset.t = t; else delete ft.dataset.t; };
  apply();
  st.addEventListener('click', () => {
    t = (t + 1) % N;
    apply();
    st.classList.remove('is-pop'); void st.offsetWidth; st.classList.add('is-pop');
    try { localStorage.setItem('mf-trust', t); } catch (e) {}
  });
})();
