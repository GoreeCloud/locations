#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Compares the distances of engine/geo.codi with the same formula in Python's own mathematics.

Usage: distances.py PROGRAM   (engine/measure.codi, built)

The points are made from a fixed seed, so every run asks the same questions. A second formula, the angle between two
vectors, checks that the first one is right and not only the same on both sides.
"""
import math
import random
import subprocess
import sys

RADIUS = 6371008.8


def haversine(a, b):
    p, q = math.radians(a[0]), math.radians(b[0])
    h = math.sin((p - q) / 2) ** 2 + math.cos(p) * math.cos(q) * math.sin(math.radians(a[1] - b[1]) / 2) ** 2
    return 2 * RADIUS * math.asin(min(1.0, math.sqrt(h)))


def vectors(a, b):
    def v(p):
        lat, lon = map(math.radians, p)
        return math.cos(lat) * math.cos(lon), math.cos(lat) * math.sin(lon), math.sin(lat)
    (x, y, z), (u, w, t) = v(a), v(b)
    cross = math.hypot(y * t - z * w, z * u - x * t, x * w - y * u)
    return RADIUS * math.atan2(cross, x * u + y * w + z * t)


def pairs():
    r = random.Random(20261226)
    edge = [(90, 0), (-90, 0), (0, 180), (0, -180), (0, 0), (89.9999999, 179.9999999), (-89.9999999, -179.9999999), (45, 90)]
    yield from ((a, b) for a in edge for b in edge)
    for i in range(20000):
        a = (round(math.degrees(math.asin(r.uniform(-1, 1))), 7), round(r.uniform(-180, 180), 7))
        if i % 2:
            b = (round(math.degrees(math.asin(r.uniform(-1, 1))), 7), round(r.uniform(-180, 180), 7))
        else:
            near = 10 ** r.uniform(-7, 1)
            b = (round(max(-90, min(90, a[0] + r.uniform(-near, near))), 7), round((a[1] + r.uniform(-near, near) + 180) % 360 - 180, 7))
        yield a, b


def main():
    asked = list(pairs())
    said = subprocess.run([sys.argv[1]], input="".join(f"{a[0]:.7f} {a[1]:.7f} {b[0]:.7f} {b[1]:.7f}\n" for a, b in asked), capture_output=True, text=True, check=True, timeout=60).stdout.split("\n")[:-1]
    assert len(said) == len(asked), f"{len(asked)} questions, {len(said)} answers"
    worst = 0.0
    for (a, b), answer in zip(asked, said):
        got = float(answer)
        for right in (haversine(a, b), vectors(a, b)):
            # Close to the far side of the Earth the first formula loses digits, in every language.
            room = 0.001 if right < 20000000 else 1.0
            assert abs(got - right) <= room, f"{a} {b}: {got}, expected {right}"
            if right < 20000000:
                worst = max(worst, abs(got - right))
    print(f"{len(asked)} distances agree with both formulas; the largest difference is {worst * 1000:.6f} mm")


main()
