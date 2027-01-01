# ============================================================
# Aufgabe 8 – Exceptions
# ============================================================
#
# 1. Versuche, den String "abc" in einen Float umzuwandeln.
#    Fange den entstehenden Fehler mit try/except ab.
#
# 2. Versuche, eine nicht existierende Datei zu öffnen.
#    Behandle den Fehler entsprechend.
#
# 3. Schreibe eine Funktion validate_temperature(value),
#    die prüft, ob ein übergebener Wert eine gültige Zahl ist.
#
#    Bei ungültigen Werten soll eine ValueError-Exception
#    ausgelöst werden.
#
# Lernziel:
# - try / except
# - Umgang mit Fehlern
# - raise
# ============================================================

try:
	float("abc")
except ValueError:
	print("Not convertable")

try:
	open("NotExistent", "r")
except FileNotFoundError:
	print("File not found")

def validate_temperature(value):
	try:
		float(value)
	except (ValueError, TypeError):
		raise ValueError("Temperature must be a number")

	if float(value) < -273.15:
		raise ValueError("Not a valid temperature")

validate_temperature(20)