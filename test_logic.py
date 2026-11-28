import unittest
from logic import vibration_intensity, DistanceFilter

class IntensityTests(unittest.TestCase):
    def test_off_when_far(self):
        self.assertEqual(vibration_intensity(200), 0.0)
        self.assertEqual(vibration_intensity(120), 0.0)

    def test_full_when_very_close(self):
        self.assertEqual(vibration_intensity(15), 1.0)
        self.assertEqual(vibration_intensity(3), 1.0)

    def test_gets_stronger_as_it_gets_closer(self):
        levels = [vibration_intensity(d) for d in (110, 80, 50, 20)]
        self.assertEqual(levels, sorted(levels))

    def test_never_below_minimum_when_on(self):
        self.assertGreaterEqual(vibration_intensity(119), 0.25)

class FilterTests(unittest.TestCase):
    def test_first_reading_is_returned(self):
        self.assertEqual(DistanceFilter().update(50), 50)

    def test_ignores_single_outlier(self):
        f = DistanceFilter(3)
        f.update(100)
        f.update(100)
        self.assertEqual(f.update(5), 100)

if __name__ == "__main__":
    unittest.main()
