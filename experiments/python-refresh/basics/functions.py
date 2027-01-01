measurements = [8.5, 12.3, 19.8, 24.5, 28.1, 15.6, 31.2]

# 1. Schreibe eine Funktion calculate_average(),
#    die den Durchschnitt berechnet.

# 2. Schreibe eine Funktion count_above(),
#    die zählt, wie viele Messwerte über einem
#    übergebenen Grenzwert liegen.

# 3. Rufe beide Funktionen auf und gib die Ergebnisse aus.

def calculate_average():
    avg = sum(measurements) / len(measurements)
    return avg


def count_above(limit):
    above = 0
    for el in measurements:
        if el > limit:
            above += 1
    return above


print(calculate_average())
print(count_above(15))