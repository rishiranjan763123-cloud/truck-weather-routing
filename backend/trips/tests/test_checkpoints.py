from datetime import datetime, timedelta, timezone

from django.test import SimpleTestCase

from trips.services import checkpoints


class CheckpointTests(SimpleTestCase):
    def test_spacing_and_eta(self):
        start = datetime(2026, 1, 1, tzinfo=timezone.utc)
        result = checkpoints.build([(30, -97), (31, -97)], 60, 3600, start, 25)
        self.assertEqual([c["mile"] for c in result], [0, 25, 50, 60])
        self.assertEqual(result[-1]["eta"], start + timedelta(hours=1))
