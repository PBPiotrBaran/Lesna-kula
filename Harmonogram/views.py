from django.shortcuts import render, redirect
from datetime import datetime, time
from .models import Rezerwacja
from .forms import RezerwacjaForm
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse

# --- Widoki statyczne ---
def home_view(request):
    return render(request, 'home.html')

def logowanie_view(request):
    return HttpResponse("<h2>Logowanie</h2><p>Tu będzie formularz logowania.</p>")

def kontakt_view(request):
    return HttpResponse("<h2>Kontakt</h2><p>Skontaktuj się z nami: 534-515-193 lub 503-055-668 <b>Adres email.</b></p>")

# --- Formularz rezerwacji ---
@login_required
def rezerwacja_form(request):
    if request.method == "POST":
        form = RezerwacjaForm(request.POST)
        if form.is_valid():
            # Walidacja spójności bazy
            nowa_rez = form.save(commit=False)

            konflikty = []

            # Sprawdź, czy godzina jest wolna dla każdego toru i innych atrakcji
            if nowa_rez.TOR_NR1 and Rezerwacja.objects.filter(DATA=nowa_rez.DATA, TOR_NR1=True, GODZINA=nowa_rez.TOR_NR1_GODZINA).exists():
                konflikty.append("Tor nr 1 już zarezerwowany o tej godzinie")
            if nowa_rez.TOR_NR2 and Rezerwacja.objects.filter(DATA=nowa_rez.DATA, TOR_NR2=True, GODZINA=nowa_rez.TOR_NR2_GODZINA).exists():
                konflikty.append("Tor nr 2 już zarezerwowany o tej godzinie")
            if nowa_rez.TOR_NR3 and Rezerwacja.objects.filter(DATA=nowa_rez.DATA, TOR_NR3=True, GODZINA=nowa_rez.TOR_NR3_GODZINA).exists():
                konflikty.append("Tor nr 3 już zarezerwowany o tej godzinie")
            if nowa_rez.CYMBER and Rezerwacja.objects.filter(DATA=nowa_rez.DATA, CYMBER=True, GODZINA=nowa_rez.CYMBER_GODZINA).exists():
                konflikty.append("Cymbergaj już zarezerwowany o tej godzinie")
            if nowa_rez.BILARD and Rezerwacja.objects.filter(DATA=nowa_rez.DATA, BILARD=True, GODZINA=nowa_rez.BILARD_GODZINA).exists():
                konflikty.append("Bilard już zarezerwowany o tej godzinie")
            if nowa_rez.SALA_CAT and Rezerwacja.objects.filter(DATA=nowa_rez.DATA, SALA_CAT=True, SALA_CAT_GODZINA=nowa_rez.SALA_CAT_GODZINA).exists():
                konflikty.append("Sala cateringowa już zarezerwowana o tej godzinie")

            if konflikty:
                return render(request, "rezerwacje/form.html", {"form": form, "errors": konflikty})

            nowa_rez.save()
            return redirect("rezerwacje_dzien")  # po zapisaniu przekieruj na widok macierzy
    else:
        form = RezerwacjaForm()

    return render(request, "rezerwacje/form.html", {"form": form})

# --- Widok macierzy rezerwacji ---
@login_required
def rezerwacje_dzien(request):
    data_str = request.GET.get("data")
    if data_str:
        try:
            wybrana_data = datetime.strptime(data_str, "%Y-%m-%d").date()
        except ValueError:
            wybrana_data = datetime.today().date()
    else:
        wybrana_data = datetime.today().date()

    godziny = [time(h, 0) for h in range(9, 24)]
    rezerwacje = Rezerwacja.objects.filter(DATA=wybrana_data)

    def szczegoly(qs, typ, godz):
        if qs.exists():
            r = qs.first()
            dane = {"zajety": True, "id": r.id, "nazwisko": "", "telefon": "", "cena": "", "uwagi": r.UWAGI}

            if typ == "tor1":
                dane.update({
                    "nazwisko": r.TOR_NR1_NAZWISKO,
                    "telefon": r.TOR_NR1_TELEFON,
                    "cena": r.TOR_NR1_CENA
                })
            elif typ == "tor2":
                dane.update({
                    "nazwisko": r.TOR_NR2_NAZWISKO,
                    "telefon": r.TOR_NR2_TELEFON,
                    "cena": r.TOR_NR2_CENA
                })
            elif typ == "tor3":
                dane.update({
                    "nazwisko": r.TOR_NR3_NAZWISKO,
                    "telefon": r.TOR_NR3_TELEFON,
                    "cena": r.TOR_NR3_CENA
                })
            elif typ == "cymber":
                dane.update({"cena": r.CYMBER_CENA})
            elif typ == "bilard":
                dane.update({"cena": r.BILARD_CENA})
            elif typ == "sala":
                if r.SALA_CAT_GODZINA == godz:
                    dane.update({"cena": r.SALA_CAT_CENA})
                else:
                    return {"zajety": False, "uwagi": ""}
            return dane
        return {"zajety": False, "uwagi": ""}

    def filtr_godz(qs, pole, godz):
        return qs.filter(**{pole: godz.strftime("%H:%M:%S")})

    macierz = []
    for godz in godziny:
        macierz.append({
            "godzina": godz.strftime("%H:%M"),
            "pola": [
                ("tor1", szczegoly(filtr_godz(rezerwacje.filter(TOR_NR1=True), "GODZINA", godz), "tor1", godz)),
                ("tor2", szczegoly(filtr_godz(rezerwacje.filter(TOR_NR2=True), "GODZINA", godz), "tor2", godz)),
                ("tor3", szczegoly(filtr_godz(rezerwacje.filter(TOR_NR3=True), "GODZINA", godz), "tor3", godz)),
                ("cymber", szczegoly(filtr_godz(rezerwacje.filter(CYMBER=True), "GODZINA", godz), "cymber", godz)),
                ("bilard", szczegoly(filtr_godz(rezerwacje.filter(BILARD=True), "GODZINA", godz), "bilard", godz)),
                ("sala", szczegoly(filtr_godz(rezerwacje.filter(SALA_CAT=True), "SALA_CAT_GODZINA", godz), "sala", godz)),
            ],
        })

    return render(request, "rezerwacje/macierz.html", {
        "wybrana_data": wybrana_data,
        "macierz": macierz,
    })
