# ============================================================
# Aufgabe 7 – Dateioperationen
# ============================================================
#
# 1. Erstelle eine Textdatei "measurements.txt".
#
# 2. Schreibe folgende Messwerte hinein (jeweils eine Zeile):
#    18.5
#    21.3
#    19.8
#    24.5
#    28.1
#
# 3. Lies die Datei wieder ein.
#
# 4. Wandle die eingelesenen Strings in Floats um.
#
# 5. Berechne den Durchschnitt der Messwerte.
#
# Lernziel:
# - open()
# - read() / write()
# - with open(...)
# - String zu Float konvertieren
# ============================================================

from pathlib import Path

dateipfad = Path(__file__).parent / "measurements.txt"

avg = 0
count = 0
with dateipfad.open("r", encoding="utf-8") as datei:
    for zeile in datei:
        avg += float(zeile)
        count += 1
avg = avg / count
print(avg)