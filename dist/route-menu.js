const header = document.querySelector('header');
const nav = header.querySelector('nav');
const mobile = matchMedia('(max-width: 700px)');
const toggle = document.createElement('button');
const label = document.createElement('span');

nav.id ||= 'site-navigation';
toggle.type = 'button';
toggle.className = 'routeToggle';
toggle.setAttribute('aria-controls', nav.id);
toggle.setAttribute('aria-expanded', 'false');

label.textContent = 'Routes';
toggle.append(label);
const glyph = document.createElement('span');
glyph.className = 'routeGlyph';
glyph.setAttribute('aria-hidden', 'true');
for (let line = 0; line < 3; line++) glyph.append(document.createElement('i'));
toggle.append(glyph);
nav.before(toggle);
header.dataset.routeMenu = '';

function setOpen(open) {
  toggle.setAttribute('aria-expanded', String(open));
  label.textContent = open ? 'Close' : 'Routes';
}

toggle.addEventListener('click', () => setOpen(toggle.getAttribute('aria-expanded') === 'false'));
nav.addEventListener('click', event => {
  if (mobile.matches && event.target.closest('a')) {
    setOpen(false);
    toggle.focus({ preventScroll: true });
  }
});
document.addEventListener('click', event => {
  if (mobile.matches && !header.contains(event.target)) setOpen(false);
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') {
    setOpen(false);
    toggle.focus({ preventScroll: true });
  }
});
mobile.addEventListener('change', () => setOpen(false));
