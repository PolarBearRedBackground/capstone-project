from logic import vibration_intensity

for d in [200, 120, 100, 60, 30, 10]:
    print(d, "cm ->", round(vibration_intensity(d), 2))
