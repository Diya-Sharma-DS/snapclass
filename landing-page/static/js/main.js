// Nav background on scroll
const nav = document.getElementById('nav');
addEventListener('scroll', () => nav.classList.toggle('stuck', scrollY > 10), { passive: true });

// Hero scan demo: faces lock on one by one
const names = ['Aarav', 'Meera', 'Kabir', 'Zoya', 'Ishaan', 'Anya'];
const grid = document.getElementById('faces');
const cnt = document.getElementById('cnt');
if (grid) {
  names.forEach(n => {
    const d = document.createElement('div');
    d.className = 'face';
    d.innerHTML = n[0] + '<small>' + n + '</small>';
    grid.appendChild(d);
  });
  const faces = [...grid.children];
  let i = 0;
  setInterval(() => {
    if (i < faces.length) { faces[i].classList.add('on'); i++; }
    else { faces.forEach(f => f.classList.remove('on')); i = 0; }
    cnt.textContent = i;
  }, 650);
}

// Product screenshot tabs
const shot = document.getElementById('shot');
document.querySelectorAll('.tabs button').forEach(b => b.addEventListener('click', () => {
  document.querySelector('.tabs .on').classList.remove('on');
  b.classList.add('on');
  shot.style.opacity = 0;
  setTimeout(() => { shot.src = window.IMG + b.dataset.src; shot.style.opacity = 1; }, 180);
}));

// Scroll reveal
const io = new IntersectionObserver(es => es.forEach(e => {
  if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
}), { threshold: .15 });
document.querySelectorAll('.reveal').forEach(el => io.observe(el));
