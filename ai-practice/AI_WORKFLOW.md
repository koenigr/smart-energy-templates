# AI_WORKFLOW.md
## Persönlicher Workflow für KI-gestützte Softwareentwicklung

**Ziel:** Codex systematisch kennenlernen und für die Vorbereitung und Durchführung des Smart-Energy-Hackathons einsetzen.

**Grundprinzip:** KI übernimmt einen großen Teil der Implementierungsarbeit. Ich behalte den Überblick über Architektur, Entscheidungen, Qualität und Funktionsweise.

---

# 1. Grundregeln

1. Erst verstehen, dann implementieren.
2. Große Aufgaben in kleine, überprüfbare Schritte zerlegen.
3. Vor größeren Änderungen einen Plan erstellen lassen.
4. Bestehenden Code und Projektstruktur respektieren.
5. Änderungen grundsätzlich mit Git nachvollziehen.
6. Tests nicht überspringen.
7. KI-Ergebnisse kritisch überprüfen.
8. Keine Commits, Pushes oder externen Änderungen ohne meine Zustimmung.
9. Entscheidungen und wichtige Erkenntnisse dokumentieren.
10. Nicht mehr Agenten, Regeln und Tools einführen als tatsächlich benötigt.

## Arbeitszyklus

```text
ANALYSE
   ↓
PLANUNG
   ↓
IMPLEMENTIERUNG
   ↓
TESTS
   ↓
CODE REVIEW
   ↓
GIT DIFF PRÜFEN
   ↓
COMMIT
```

# 2. Ein neues Projekt starten

## Schritt 1 – Projektverzeichnis erstellen

Im Terminal:

```bash
mkdir smart-energy-project
cd smart-energy-project
git init
```

Anschließend Codex starten:

```bash
codex
```

Alternativ das Projektverzeichnis in der Codex Desktop-App öffnen.

## Schritt 2 – Codex kennenlernen lassen

Erster Prompt:

```text
Wir starten ein neues Softwareprojekt für den Smart-Energy-Hackathon.

Analysiere zunächst das aktuelle Arbeitsverzeichnis.

Erkläre:
1. Welche Dateien und Verzeichnisse vorhanden sind.
2. Welche Projektstruktur du vorschlägst.
3. Welche grundlegenden Entscheidungen noch offen sind.
4. Welche Technologien für das Projekt infrage kommen könnten.

Erstelle noch keine Dateien und implementiere nichts.
Stelle zunächst deine Analyse vor.
```

## Schritt 3 – Projektstruktur planen

Nach der ersten Analyse:

```text
Erstelle einen Vorschlag für die Projektstruktur.

Berücksichtige:
- klare Trennung der Komponenten
- nachvollziehbare Architektur
- Tests
- Dokumentation
- einfache lokale Entwicklungsumgebung
- spätere Erweiterbarkeit

Erkläre kurz die Aufgaben der einzelnen Verzeichnisse.

Warte mit der Umsetzung auf meine Zustimmung.
```

## Schritt 4 – AGENTS.md erstellen

Mit:

```text
/init
```

Codex erstellt einen ersten Entwurf einer `AGENTS.md`.

Anschließend überprüfen und anpassen.

Die Datei enthält dauerhafte Projektregeln:

- Projektziel
- Architektur
- verwendete Technologien
- Coding-Konventionen
- Build- und Testanweisungen
- Regeln für Änderungen
- Dokumentationsanforderungen

Wichtig: AGENTS.md schlank halten.

## Schritt 5 – Git-Grundstruktur sichern

```bash
git status
git add .
git commit -m "Initial project setup"
```

Nur committen, wenn die Dateien geprüft wurden.

---

# 3. Standardworkflow für jede Aufgabe

Diesen Ablauf zunächst konsequent befolgen.

### Phase A – Analyse

Prompt:

```text
Analysiere die Aufgabe und die relevanten
Bestandteile des bestehenden Projekts.

Lies die geltenden AGENTS.md-Anweisungen.

Erkläre:
- Was bereits vorhanden ist.
- Welche Komponenten betroffen sind.
- Welche Abhängigkeiten bestehen.
- Welche Probleme oder Risiken du erkennst.

Ändere noch keinen Code.
```

### Phase B – Planung

```text
Erstelle einen konkreten Implementierungsplan.

Teile die Aufgabe in kleine Schritte auf.

Nenne:
- betroffene Dateien
- geplante Änderungen
- mögliche Seiteneffekte
- notwendige Tests
- erwartetes Ergebnis

Warte auf meine Freigabe.
```

### Phase C – Implementierung

Nach Freigabe:

```text
Setze ausschließlich den freigegebenen Plan um.

Beachte:
- bestehende Architektur
- vorhandene Coding-Konventionen
- möglichst kleine Änderungen
- keine unnötigen Abhängigkeiten

Erkläre wichtige Entscheidungen.
Beginne keine zusätzlichen Aufgaben.
```

### Phase D – Tests

```text
Führe die relevanten Tests aus.

Prüfe:
- Funktionalität
- Fehlerbehandlung
- Randfälle
- mögliche Regressionen

Dokumentiere die tatsächlichen Testergebnisse.
Behaupte nicht, dass etwas getestet wurde,
wenn es nicht ausgeführt wurde.
```

### Phase E – Review

```text
Überprüfe deine Änderungen kritisch.

Suche nach:
- Logikfehlern
- unnötiger Komplexität
- Sicherheitsproblemen
- fehlender Fehlerbehandlung
- fehlenden Tests
- unbeabsichtigten Änderungen

Nimm zunächst keine weiteren Änderungen vor.
Berichte deine Ergebnisse.
```

Zusätzlich:

```text
/review
```

### Phase F – Abschluss

Vor dem Commit:

```bash
git status
git diff
git diff --check
```

Danach:

- Änderungen selbst überprüfen.
- Testergebnisse nachvollziehen.
- Commit erstellen.
- Nächste Aufgabe festlegen.

---

# 4. Wichtige Codex-Kommandos

Die folgenden Slash-Kommandos beziehen sich auf die interaktive Codex-CLI.

| Kommando | Funktion | Wann verwenden? |
|---|---|---|
| `/init` | AGENTS.md erstellen | Neues Projekt |
| `/model` | Modell und Reasoning-Aufwand auswählen | Modell wechseln |
| `/status` | Sitzungsinformationen anzeigen | Aktuelle Konfiguration prüfen |
| `/usage` | Nutzung und Limits anzeigen | Verbrauch kontrollieren |
| `/plan` | Planungsmodus aktivieren | Vor größeren Aufgaben |
| `/review` | Änderungen überprüfen | Nach Implementierungen |
| `/diff` | Git-Diff anzeigen | Änderungen kontrollieren |
| `/compact` | Gesprächskontext komprimieren | Lange Sitzungen |
| `/recap` | Gespräch zusammenfassen | Zwischenstand erhalten |
| `/clear` | Neue Unterhaltung beginnen | Kontext zurücksetzen |
| `/new` | Neue Unterhaltung starten | Neue Aufgabe |
| `/resume` | Frühere Unterhaltung fortsetzen | Arbeit wieder aufnehmen |
| `/fork` | Unterhaltung abzweigen | Alternative Lösung untersuchen |
| `/rename` | Unterhaltung umbenennen | Übersicht behalten |
| `/permissions` | Berechtigungen einstellen | Zugriffsrechte kontrollieren |
| `/skills` | Skills anzeigen | Erweiterungen kennenlernen |
| `/quit` | Codex verlassen | Sitzung beenden |

Nicht jedes Kommando ist in jeder Codex-Oberfläche verfügbar.

## Besonders wichtig: /clear, /model und /usage

Diese drei Kommandos würde ich von Anfang an regelmäßig nutzen.

**`/clear`**

- Startet eine neue Unterhaltung.
- Setzt den bisherigen Gesprächskontext zurück.
- Gut für eine neue, unabhängige Aufgabe.
- Änderungen am Projekt bleiben erhalten.

**`/model`**

- Modell auswählen.
- Reasoning-Aufwand einstellen.
- Bei komplexen Architekturentscheidungen gegebenenfalls mehr Reasoning verwenden.
- Bei einfachen Aufgaben reicht eine schnellere Einstellung.

**`/usage`**

- Nutzung und verfügbare Limits kontrollieren.
- Gerade bei längeren Hackathon-Vorbereitungen sinnvoll.

Zusätzlich ist `/status` interessant, weil es Informationen über das aktuelle Modell, den Kontext und die Sitzung liefert.

---

# 5. Wichtige Terminal-Kommandos

Diese Befehle sind keine Codex-Kommandos, sondern normale Shell- und Git-Befehle.

| Kommando | Funktion |
|---|---|
| `pwd` | Aktuelles Verzeichnis |
| `ls -la` | Dateien anzeigen |
| `cd projektname` | Verzeichnis wechseln |
| `mkdir name` | Verzeichnis erstellen |
| `codex` | Codex starten |
| `git status` | Git-Status |
| `git diff` | Änderungen anzeigen |
| `git add .` | Änderungen vormerken |
| `git commit -m "..."` | Commit erstellen |
| `git log --oneline` | Commit-Historie |
| `git branch` | Branches anzeigen |
| `git switch -c name` | Neuen Branch erstellen |

Wichtig: Git ist dein Sicherheitsnetz. Nicht blind Änderungen übernehmen.

---

# 6. Gute Prompt-Techniken

## Präzise Aufgaben formulieren

Ein guter Prompt enthält:

1. Kontext: Worum geht es?
2. Ziel: Was soll erreicht werden?
3. Umfang: Was soll geändert werden?
4. Grenzen: Was darf nicht geändert werden?
5. Überprüfung: Woran erkennen wir Erfolg?

## Nützliche Zusatzfragen

Diese Fragen regelmäßig verwenden:

- Welche Alternativen gibt es?
- Warum bevorzugst du diese Lösung?
- Welche Annahmen triffst du?
- Welche Risiken bestehen?
- Was könnte später problematisch werden?
- Wie können wir die Lösung testen?
- Was sollte ich als Entwicklerin daran verstehen?

## Wichtige Regel

Nicht jede Aufgabe sofort an Codex delegieren.

Manchmal zunächst fragen:

```text
Erkläre mir zunächst das zugrunde liegende Konzept.
Nenne ein einfaches Beispiel.

Noch keine Implementierung.
```

---

# 7. Umgang mit längeren Sitzungen

Nicht jede Aufgabe benötigt eine neue Unterhaltung.

**Gleiche Aufgabe, gleicher Kontext:**
- Unterhaltung fortsetzen.
- Bei Bedarf `/compact` verwenden.

**Neue, unabhängige Aufgabe:**
- `/new` oder `/clear`.

**Alternative Lösung untersuchen:**
- `/fork`.

**Längere Pause:**
- `/recap` verwenden.
- Wichtige Entscheidungen und Zwischenstände dokumentieren.

Wichtige Informationen gehören nicht ausschließlich in den Gesprächsverlauf. Sie gehören in die Projektdateien.

---

# 8. Lernplan: Die ersten 14 Tage mit Codex

Ziel ist zunächst nicht maximale Produktivität, sondern ein sicherer Umgang mit dem Werkzeug.

## Woche 1 – Grundlagen

**Tag 1: Codex kennenlernen**
- Neues Projekt öffnen.
- `/status`, `/model`, `/usage` ausprobieren.
- Codex die Projektstruktur analysieren lassen.
- Verschiedene Prompts testen.

**Tag 2: AGENTS.md**
- `/init` ausprobieren.
- AGENTS.md lesen.
- Regeln verstehen und anpassen.
- Codex fragen, welche Regeln es berücksichtigt.

**Tag 3: Analyse und Planung**
- Eine kleine Funktion als Aufgabe auswählen.
- Analyse durchführen lassen.
- Implementierungsplan erstellen lassen.
- Plan kritisch überprüfen.
- Erst danach freigeben.

**Tag 4: Implementierung**
- Kleine Funktion implementieren lassen.
- Änderungen nachvollziehen.
- Fragen zur Implementierung stellen.
- Git-Diff untersuchen.

**Tag 5: Tests**
- Tests erstellen lassen.
- Tests ausführen.
- Fehler bewusst provozieren.
- Fehlerbehebung nachvollziehen.

**Tag 6: Code Review**
- `/review` ausprobieren.
- Codex nach Schwachstellen suchen lassen.
- Ergebnisse selbst überprüfen.
- Änderungen gegebenenfalls korrigieren.

**Tag 7: Wiederholung**
- Eine kleine Aufgabe vollständig durchführen.
- Den gesamten Workflow selbstständig anwenden.
- Erkenntnisse dokumentieren.

## Woche 2 – Produktiver arbeiten

**Tag 8: Projektarchitektur**
- Komponenten und Abhängigkeiten untersuchen.
- Architekturdiagramm erstellen lassen.
- Entscheidungen hinterfragen.

**Tag 9: Größere Aufgaben**
- Eine Aufgabe in mehrere Teilaufgaben zerlegen.
- Schrittweise implementieren.
- Zwischenergebnisse überprüfen.

**Tag 10: Git**
- Branches ausprobieren.
- Änderungen vergleichen.
- Commits erstellen.
- Einen früheren Stand wiederherstellen üben.

**Tag 11: Kontextmanagement**
- `/compact`, `/clear`, `/new`, `/resume` ausprobieren.
- Unterschiede verstehen.
- Mit längeren Sitzungen experimentieren.

**Tag 12: Effizienz**
- Gute Prompts sammeln.
- Wiederkehrende Aufgaben identifizieren.
- Erste eigene Prompt-Vorlagen erstellen.

**Tag 13: Selbstständige Entwicklung**
- Eine kleine Funktion möglichst eigenständig spezifizieren.
- Codex implementieren lassen.
- Tests und Review durchführen.

**Tag 14: Rückblick**
- Was funktioniert gut?
- Wo macht Codex Fehler?
- Welche Aufgaben kann ich zuverlässig delegieren?
- Welche Kenntnisse fehlen mir noch?
- Welche Regeln gehören in mein Template-Repository?

---

# 9. Vorbereitung auf Claude Code

Wenn Claude Code später dazukommt, soll nicht alles neu aufgebaut werden.

Ziel ist eine möglichst werkzeugunabhängige Struktur:

```text
project/
│
├── AGENTS.md
├── AI_WORKFLOW.md
├── README.md
├── docs/
│   ├── architecture.md
│   └── decisions.md
│
├── src/
├── tests/
└── ...
```

Die dauerhaften Projektregeln und die Entwicklungsdokumentation sollen möglichst von beiden Werkzeugen genutzt werden können.

Codex und Claude Code werden anschließend anhand derselben Aufgaben verglichen.

Vergleichskriterien:
- Codequalität
- Zuverlässigkeit
- Planung
- Fehlerbehandlung
- Umgang mit bestehendem Code
- Testqualität
- Tokenverbrauch und Geschwindigkeit

---

# 10. Persönliche Grundregel

**Ich bin für das Ergebnis verantwortlich, nicht die KI.**

Codex darf:
- analysieren
- planen
- implementieren
- testen
- dokumentieren
- Fehler suchen

Ich entscheide:
- was gebaut wird
- welche Architektur verwendet wird
- welche Änderungen übernommen werden
- wann eine Aufgabe abgeschlossen ist
- wann ein Commit erstellt wird

Das Ziel ist nicht, möglichst viel Code durch KI produzieren zu lassen.

Das Ziel ist, mit KI in kurzer Zeit eine funktionierende, nachvollziehbare und qualitativ gute Softwarelösung zu entwickeln.