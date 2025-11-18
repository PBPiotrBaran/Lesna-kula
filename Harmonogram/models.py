from django.core.exceptions import ValidationError
from django.db import models

class Rezerwacja(models.Model):
    DATA = models.DateField(verbose_name="Data rezerwacji")
    GODZINA = models.TimeField(verbose_name="Godzina ogólna rezerwacji")

    # --- TORY ---
    TOR_NR1 = models.BooleanField(default=False, verbose_name="Tor nr 1 (zarezerwowany)")
    TOR_NR1_NAZWISKO = models.CharField(max_length=100, blank=True, null=True, verbose_name="Nazwisko (Tor nr 1)")
    TOR_NR1_TELEFON = models.CharField(max_length=20, blank=True, null=True, verbose_name="Telefon (Tor nr 1)")
    TOR_NR1_GODZINA = models.TimeField(blank=True, null=True, verbose_name="Godzina rezerwacji (Tor nr 1)")
    TOR_NR1_CENA = models.DecimalField(max_digits=8, decimal_places=2, blank=True, null=True, verbose_name="Cena (Tor nr 1)")

    TOR_NR2 = models.BooleanField(default=False, verbose_name="Tor nr 2 (zarezerwowany)")
    TOR_NR2_NAZWISKO = models.CharField(max_length=100, blank=True, null=True, verbose_name="Nazwisko (Tor nr 2)")
    TOR_NR2_TELEFON = models.CharField(max_length=20, blank=True, null=True, verbose_name="Telefon (Tor nr 2)")
    TOR_NR2_GODZINA = models.TimeField(blank=True, null=True, verbose_name="Godzina rezerwacji (Tor nr 2)")
    TOR_NR2_CENA = models.DecimalField(max_digits=8, decimal_places=2, blank=True, null=True, verbose_name="Cena (Tor nr 2)")

    TOR_NR3 = models.BooleanField(default=False, verbose_name="Tor nr 3 (zarezerwowany)")
    TOR_NR3_NAZWISKO = models.CharField(max_length=100, blank=True, null=True, verbose_name="Nazwisko (Tor nr 3)")
    TOR_NR3_TELEFON = models.CharField(max_length=20, blank=True, null=True, verbose_name="Telefon (Tor nr 3)")
    TOR_NR3_GODZINA = models.TimeField(blank=True, null=True, verbose_name="Godzina rezerwacji (Tor nr 3)")
    TOR_NR3_CENA = models.DecimalField(max_digits=8, decimal_places=2, blank=True, null=True, verbose_name="Cena (Tor nr 3)")

    # --- CYMBERGAJ ---
    CYMBER = models.BooleanField(default=False, verbose_name="Cymbergaj (zarezerwowany)")
    CYMBER_GODZINA = models.TimeField(blank=True, null=True, verbose_name="Godzina rezerwacji (Cymbergaj)")
    CYMBER_CENA = models.DecimalField(max_digits=8, decimal_places=2, blank=True, null=True, verbose_name="Cena (Cymbergaj)")

    # --- BILARD ---
    BILARD = models.BooleanField(default=False, verbose_name="Bilard (zarezerwowany)")
    BILARD_GODZINA = models.TimeField(blank=True, null=True, verbose_name="Godzina rezerwacji (Bilard)")
    BILARD_CENA = models.DecimalField(max_digits=8, decimal_places=2, blank=True, null=True, verbose_name="Cena (Bilard)")

    # --- SALA CATERINGOWA ---
    SALA_CAT = models.BooleanField(default=False, verbose_name="Sala cateringowa (zarezerwowana)")
    SALA_CAT_GODZINA = models.TimeField(blank=True, null=True, verbose_name="Godzina rezerwacji (Sala cateringowa)")
    SALA_CAT_CENA = models.DecimalField(max_digits=8, decimal_places=2, blank=True, null=True,
                                        verbose_name="Cena (Sala cateringowa)")

    # --- UWAGI ---
    UWAGI = models.TextField(blank=True, null=True, verbose_name="Uwagi")

    class Meta:
        verbose_name = "Rezerwacja"
        verbose_name_plural = "Rezerwacje"
        ordering = ["DATA", "GODZINA"]

    def __str__(self):
        return f"{self.DATA} {self.GODZINA}"

    def clean(self):
        """
        Walidacja spójności rezerwacji z komunikatami w języku polskim.
        """
        obiekty = [
            ("TOR_NR1", self.TOR_NR1, "TOR_NR1_GODZINA", "TOR_NR1_CENA", "Tor nr 1"),
            ("TOR_NR2", self.TOR_NR2, "TOR_NR2_GODZINA", "TOR_NR2_CENA", "Tor nr 2"),
            ("TOR_NR3", self.TOR_NR3, "TOR_NR3_GODZINA", "TOR_NR3_CENA", "Tor nr 3"),
            ("CYMBER", self.CYMBER, "CYMBER_GODZINA", "CYMBER_CENA", "Cymbergaj"),
            ("BILARD", self.BILARD, "BILARD_GODZINA", "BILARD_CENA", "Bilard"),
            ("SALA_CAT", self.SALA_CAT, "SALA_CAT_GODZINA", "SALA_CAT_CENA", "Sala cateringowa"),
        ]

        błędy = {}

        for nazwa, zajety, godz_field, cena_field, label in obiekty:
            if zajety:
                godz = getattr(self, godz_field)
                cena = getattr(self, cena_field)
                if godz is None:
                    błędy[godz_field] = f"{label}: jeśli obiekt jest zajęty, godzina rezerwacji musi być ustawiona."
                if cena is None:
                    błędy[cena_field] = f"{label}: jeśli obiekt jest zajęty, cena musi być ustawiona."

        # Sprawdzenie kolizji w bazie
        konflikt_qs = Rezerwacja.objects.filter(DATA=self.DATA)
        if self.pk:
            konflikt_qs = konflikt_qs.exclude(pk=self.pk)

        for nazwa, zajety, godz_field, cena_field, label in obiekty:
            if zajety:
                godz = getattr(self, godz_field)
                filtry = {nazwa: True}
                if nazwa == "SALA_CAT":
                    filtry["SALA_CAT_GODZINA"] = godz
                else:
                    filtry[godz_field] = godz
                if konflikt_qs.filter(**filtry).exists():
                    błędy[godz_field] = f"{label} jest już zarezerwowany o tej godzinie."

        if błędy:
            raise ValidationError(błędy)

