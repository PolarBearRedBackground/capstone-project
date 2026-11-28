import time
from logic import vibration_intensity, DistanceFilter, Hysteresis
from sim import SimulatedSensor

sensor = SimulatedSensor()
smoother = DistanceFilter(window=7)
gate = Hysteresis()

for _ in range(60):
    distance = smoother.update(sensor.read_cm())
    level = vibration_intensity(distance) if gate.update(distance) else 0.0
    print(f"{distance:6.1f} cm  " + "#" * int(level * 20))
    time.sleep(0.1)
