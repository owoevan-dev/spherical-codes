"""Verify the 842-point spherical code in 12 dimensions with integer arithmetic."""

from hashlib import sha256
from itertools import combinations
import json
from math import isqrt
from pathlib import Path
import re


HERE = Path(__file__).resolve().parent
COORDINATES = HERE.parent / "coordinates" / "12-842.txt"
CERTIFICATE = HERE / "certificate.json"


def parse_row(line):
    """Multiply all components by 10**43, which preserves each direction."""
    fields = line.split(",")
    if len(fields) != 12 or not all(re.fullmatch(r"-?0\.[0-9]{43}", s) for s in fields):
        raise ValueError("Expected 12 coordinates with 43 decimal places each.")
    vector = [int(s.replace(".", "")) for s in fields]
    norm_squared = sum(x * x for x in vector)
    if norm_squared == 0:
        raise ValueError("A zero vector has no direction.")
    return vector, norm_squared


def decimal_string(value, places):
    whole, fractional = divmod(value, 10**places)
    return f"{whole}.{fractional:0{places}d}"


def ceiling(n, d, places):
    """Round sqrt(n/d) upward, including the case of an exact decimal."""
    scaled = n * 10**(2 * places)
    k = isqrt(scaled // d)
    if k * k * d < scaled:
        k += 1
    return decimal_string(k, places)


def verify(raw):
    rows = [parse_row(line) for line in raw.decode("ascii").splitlines()]
    if len(rows) != 842:
        raise ValueError("Expected 842 rows.")

    n, d = 0, 1
    pair = None
    pairs = above_half = 0
    for i, j in combinations(range(len(rows)), 2):
        pairs += 1
        x, xx = rows[i]
        y, yy = rows[j]
        dot = sum(a * b for a, b in zip(x, y))
        # The maximum in this code is positive. Only positive cosines can
        # attain it or exceed one half. Their squares have the same order.
        if dot <= 0:
            continue
        u, v = dot * dot, xx * yy
        if 4 * u > v:
            above_half += 1
        if u * d > n * v:
            n, d = u, v
            pair = [i + 1, j + 1]

    if pairs != 354061 or pair is None or n >= d:
        raise ValueError("Unexpected pair count or degenerate configuration.")

    # At 60 decimal places the maximum lies in [k, k + 1) / 10**60.
    k = isqrt(n * 10**120 // d)
    return {
        "sha256": sha256(raw).hexdigest(),
        "dimension": 12,
        "points": len(rows),
        "pairs": pairs,
        "pair_one_based": pair,
        "max_cosine_lower_inclusive": decimal_string(k, 60),
        "max_cosine_upper_exclusive": decimal_string(k + 1, 60),
        "ceiling_12": ceiling(n, d, 12),
        "ceiling_15": ceiling(n, d, 15),
        "pairs_above_one_half": above_half,
        "is_kissing_arrangement": above_half == 0,
    }


if __name__ == "__main__":
    result = verify(COORDINATES.read_bytes())
    if result != json.loads(CERTIFICATE.read_bytes()):
        raise SystemExit("Verification failed. The computed result differs from the certificate.")
    print(json.dumps(result, indent=2))
