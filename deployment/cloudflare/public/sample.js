const names = ['marke', 'modell', 'rad', 'fall'];
const form = document.getElementById('selectors');
names.forEach((name, index) => {
  form.elements[name].addEventListener('change', () => {
    names.slice(index + 1).forEach(next => { form.elements[next].value = ''; });
    form.requestSubmit();
  });
});
document.querySelector('.sample-sheet')?.addEventListener('click', async event => {
  const action = event.target.closest('[data-sheet-action]')?.dataset.sheetAction;
  if (action === 'preview') {
    const active = document.body.classList.toggle('sample-print-preview');
    event.target.textContent = active ? 'Zurück zur Auswahl' : 'Druckansicht öffnen';
    window.scrollTo(0, 0);
  }
  if (action === 'print') window.print();
  if (action === 'copy') {
    const status = document.getElementById('sheet-action-status');
    try {
      await navigator.clipboard.writeText(document.querySelector('.sample-sheet article').innerText);
      status.textContent = 'Auftragsblatt kopiert.';
    } catch {
      status.textContent = 'Kopieren nicht verfügbar. Text kann markiert werden.';
    }
  }
});
