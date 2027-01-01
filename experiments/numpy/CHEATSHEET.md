# NumPy Cheatsheet

## 1. Was ist NumPy?

**NumPy (Numerical Python)** ist eine Python-Bibliothek für effiziente
numerische Berechnungen und die Verarbeitung von Arrays.

``` python
import numpy as np

temperatures = np.array([18.5, 21.3, 19.8, 24.5])
```

Der zentrale Datentyp ist das `ndarray` (NumPy-Array).

## 2. Python-Liste vs. NumPy-Array

``` python
values = [10, 20, 30]
print(values * 2)  # [10, 20, 30, 10, 20, 30]

values = np.array([10, 20, 30])
print(values * 2)  # [20 40 60]
```

NumPy führt mathematische Operationen elementweise auf dem gesamten
Array aus. Das nennt man **Vektorisierung**.

## 3. Arrays erstellen

``` python
a = np.array([1, 2, 3, 4])  # aus einer Liste
b = np.zeros(5)             # fünf Nullen
c = np.ones(5)              # fünf Einsen
d = np.arange(0, 10)        # 0 bis 9
e = np.linspace(0, 100, 5)  # fünf gleichmäßig verteilte Werte
```

`arange(start, stop, step)` erzeugt Werte in einem Schrittintervall; der
Endwert ist ausgeschlossen.\
`linspace(start, stop, num)` erzeugt eine festgelegte Anzahl gleichmäßig
verteilter Werte; standardmäßig ist der Endwert eingeschlossen.

## 4. Dimensionen und Eigenschaften

``` python
measurements = np.array([
    [18, 20, 22],
    [25, 26, 27],
    [15, 16, 17]
])

measurements.ndim   # Anzahl der Dimensionen
measurements.shape  # Größe je Dimension, hier (3, 3)
measurements.size   # Gesamtzahl der Elemente
measurements.dtype  # Datentyp der Elemente
```

-   **1D:** eine Messreihe
-   **2D:** beispielsweise mehrere Sensoren mit mehreren Messzeitpunkten
-   **3D und höher:** zusätzliche Dimensionen, etwa weitere Gruppen oder
    Messreihen

## 5. Mathematische Operationen

``` python
values = np.array([10, 20, 30, 40])

values + 5
values - 2
values * 2
values / 10
values ** 2
```

Die Operation wird jeweils auf jedes Element angewendet.

Vergleiche funktionieren ebenfalls elementweise:

``` python
values > 20
# array([False, False, True, True])
```

## 6. Statistische Funktionen

``` python
values = np.array([18.5, 21.3, 19.8, 24.5, 28.1])

np.mean(values)    # Mittelwert
np.median(values)  # Median
np.min(values)     # Minimum
np.max(values)     # Maximum
np.std(values)     # Standardabweichung
np.var(values)     # Varianz
np.sum(values)     # Summe
```

## 7. Indexing und Slicing

Indizes beginnen bei `0`.

``` python
values = np.array([10, 20, 30, 40, 50])

values[0]      # erstes Element: 10
values[-1]     # letztes Element: 50
values[1:4]    # Elemente an Index 1, 2 und 3
```

Bei 2D-Arrays:

``` python
measurements[0, 1]  # erste Zeile, zweite Spalte
measurements[1, :]  # gesamte zweite Zeile
measurements[:, 0]  # gesamte erste Spalte
```

## 8. Boolean Masking -- Daten filtern

Eine Bedingung erzeugt ein Array aus `True` und `False`. Dieses kann
direkt zum Filtern verwendet werden.

``` python
temperatures = np.array([18, 22, 27, 15, 31])

mask = temperatures > 25
hot_values = temperatures[mask]

# Ergebnis: array([27, 31])
```

Kurzform:

``` python
hot_values = temperatures[temperatures > 25]
```

Nützlich, um beispielsweise Grenzwertüberschreitungen oder bestimmte
Messbereiche zu finden.

## 9. Mehrdimensionale Berechnungen: axis

``` python
data = np.array([
    [10, 20, 30],
    [15, 25, 35]
])

np.mean(data, axis=0)  # Mittelwert je Spalte: array([12.5, 22.5, 32.5])
np.mean(data, axis=1)  # Mittelwert je Zeile: array([20., 25.])
```

Merke:

-   `axis=0`: Die Zeilenachse wird reduziert; das Ergebnis enthält einen
    Wert pro Spalte.
-   `axis=1`: Die Spaltenachse wird reduziert; das Ergebnis enthält
    einen Wert pro Zeile.

## 10. Reshape -- Array umformen

``` python
values = np.array([1, 2, 3, 4, 5, 6])
matrix = values.reshape(2, 3)

# array([[1, 2, 3],
#        [4, 5, 6]])
```

Die Gesamtzahl der Elemente muss gleich bleiben.

## 11. Broadcasting

NumPy kann Arrays und einzelne Werte unterschiedlicher Form miteinander
verrechnen, wenn ihre Dimensionen kompatibel sind.

``` python
temperatures = np.array([18, 20, 22])
corrected = temperatures + 2

# array([20, 22, 24])
```

Der einzelne Wert `2` wird auf alle Elemente angewendet. Das nennt man
**Broadcasting**.

## 12. Fehlende oder ungültige Werte: NaN

`NaN` steht für „Not a Number" und wird häufig verwendet, um fehlende
numerische Werte darzustellen.

``` python
values = np.array([18.5, 21.3, np.nan, 24.5])

np.isnan(values)  # erkennt NaN-Werte
np.nanmean(values)  # Mittelwert ohne NaN-Werte
```

Weitere nützliche Funktionen sind `np.nansum()`, `np.nanmin()` und
`np.nanmax()`.

Achtung: `NaN` ist nicht automatisch dasselbe wie `None` oder ein leerer
CSV-Eintrag. Beim Einlesen müssen fehlende Werte gegebenenfalls
ausdrücklich behandelt werden.

## 13. Zufallswerte erzeugen

Praktisch für Simulationen und Tests:

``` python
rng = np.random.default_rng(42)

values = rng.random(5)          # fünf Werte zwischen 0 und 1
integers = rng.integers(0, 100, size=5)  # fünf ganze Zahlen von 0 bis 99
```

Der feste Seed `42` sorgt dafür, dass die Ergebnisse reproduzierbar
sind.

## 14. NumPy im Python-Ökosystem

  Bibliothek     Typischer Zweck
  -------------- -------------------------------------------------
  NumPy          Numerische Berechnungen und Arrays
  Pandas         Tabellen und strukturierte Daten
  Matplotlib     Diagramme und Visualisierung
  SciPy          Fortgeschrittene wissenschaftliche Berechnungen
  Scikit-learn   Machine Learning

Typischer Datenanalyse-Workflow:

**Daten einlesen → mit Pandas strukturieren → mit NumPy berechnen → mit
Matplotlib visualisieren**

## Das Wichtigste zum Merken

  -----------------------------------------------------------------------
  Aufgabe                             NumPy-Befehl
  ----------------------------------- -----------------------------------
  Array erstellen                     `np.array()`

  Nullen / Einsen                     `np.zeros()`, `np.ones()`

  Zahlenbereich                       `np.arange()`, `np.linspace()`

  Dimensionen prüfen                  `.ndim`, `.shape`, `.size`,
                                      `.dtype`

  Statistiken                         `np.mean()`, `np.median()`,
                                      `np.std()`, `np.min()`, `np.max()`

  Filtern                             `array[array > grenzwert]`

  Fehlende Werte erkennen             `np.isnan()`

  Mittelwert ohne NaN                 `np.nanmean()`

  Umformen                            `.reshape()`

  Zufallswerte                        `np.random.default_rng()`
  -----------------------------------------------------------------------

**Merksatz:** NumPy ermöglicht es, numerische Daten effizient als Arrays
zu speichern, zu filtern und mathematisch zu verarbeiten -- häufig ohne
selbst Schleifen schreiben zu müssen.
