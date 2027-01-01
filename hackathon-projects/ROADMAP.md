# Hackathon Preparation – Project Roadmap

Alle Projekte sind softwarebasiert. Sensoren, Haushalte und Energieanlagen werden simuliert. Es wird keine Hardware benötigt.

## Projekt 1 – MQTT Sensor Network

- Aufbau eines simulierten Netzwerks mit mehreren Sensoren und Datenquellen.
- Implementierung von MQTT-Publishern und -Subscribern mit Python.
- Verwendung von Mosquitto als MQTT-Broker.
- Übertragung strukturierter Messdaten im JSON-Format.
- Untersuchung von Topics, QoS, Nachrichtenfluss und Fehlerbehandlung.

## Projekt 2 – REST API + Dashboard

- Entwicklung einer REST API mit Python und FastAPI.
- Bereitstellung und Abruf von Energiedaten über HTTP.
- Verarbeitung von JSON-Daten und Implementierung verschiedener Endpoints.
- Entwicklung eines interaktiven Dashboards mit Streamlit.
- Visualisierung von Verbrauchs- und Erzeugungsdaten.

## Projekt 3 – Smart Energy Simulator

- Simulation eines Energiesystems mit mehreren Haushalten.
- Modellierung von Stromverbrauch und Photovoltaik-Erzeugung.
- Simulation von Batteriespeichern und Ladezuständen.
- Berechnung von Energieflüssen und Energieüberschüssen.
- Untersuchung unterschiedlicher Verbrauchs- und Erzeugungsszenarien.

## Projekt 4 – Edge Computing

- Entwicklung einer lokalen Datenverarbeitung ohne externe Cloud-Dienste.
- Containerisierung der Anwendung mit Docker.
- Aufbau einer Multi-Service-Umgebung mit Docker Compose.
- Untersuchung von Kommunikation und Datenverarbeitung zwischen Containern.
- Vergleich zentraler und verteilter Verarbeitungsansätze.

## Projekt 5 – Sensor Data Pipeline

- Aufbau einer vollständigen Pipeline für simulierte Sensordaten.
- Implementierung von Datenerfassung, Validierung und Transformation.
- Speicherung historischer Messwerte in InfluxDB.
- Verarbeitung und Abfrage von Zeitreihendaten.
- Behandlung fehlerhafter, fehlender und verspäteter Messwerte.

## Projekt 6 – Predictive Energy

- Analyse historischer Energieverbrauchsdaten mit Pandas und NumPy.
- Untersuchung von Zeitreihen, Trends und Verbrauchsmustern.
- Entwicklung eines einfachen Prognosemodells mit Scikit-learn.
- Training und Bewertung des Modells anhand geeigneter Kennzahlen.
- Vorhersage des zukünftigen Energieverbrauchs.

## Projekt 7 – Smart Grid Load Balancing

- Simulation mehrerer Haushalte mit unterschiedlichen Lastprofilen.
- Erkennung und Analyse von Lastspitzen im Energiesystem.
- Entwicklung von Algorithmen zur intelligenten Lastverteilung.
- Berücksichtigung von Batteriespeichern und dynamischen Stromtarifen.
- Vergleich verschiedener Strategien zur Lastoptimierung.

---

# Abschlussprojekt – Smart Energy Management Platform

## Ziel

Entwicklung einer integrierten Plattform zur Überwachung, Analyse und Optimierung eines simulierten Energiesystems.

## Funktionalität

- Simulation mehrerer Haushalte mit Photovoltaikanlagen, Batteriespeichern und Verbrauchern.
- MQTT-Kommunikation zwischen den simulierten Systemkomponenten.
- Bereitstellung einer REST API für Datenzugriff und Steuerung.
- Speicherung und Analyse historischer Messdaten mit InfluxDB.
- Dashboard zur Visualisierung von Energieflüssen und Verbrauch.
- ML-basierte Prognose des zukünftigen Energiebedarfs.
- Automatisches Lastmanagement und Optimierung dynamischer Stromtarife.
- Integration aller Komponenten in einer Docker-Compose-Umgebung.

## Technologie-Stack

- Python, NumPy, Pandas
- MQTT / Mosquitto
- FastAPI / REST
- InfluxDB
- Streamlit
- Scikit-learn
- Docker / Docker Compose
- Git / GitHub / GitHub Actions

## Abschluss und Ergebnis

Ein funktionsfähiges, dokumentiertes Gesamtsystem mit modularer Softwarearchitektur, automatisierten Tests, Architekturdiagramm und Präsentation.

Die Aufgabenstellung wird eigenständig bearbeitet: von der Anforderungsanalyse über Architekturentscheidungen und MVP-Entwicklung bis zur Integration und Präsentation.