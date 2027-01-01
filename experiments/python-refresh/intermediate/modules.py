# ============================================================
# Aufgabe 6 – Module und Imports
# ============================================================
#
# Erstelle eine zweite Datei: sensor_utils.py
#
# 1. Schreibe dort eine Funktion calculate_average(measurements).
#
# 2. Schreibe eine Funktion count_above(measurements, threshold).
#
# 3. Importiere beide Funktionen in diese Datei.
#
# 4. Rufe sie mit folgender Messwertliste auf:
#
measurements = [8.5, 12.3, 19.8, 24.5, 28.1, 15.6, 31.2]
#
# 5. Gib beide Ergebnisse aus.
#
# Zusatz:
# Was bewirkt folgender Code?
#
# if __name__ == "__main__":
#     print("Script executed directly")
#
# Lernziel: Module erstellen, Funktionen importieren und
# wiederverwendbaren Code organisieren.
# ============================================================

import sensor_utils as su

print(su.calculate_average(measurements))
print(su.count_above(measurements, 15))

# Zusatz: Das ist die Routine, die ausgeführt wird,
# wenn das Script direkt aufgerufen wurde und nicht importiert