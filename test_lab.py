import math
import unittest
from lab import lab23


def same(value, expected):
    if isinstance(expected, (float, int)):
        if not math.isclose(value, expected, rel_tol=1e-9, abs_tol=1e-10):
            raise AssertionError(f"Observed {value}, expected {expected}")
    else:
        for x, y in zip(value, expected, strict=True):
            same(x, y)


class Chapter23(unittest.TestCase):
    def test_experiment(self):
        r = lab23(None)
        same(r['mapped'], 1)
        same(r['original'], .5)


if __name__ == "__main__":
    unittest.main()
