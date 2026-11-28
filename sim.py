import itertools

class SimulatedSensor:
    """Replays an obstacle approaching, then moving away, forever."""
    def __init__(self, max_cm=300):
        approach = list(range(max_cm, 5, -10))
        retreat = list(range(5, max_cm, 10))
        self._values = itertools.cycle(approach + retreat)

    def read_cm(self):
        return float(next(self._values))
