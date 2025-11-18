import sqlite3

# Ścieżka do Twojej bazy SQLite
db_path = r"E:\PLANOWANIE\PHYTON\Kręgle\harmonogram\strona\db.sqlite3"

conn = sqlite3.connect(db_path)
cur = conn.cursor()

# Sprawdź strukturę tabeli Harmonogram_rezerwacja
print("=== Struktura tabeli Harmonogram_rezerwacja ===")
cur.execute("PRAGMA table_info(Harmonogram_rezerwacja)")
columns = cur.fetchall()
for col in columns:
    print(col)

print("\n=== Rezerwacje sali cateringowej ===")
try:
    cur.execute("""
        SELECT id, DATA, SALA_CAT_OD, SALA_CAT_DO, SALA_CAT_CENA
        FROM Harmonogram_rezerwacja
        WHERE SALA_CAT=1
        ORDER BY DATA, SALA_CAT_OD
    """)
    rows = cur.fetchall()
    if rows:
        for row in rows:
            print(row)
    else:
        print("Brak rezerwacji sali cateringowej.")
except sqlite3.OperationalError as e:
    print("Błąd:", e)
    print("Sprawdź, czy kolumny SALA_CAT_OD i SALA_CAT_DO istnieją w tabeli.")

conn.close()
