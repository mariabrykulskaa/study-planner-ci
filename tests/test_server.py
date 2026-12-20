import unittest
from http import HTTPStatus

from app.server import response_for


class StudyPlannerTests(unittest.TestCase):
    def test_health(self):
        self.assertEqual(response_for("/health"), (HTTPStatus.OK, {"status": "ok"}))

    def test_plan_divides_all_minutes(self):
        for minutes, topics, expected in (
            (20, 2, [10, 10]),
            (25, 3, [9, 8, 8]),
            (3, 3, [1, 1, 1]),
        ):
            with self.subTest(minutes=minutes, topics=topics):
                self.assertEqual(
                    response_for(f"/plan?minutes={minutes}&topics={topics}"),
                    (HTTPStatus.OK, {"minutes_per_topic": expected}),
                )

    def test_invalid_plan_returns_bad_request(self):
        for query in (
            "minutes=2&topics=3",
            "minutes=1441&topics=3",
            "minutes=100&topics=101",
            "minutes=25&topics=0",
            "minutes=x&topics=2",
            "minutes=25",
            "minutes=25&minutes=30&topics=2",
            "minutes=25&topics=",
        ):
            with self.subTest(query=query):
                status, payload = response_for(f"/plan?{query}")
                self.assertEqual(status, HTTPStatus.BAD_REQUEST)
                self.assertTrue(payload["error"])

    def test_missing_endpoint(self):
        status, _ = response_for("/missing")
        self.assertEqual(status, HTTPStatus.NOT_FOUND)

    def test_malformed_url(self):
        status, _ = response_for("http://[")
        self.assertEqual(status, HTTPStatus.BAD_REQUEST)
