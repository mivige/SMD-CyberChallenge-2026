#!/usr/bin/env python3
"""Embed a seed-randomized local-DCT watermark into an RGB image."""

from __future__ import annotations

import argparse
import secrets
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image


BLOCK_SIZE = 16
DEFAULT_MARGIN = 0.020
COEFFICIENT_PAIRS = (
    ((1, 2), (2, 1)),
    ((1, 4), (4, 1)),
    ((2, 5), (5, 2)),
    ((3, 5), (5, 3)),
    ((3, 7), (7, 3)),
    ((4, 8), (8, 4)),
    ((5, 9), (9, 5)),
    ((6, 10), (10, 6)),
    ((7, 11), (11, 7)),
    ((8, 12), (12, 8)),
)
LUMA_WEIGHTS = np.array((0.2126, 0.7152, 0.0722), dtype=np.float64)


@lru_cache(maxsize=None)
def dct_matrix(size: int = BLOCK_SIZE) -> np.ndarray:
    positions = np.arange(size, dtype=np.float64)
    frequencies = np.arange(size, dtype=np.float64)[:, None]
    matrix = np.sqrt(2.0 / size) * np.cos(
        np.pi * (2.0 * positions + 1.0) * frequencies / (2.0 * size)
    )
    matrix[0] = 1.0 / np.sqrt(size)
    return matrix


def embed_array(
    rgb: np.ndarray,
    *,
    seed: int | None = None,
    margin: float = DEFAULT_MARGIN,
) -> tuple[np.ndarray, int]:

    if rgb.ndim != 3 or rgb.shape[2] != 3 or rgb.dtype != np.uint8:
        raise ValueError("expected an HxWx3 uint8 RGB array")
    if margin <= 0.0:
        raise ValueError("margin must be positive")

    if seed is None:
        seed = secrets.randbits(128)
    rng = np.random.default_rng(seed)

    pixels = rgb.astype(np.float64) / 255.0
    luminance = pixels @ LUMA_WEIGHTS
    marked_luminance = luminance.copy()
    transform = dct_matrix()

    height, width = luminance.shape
    usable_height = height - height % BLOCK_SIZE
    usable_width = width - width % BLOCK_SIZE
    for top in range(0, usable_height, BLOCK_SIZE):
        for left in range(0, usable_width, BLOCK_SIZE):
            block = luminance[
                top : top + BLOCK_SIZE,
                left : left + BLOCK_SIZE,
            ]
            coefficients = transform @ block @ transform.T
            random_bits = rng.integers(0, 2, size=len(COEFFICIENT_PAIRS))

            for bit, (first, second) in zip(random_bits, COEFFICIENT_PAIRS):
                difference = coefficients[first] - coefficients[second]
                if abs(difference) >= margin:
                    continue

                target = margin if bit else -margin
                adjustment = (target - difference) / 2.0
                coefficients[first] += adjustment
                coefficients[second] -= adjustment

            marked_luminance[
                top : top + BLOCK_SIZE,
                left : left + BLOCK_SIZE,
            ] = transform.T @ coefficients @ transform

    luminance_delta = marked_luminance - luminance
    watermarked = pixels + luminance_delta[:, :, None]
    watermarked = np.clip(np.rint(watermarked * 255.0), 0, 255).astype(np.uint8)
    return watermarked, seed


def load_rgb(path: Path) -> np.ndarray:
    with Image.open(path) as image:
        return np.asarray(image.convert("RGB"), dtype=np.uint8)


def save_rgb(path: Path, rgb: np.ndarray) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(rgb, mode="RGB").save(path, format="PNG", compress_level=9)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument(
        "--seed",
        type=lambda value: int(value, 0),
        help="testing only; accepts decimal or 0x-prefixed integers",
    )
    parser.add_argument("--margin", type=float, default=DEFAULT_MARGIN)
    args = parser.parse_args()

    result, seed = embed_array(
        load_rgb(args.input), seed=args.seed, margin=args.margin
    )
    save_rgb(args.output, result)
    print(f"embedded randomized watermark with seed 0x{seed:032x}")


if __name__ == "__main__":
    main()
