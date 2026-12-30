import math
import runpy
import unittest
from pathlib import Path


sphere = runpy.run_path(str(Path(__file__).with_name("distance over sphere.py")))


def coordinates(latitude, longitude):
    return [math.radians(latitude - 90), math.radians(longitude)]


class DistanceTests(unittest.TestCase):
    radius = sphere["rearth"]

    def distance(self, start, end):
        return sphere["domath"](coordinates(*start), coordinates(*end))

    def test_identical_point(self):
        point = (37.42, -122.08)
        self.assertEqual(self.distance(point, point), 0.0)

    def test_tiny_equatorial_longitude(self):
        expected = self.radius * math.radians(1e-8)
        self.assertAlmostEqual(self.distance((0, 0), (0, 1e-8)), expected, delta=1e-9)

    def test_tiny_latitude_change(self):
        expected = self.radius * math.radians(1e-7)
        self.assertAlmostEqual(self.distance((45, 30), (45 + 1e-7, 30)), expected, delta=1e-8)

    def test_equatorial_arc(self):
        expected = self.radius * math.radians(1)
        self.assertAlmostEqual(self.distance((0, 90), (0, 91)), expected, delta=1e-7)

    def test_antimeridian_crossing(self):
        expected = self.radius * math.radians(2)
        self.assertAlmostEqual(self.distance((0, 179), (0, -179)), expected, delta=1e-7)

    def test_antipodal_points(self):
        self.assertAlmostEqual(self.distance((0, 0), (0, 180)), self.radius * math.pi, delta=1e-7)

    def test_nearly_antipodal_points(self):
        expected = self.radius * math.radians(180 - 1e-8)
        self.assertAlmostEqual(self.distance((0, 0), (0, 180 - 1e-8)), expected, delta=1e-7)

    def test_symmetry(self):
        start, end = (23.5, -75.2), (-34.1, 151.3)
        self.assertAlmostEqual(self.distance(start, end), self.distance(end, start), delta=1e-7)


if __name__ == "__main__":
    unittest.main()
