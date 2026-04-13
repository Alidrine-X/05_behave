# Formel för konvertering mellan temperaturenheter:
# C = (F - 32) / 1.8
# F = 1.8 * C + 32

class TemperatureManager:
    def __init__(self, unit, value):
        self.unit = unit
        self.value = value

    def fahrenheit_to_celsius(self):
        return (self.value - 32) / 1.8

    def celsius_to_fahrenheit(self):
        return (self.value * 1.8) + 32





