document.addEventListener('DOMContentLoaded', () => {
  const langToggle = document.querySelector('#lang-toggle');
  const langSwitcher = document.querySelector('.lang-switcher');

  langToggle.addEventListener('click', () => {
    langSwitcher.classList.toggle('is-open');
    const isOpen = langSwitcher.classList.contains('is-open')
    langToggle.setAttribute('aria-expanded', isOpen);
  });


  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape') {
      langSwitcher.classList.remove('is-open');
      langToggle.setAttribute('aria-expanded', 'false');
    }
  });

  document.addEventListener('click', (event) => {
    if (!langSwitcher.contains(event.target)){
      event.stopPropagation();
      langSwitcher.classList.remove('is-open');
      langToggle.setAttribute('aria-expanded', 'false');
    }
  });

});

