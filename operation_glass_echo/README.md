# Operation Glass Echo

| Category | Points | Solves |
|----------|--------|--------|
| `misc` | - | - |

## Description

The challenge provides an image watermarking script and 40 evidence PNGs. The
goal is to identify which images carry the watermark and use their order to
recover the flag.

## Attachments

- [`embedder.py`](embedder.py) is the supplied watermarking script.
- [`evidence/`](evidence/) contains the 40 evidence images.

## Solution

- [`solution.py`](solution.py) scores the images and prints the flag.
- [`SOLUTION.md`](SOLUTION.md) explains the detector and how to run it.
