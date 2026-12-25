from django.test import SimpleTestCase

from trips.services import recommendation


def route(route_id, levels, seconds=100):
    points = [{"mile": i * 10, "level": lvl} for i, lvl in enumerate(levels)]
    return {"id": route_id, "duration_seconds": seconds, **recommendation.summarize(points)}


class RecommendationTests(SimpleTestCase):
    def test_safety_beats_speed(self):
        best, _ = recommendation.recommend([route(1, [0, 3], 10), route(2, [2, 2], 999)])
        self.assertEqual(best, 2)

    def test_time_breaks_ties(self):
        best, _ = recommendation.recommend([route(1, [0, 0], 200), route(2, [0, 0], 100)])
        self.assertEqual(best, 2)

    def test_no_travel_everywhere(self):
        self.assertIsNone(recommendation.recommend([route(1, [4, 4])])[0])

    def test_half_unknown_is_not_low(self):
        self.assertEqual(route(1, [0, None])["risk_miles"]["Unknown"], 10)
