// kafelki.js
const container = document.getElementById('kafelki-container');
const dniTygodnia = ['Nd','Pn','Wt','Śr','Cz','Pt','So'];
const dzis = new Date();

for (let i = 0; i < 5; i++) {
    const data = new Date();
    data.setDate(dzis.getDate() + i);

    const dzien = dniTygodnia[data.getDay()];
    const dzienMiesiaca = data.getDate().toString().padStart(2,'0');
    const miesiac = (data.getMonth()+1).toString().padStart(2,'0');
    const rok = data.getFullYear();

    const kafelek = document.createElement('div');
    kafelek.classList.add('kafelek');
    kafelek.innerHTML = `
      <div class="dzien">${dzien}</div>
      <div class="data">${dzienMiesiaca}.${miesiac}.${rok}</div>
    `;

    kafelek.addEventListener('click', () => {
        document.querySelectorAll('.kafelek').forEach(k => k.classList.remove('selected'));
        kafelek.classList.add('selected');

        // Wywołanie funkcji do załadowania macierzy dla wybranej daty
        if (typeof loadMatrixForDate === 'function') {
            loadMatrixForDate(`${rok}-${miesiac}-${dzienMiesiaca}`);
        }
    });

    container.appendChild(kafelek);
}
