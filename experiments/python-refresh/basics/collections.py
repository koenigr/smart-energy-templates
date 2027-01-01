# ============================================================
# Aufgabe 2 – Python Collections
# ============================================================
#
# Teil A – Lists
#
# 1. Erstelle eine Liste mit zehn Temperaturmessungen.
# 2. Gib die Anzahl der Messwerte aus.
# 3. Berechne Minimum, Maximum und Durchschnitt.
# 4. Sortiere die Liste aufsteigend.
# 5. Füge einen weiteren Messwert hinzu.
# 6. Entferne einen Messwert.

temperatures = [23, 25, 25, 58, 13, 41, 51, 13, 25, 43]
print(len(temperatures))
print(min(temperatures))
print(max(temperatures))

avg = 0
for el in temperatures:
    avg += el
avg = avg / len(temperatures)
print(avg)

temperatures.sort()
print(temperatures)

temperatures.append(23)
temperatures.remove(41)
print(temperatures)

# Teil B – Tuples
#
# 1. Speichere die Koordinaten eines Sensors in einem Tuple
#    (latitude, longitude).
# 2. Lies beide Werte einzeln aus.
# 3. Versuche, einen Wert zu verändern. Was passiert?

coordinates = (78, 123)
latitude = coordinates[0]
longitude = coordinates[1]

# coordinates[0] = 2 <- does not support item assignment

# Teil C – Dictionaries
#
# Erstelle ein Dictionary für einen Sensor mit folgenden Daten:
# - id: "TEMP_001"
# - temperature: 23.7
# - humidity: 58
# - active: True
#
# 1. Gib die Sensor-ID aus.
# 2. Ändere die Temperatur.
# 3. Füge einen Zeitstempel hinzu.
# 4. Iteriere über alle Schlüssel und Werte.
# 5. Prüfe, ob der Schlüssel "pressure" existiert.

ex_dict = {
    "id": "TEMP_001",
    "temperature": 23.7,
    "humidity": 58,
    "active": True
}

print(ex_dict["id"])
ex_dict["temperature"] = 22.3

ex_dict.update({"Zeitstempel": "heute"})

for key, value in ex_dict.items():
    print(f"{key}: {value}")

print("pressure" in ex_dict)

# Teil D – Sets
#
# 1. Erstelle eine Liste mit mehreren Sensor-IDs,
#    einschließlich Duplikaten.
# 2. Wandle sie in ein Set um.
# 3. Gib die Anzahl der eindeutigen IDs aus.
# 4. Füge eine neue ID hinzu.
# 5. Entferne eine ID.

sensor_ids_list = [1, 2, 3, 2, 3, 4, 5]
sensor_ids_set = set(sensor_ids_list)
count = len(sensor_ids_set)
print(count)
sensor_ids_set.add(7)
sensor_ids_set.remove(3)