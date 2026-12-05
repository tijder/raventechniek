const menu = document.querySelector('.menu'), links = document.querySelector('.links');
menu.addEventListener('click', () => {
  links.classList.toggle('open');
  menu.setAttribute('aria-expanded', links.classList.contains('open'));
});
links.querySelectorAll('a').forEach(a => a.addEventListener('click', () => links.classList.remove('open')));

document.getElementById('year').textContent = new Date().getFullYear();

const form = document.getElementById('contactForm');
if (form) {
  form.addEventListener('submit', e => {
    e.preventDefault();
    const d = new FormData(form);
    document.getElementById('notice').style.display = 'block';
    const onderwerp = form.dataset.dienst ? ' (' + form.dataset.dienst + ')' : '';
    const subject = encodeURIComponent('Offerteaanvraag via website' + onderwerp + ' - ' + d.get('naam'));
    const body = encodeURIComponent('Naam: ' + d.get('naam') + '\nTelefoon: ' + d.get('tel') + '\nE-mail: ' + d.get('email') + '\n\nAanvraag:\n' + d.get('bericht'));
    location.href = 'mailto:' + form.dataset.email + '?subject=' + subject + '&body=' + body;
  });
}
