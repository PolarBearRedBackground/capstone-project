MIN_LEVEL = 0.25   # small motors stall at very low power, so never go below this

def vibration_intensity(distance_cm, threshold_cm=120, min_cm=15):
    """Return a motor level from 0.0 (off) to 1.0 (full strength)."""
    if distance_cm >= threshold_cm:
        return 0.0            # far away: no vibration
    if distance_cm <= min_cm:
        return 1.0            # very close: full vibration
    closeness = (threshold_cm - distance_cm) / (threshold_cm - min_cm)
    return MIN_LEVEL + (1 - MIN_LEVEL) * closeness