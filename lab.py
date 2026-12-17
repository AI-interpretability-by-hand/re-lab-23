"""23 · Representation drift after fine-tuning"""
import json
from itertools import product
from statistics import mean


def todo(name):
    raise NotImplementedError(f"Complete {name} in lab.py · 请在 lab.py 补全 {name}")


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def lab23(rng):
    """Fit a coordinate rotation on anchors, then transfer a probe."""
    def rotate(x, y):
        return [-y, x]
    anchors = [(1, 0), (-1, 0), (0, 2), (0, -2)]
    # The columns are orthogonal. Least squares reduces to two projections.
    targets = [rotate(*p) for p in anchors]
    # TODO coefficient · See README.md for the exercise.
    fit = [[todo("coefficient") for y in zip(*targets)]
           for col in zip(*anchors)]
    test = list(product([1, -1], [2, -2]))
    def accuracy(w):
        return mean((dot(rotate(*p), w) > 0) == (p[0] > 0) for p in test)
    return dict(rotation=fit, original=accuracy([1, 0]), mapped=accuracy(fit[0]))


if __name__ == "__main__":
    result = lab23(None)
    print(json.dumps(result, indent=2, allow_nan=False))
