import unittest

from enterprise.analytics_rules import (
    average_daily_rate,
    cancellation_rate,
    growth_rate,
    moving_average,
    percentile,
    revenue_per_vehicle,
    summarize,
    utilization,
)


class EnterpriseAnalyticsRulesTests(unittest.TestCase):
    def test_kpi_metrics(self):
        self.assertEqual(utilization(15, 20), 75.0)
        self.assertEqual(utilization(0, 0), 0.0)
        self.assertEqual(average_daily_rate(10000, 10), 1000.0)
        self.assertEqual(revenue_per_vehicle(12000, 4), 3000.0)
        self.assertEqual(cancellation_rate(2, 10), 20.0)

    def test_summarize_percentile_growth_and_moving_average(self):
        stats = summarize([10, 20, 30, 40])
        self.assertEqual(stats["sum"], 100)
        self.assertEqual(stats["mean"], 25.0)
        self.assertEqual(percentile([10, 20, 30, 40], 50), 25.0)
        self.assertEqual(growth_rate(100, 125), 25.0)
        self.assertIsNone(growth_rate(0, 10))
        self.assertEqual(moving_average([10, 20, 30, 40], 2), [15.0, 25.0, 35.0])

    def test_invalid_inputs_raise(self):
        with self.assertRaises(ValueError):
            utilization(25, 20)
        with self.assertRaises(ValueError):
            percentile([], 50)
        with self.assertRaises(ValueError):
            moving_average([1, 2], 0)


if __name__ == "__main__":
    unittest.main()
