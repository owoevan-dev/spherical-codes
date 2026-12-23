# Spherical codes

**Evan Chou · 2026**

This repository contains coordinates and an exact check of the smallest angle between distinct points on a unit sphere.

| Dimension | Points | Maximum cosine¹ | Minimum angle (approx.) |
| ---: | ---: | ---: | ---: |
| 12 | [842](coordinates/12-842.txt) | **0.500828143871** | 59.9451953° |

¹ Rounded upward to 12 decimal places. A smaller maximum cosine gives a larger minimum angle.

As of 23 December 2026 (UTC), this was the lowest maximum cosine listed for 842 points in 12 dimensions in the [Table of spherical codes](https://dspace.mit.edu/handle/1721.1/153543). A configuration derived in part from Vadim Borisov’s previous entry (0.500882587095) helped guide a later stage of the search.

Each line of the [coordinate file](coordinates/12-842.txt) gives one vector with 12 comma-separated decimal components. Normalize each vector to unit length. The closest pair occurs on lines 7 and 10, counting from 1.

A kissing arrangement requires a minimum angle of at least 60°. This configuration falls short of that threshold. No optimality is claimed.

## Verify

From the repository root, run the following command with Python 3.10 or later. It needs only the standard library.

```sh
python verification/verify.py
```

The [verifier](verification/verify.py) checks all 354,061 pairs using integer arithmetic and compares the result and file digest with the [certificate](verification/certificate.json). The maximum cosine rounded upward to 15 decimal places is **0.500828143870255**.

## Contributions

I proposed search directions and guided the project. OpenAI Codex developed and ran the numerical search and verification code.

[References and acknowledgments](REFERENCES.md)

## Licensing

The verification script is released under the [MIT License](https://opensource.org/license/mit).

I dedicate the coordinate data to the public domain under [CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/), to the extent that I hold copyright or related rights in it.

Attribution is appreciated but not required for the coordinate data.
