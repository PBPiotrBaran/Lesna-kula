from django.contrib import admin
from .models import Rezerwacja


@admin.register(Rezerwacja)
class RezerwacjaAdmin(admin.ModelAdmin):
    list_display = ("DATA", "GODZINA", "TOR_NR1", "TOR_NR2", "TOR_NR3", "CYMBER", "BILARD", "SALA_CAT")
    list_filter = ("DATA", "TOR_NR1", "TOR_NR2", "TOR_NR3", "CYMBER", "BILARD", "SALA_CAT")
    search_fields = ("TOR_NR1_NAZWISKO", "TOR_NR2_NAZWISKO", "TOR_NR3_NAZWISKO")

    fieldsets = (
        ("Dane podstawowe", {
            "fields": ("DATA", "GODZINA", "UWAGI"),
        }),
        ("Tor nr 1", {
            "fields": (
                "TOR_NR1",
                ("TOR_NR1_NAZWISKO", "TOR_NR1_TELEFON"),
                ("TOR_NR1_GODZINA", "TOR_NR1_CENA"),
            ),
            "classes": ("collapse",),
        }),
        ("Tor nr 2", {
            "fields": (
                "TOR_NR2",
                ("TOR_NR2_NAZWISKO", "TOR_NR2_TELEFON"),
                ("TOR_NR2_GODZINA", "TOR_NR2_CENA"),
            ),
            "classes": ("collapse",),
        }),
        ("Tor nr 3", {
            "fields": (
                "TOR_NR3",
                ("TOR_NR3_NAZWISKO", "TOR_NR3_TELEFON"),
                ("TOR_NR3_GODZINA", "TOR_NR3_CENA"),
            ),
            "classes": ("collapse",),
        }),
        ("Cymbergaj", {
            "fields": (
                "CYMBER",
                ("CYMBER_GODZINA", "CYMBER_CENA"),
            ),
            "classes": ("collapse",),
        }),
        ("Bilard", {
            "fields": (
                "BILARD",
                ("BILARD_GODZINA", "BILARD_CENA"),
            ),
            "classes": ("collapse",),
        }),
        ("Sala cateringowa", {
            "fields": (
                "SALA_CAT",
                ("SALA_CAT_GODZINA", "SALA_CAT_CENA"),
            ),
            "classes": ("collapse",),
        }),
    )

    change_list_template = "admin/rezerwacja_changelist.html"

    # 🔧 Automatyczne przepisywanie godzin z GODZINA do wszystkich kategorii
    def save_model(self, request, obj, form, change):
        """Ustawia godziny rezerwacji dla wszystkich kategorii zgodnie z polem GODZINA"""
        if obj.GODZINA:
            # Uzupełnij godziny tylko, jeśli pole jest ustawione
            obj.TOR_NR1_GODZINA = obj.TOR_NR1_GODZINA or obj.GODZINA
            obj.TOR_NR2_GODZINA = obj.TOR_NR2_GODZINA or obj.GODZINA
            obj.TOR_NR3_GODZINA = obj.TOR_NR3_GODZINA or obj.GODZINA
            obj.CYMBER_GODZINA = obj.CYMBER_GODZINA or obj.GODZINA
            obj.BILARD_GODZINA = obj.BILARD_GODZINA or obj.GODZINA
            obj.SALA_CAT_GODZINA = obj.SALA_CAT_GODZINA or obj.GODZINA

        super().save_model(request, obj, form, change)

