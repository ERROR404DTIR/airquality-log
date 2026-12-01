import unittest
from main import summarize

class AirQualityTests(unittest.TestCase):
    def test_daily_average(self):
        rows=[{"timestamp":"2026-01-01T00:00:00Z","pm25":"10","pm10":"20"},{"timestamp":"2026-01-01T01:00:00Z","pm25":"20","pm10":"30"}]
        out=summarize(rows)
        self.assertEqual(out["days"][0]["pm25"]["mean"],15)
    def test_negative_is_reported(self):
        out=summarize([{"timestamp":"2026-01-01T00:00:00Z","pm25":"-1","pm10":"2"}])
        self.assertEqual(out["valid_rows"],0)
        self.assertEqual(len(out["issues"]),1)
if __name__=="__main__": unittest.main()
