sensor_id = "TEMP_001"
temperature = 23.7
humidity = 58
sensor_active = True
last_measurement = None

print(type(sensor_id))
print(type(temperature))
print(type(humidity))
print(type(sensor_active))
print((type(last_measurement)))

temperature_int = int(temperature)

print(temperature_int)
print(type(temperature_int))

print(float("24.8"))

diff = temperature - float("24.8")
print(diff)
print(f"{diff:.1f}")

# Unterschied zwischen None, False, 0:
# None ist, wenn kein Wert gesetzt wurde
# False ist bool
# 0 ist eine Zahl, kann aber als False interpretiert werden