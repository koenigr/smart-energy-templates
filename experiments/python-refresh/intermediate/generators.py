# Aufgabe 10 – Generators
#
# 1. Erstelle eine Generator-Funktion generate_measurements().
# 2. Sie soll nacheinander folgende Werte liefern:
#    18.5, 21.3, 19.8, 24.5, 28.1
#
# 3. Verwende yield statt return.
# 4. Iteriere mit einer for-Schleife über den Generator
#    und gib jeden Messwert aus.
#
# 5. Erstelle einen zweiten Generator mit einem Parameter n.
#    Er soll die Zahlen von 1 bis n liefern.
#
# 6. Teste ihn mit n = 5.
#
# Ziel: yield, Generator-Funktionen und lazy evaluation verstehen.

def generate_measurements():
    values = [18.5, 21.3, 19.8, 24.5, 28.1]
    yield from values


def generate_range(n):
    values = range(n)
    yield from values


for item in generate_measurements():
    print(item)

for item in generate_range(5):
    print(item)