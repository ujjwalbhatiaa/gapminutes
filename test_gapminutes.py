import argparse
import unittest

from gapminutes import clock, minute, span, windows


class GapTests(unittest.TestCase):
    def test_overlap_and_touch(self):
        self.assertEqual(windows((0, 60), [(10, 25), (20, 30), (30, 40)]),
                         [(0, 10), (40, 60)])

    def test_clipping_and_unsorted(self):
        self.assertEqual(windows((10, 50), [(45, 90), (0, 20), (80, 100)]),
                         [(20, 45)])

    def test_threshold(self):
        self.assertEqual(windows((0, 40), [(5, 30)], 10), [(30, 40)])

    def test_empty_and_full(self):
        self.assertEqual(windows((0, 60), []), [(0, 60)])
        self.assertEqual(windows((0, 60), [(0, 60)]), [])

    def test_validation(self):
        self.assertEqual(clock(minute("24:00")), "24:00")
        for value in ("24:01", "8:00", "12:99"):
            with self.assertRaises(argparse.ArgumentTypeError):
                minute(value)
        with self.assertRaises(argparse.ArgumentTypeError):
            span("22:00-02:00")
        with self.assertRaises(ValueError):
            windows((0, 60), [(20, 10)])
