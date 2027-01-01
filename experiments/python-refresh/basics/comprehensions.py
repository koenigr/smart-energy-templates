measurements = [8.5, 12.3, 19.8, 24.5, 28.1, 15.6, 31.2]

# 1. Erzeuge eine neue Liste mit allen Messwerten über 20 °C.
#
# 2. Erzeuge eine neue Liste, in der alle Messwerte
#    von Celsius in Fahrenheit umgerechnet sind.
#
# 3. Erzeuge ein Dictionary mit Messwert und Kategorie.
#
# Ziel: List Comprehensions und Dictionary Comprehensions

new_list = [item for item in measurements if item > 20]

fahr = [(item * 1.8 + 32) for item in measurements]

categories = {
    el: "LOW" if el < 10
    else "HIGH" if el > 25
    else "NORMAL"
    for el in measurements
}

print(categories)