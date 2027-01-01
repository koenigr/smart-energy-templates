NumPy – Aufgaben
Ziel
Sensordaten mit NumPy erstellen, untersuchen, verarbeiten und statistisch auswerten.

Umgebung: Google Colab
Voraussetzung: NumPy ist in Colab bereits installiert.

## Aufgabe 1 – Arrays erstellen
Erstelle ein NumPy-Array mit folgenden Temperaturmessungen:

[18.5, 21.3, 19.8, 24.5, 28.1, 15.6, 31.2]
1. Importiere NumPy als np.
2. Erzeuge ein Array temperatures.
3. Gib das Array aus.
4. Gib type, ndim, shape, size und dtype aus.
5. Erzeuge zusätzlich ein Array mit fünf Nullen und eines mit fünf Einsen.

## Aufgabe 2 – Python-Liste und NumPy-Array
1. Erzeuge eine normale Python-Liste mit den Werten [10, 20, 30, 40].
2. Multipliziere die Liste mit 2 und gib das Ergebnis aus.
3. Erzeuge aus denselben Werten ein NumPy-Array.
4. Multipliziere das Array mit 2.
5. Vergleiche die Ergebnisse: Was ist der Unterschied?

## Aufgabe 3 – Rechnen mit Arrays
Verwende das Array aus Aufgabe 1.
1. Addiere 2 zu allen Messwerten.
2. Multipliziere alle Messwerte mit 1.8 und addiere anschließend 32 (Umrechnung in Fahrenheit).
3. Berechne die Differenz zwischen jedem Messwert und 20.
4. Gib die Ergebnisse aus.

## Aufgabe 4 – Statistische Auswertung
Verwende wieder temperatures.

Berechne:
1. Mittelwert (mean)
2. Median (median)
3. Minimum und Maximum
4. Standardabweichung (std)
5. Summe aller Messwerte
Gib die Ergebnisse mit passenden Bezeichnungen aus.

## Aufgabe 5 – Filtern mit Boolean Masking
1. Erzeuge eine Maske für alle Temperaturen über 25 °C.
2. Gib die Maske aus.
3. Verwende die Maske, um nur die Temperaturen über 25 °C auszuwählen.
4. Wähle anschließend alle Temperaturen zwischen 18 °C und 25 °C aus.

## Aufgabe 6 – Mehrdimensionale Arrays und axis
Gegeben sind Messwerte von drei Sensoren über vier Zeitpunkte:
measurements = np.array([
    [18.5, 19.0, 20.1, 21.0],
    [22.0, 21.5, 22.3, 23.1],
    [16.2, 16.8, 17.1, 17.5]
])
1. Gib das Array aus.
2. Bestimme shape und ndim.
3. Berechne den Mittelwert jeder Sensorzeile (axis=1).
4. Berechne den Mittelwert jedes Messzeitpunkts (axis=0).
5. Erkläre kurz den Unterschied zwischen den beiden Ergebnissen.

## Aufgabe 7 – Fehlende Messwerte (NaN)
Gegeben sind folgende Messwerte:
temperatures = np.array([18.5, 21.3, np.nan, 24.5, 28.1])
1. Berechne den Mittelwert mit np.mean.
2. Prüfe mit np.isnan, an welchen Stellen Werte fehlen.
3. Berechne den Mittelwert mit np.nanmean.
4. Erkläre kurz, warum die Ergebnisse unterschiedlich sind.

## Aufgabe 8 – Daten umformen
Erzeuge ein Array mit den Zahlen von 1 bis 12.
1. Forme es mit reshape in ein Array mit drei Zeilen und vier Spalten um.
2. Gib das neue Array und seine shape aus.
3. Greife auf den Wert in der zweiten Zeile und dritten Spalte zu.
4. Wähle die gesamte dritte Zeile aus.


## Abschluss
Du solltest anschließend:
- NumPy-Arrays erstellen und untersuchen können.
- Rechenoperationen auf ganze Arrays anwenden können.
- einfache statistische Auswertungen durchführen können.
- Messwerte filtern und fehlende Werte behandeln können.
- mehrdimensionale Sensordaten auswerten können.