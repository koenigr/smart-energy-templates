# Aufgabe 3 – Kontrollstrukturen
#
# Gegeben:
measurements = [8.5, 12.3, 19.8, 24.5, 28.1, 15.6, 31.2]
#
# 1. Iteriere über alle Messwerte und gib sie aus.
#
# 2. Zähle, wie viele Messwerte über 20 °C liegen.
#
# 3. Klassifiziere die Messwerte:
#    < 10 °C  -> "LOW"
#    10–25 °C -> "NORMAL"
#    > 25 °C  -> "HIGH"
#
# 4. Berechne, wie viele Messwerte in jeder Kategorie liegen.
#
# Ziel: for-Schleifen, if/elif/else und Zählervariablen
# praktisch anwenden.

class_meas = {
    "LOW": 0,
    "NORMAL": 0,
    "HIGH": 0
}

count_20 = 0
for el in measurements:
    if el > 20:
        count_20 += 1
print(count_20)

for el in measurements:
    print(el)
    if el < 10:
        class_meas["LOW"] += 1
    elif el > 25:
        class_meas["HIGH"] += 1
    else:
        class_meas["NORMAL"] += 1


print(f'values under 10: {class_meas["LOW"]}')
print(class_meas["NORMAL"])
print(class_meas["HIGH"])