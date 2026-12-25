from django.test import SimpleTestCase

from trips.services import risk


def level(wind=0, rain=0, snow=0, load=0):
    return risk.classify({"wind_mph": wind, "rain_in": rain, "snow_in": snow}, load)


class RiskTests(SimpleTestCase):
    def test_wind_thresholds(self):
        for wind, expected in [(24.9, 0), (25, 1), (35, 2), (45, 3), (55, 4)]:
            self.assertEqual(level(wind=wind), expected, wind)

    def test_load_overrides(self):
        self.assertEqual(level(wind=45, load=30_000), risk.SEVERE)
        self.assertEqual(level(wind=45, load=30_001), risk.NO_TRAVEL)
        self.assertEqual(level(wind=35, load=40_000), risk.HIGH)
        self.assertEqual(level(wind=35, load=40_001), risk.SEVERE)

    def test_rain_and_snow(self):
        for rain, expected in [(0.09, 0), (0.10, 1), (0.25, 2), (0.50, 3), (1.0, 3), (1.01, 4)]:
            self.assertEqual(level(rain=rain), expected, rain)
        for snow, expected in [(0.4, 0), (0.5, 1), (1.0, 2), (2.0, 3), (3.0, 3), (3.1, 4)]:
            self.assertEqual(level(snow=snow), expected, snow)

    def test_worst_wins_and_unknown(self):
        self.assertEqual(level(wind=26, rain=0.6), risk.SEVERE)
        self.assertIsNone(risk.classify(None, 0))
