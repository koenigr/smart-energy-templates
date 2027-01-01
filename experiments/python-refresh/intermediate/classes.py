# Aufgabe 9 – Classes
#
# 1. Erstelle eine Klasse Sensor.
# 2. Der Konstruktor soll folgende Attribute entgegennehmen:
#    - sensor_id
#    - temperature
#    - humidity
#
# 3. Implementiere eine Methode display_info(),
#    die alle drei Attribute ausgibt.
#
# 4. Implementiere eine Methode update_temperature(new_value),
#    die die Temperatur aktualisiert.
#
# 5. Erstelle zwei Sensor-Objekte mit unterschiedlichen Werten.
# 6. Rufe display_info() auf und aktualisiere eine Temperatur.
#
# Ziel: Klassen, Objekte, __init__, self und Methoden verstehen.

class Sensor:
	def __init__(self, sensor_id, temperature, humidity):
		self.sensor_id = sensor_id
		self.temperature = temperature
		self.humidity = humidity

	def display_info(self):
		print(f"Sensor id: {self.sensor_id}")
		print(f"Temperature: {self.temperature}")
		print(f"Humidity: {self.humidity}")

	def update_temperature(self, new_value):
		self.temperature = new_value

sensor1 = Sensor(1, 20, 50)
sensor2 = Sensor(2, 23, 40)

sensor1.display_info()
sensor1.update_temperature(33)