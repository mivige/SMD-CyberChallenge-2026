"""Decode an SMDCC flag from a set of evidence images.

For each evidence PNG, convert the pixels to brightness values and
apply a discrete cosine transform (DCT) to each complete 16x16 block.
Compare selected frequency coefficients to score how closely the image
matches the watermark. In sorted file order binarize the scores,
turn scores above the threshold into 1s and the rest into 0s.
The threshold defaults to 0. Print the resulting bits as a hexadecimal flag.
"""

from pathlib import Path
import numpy as np
from PIL import Image
from scipy.fft import dctn


EVIDENCE_DIR = Path(__file__).parent
BLOCK_SIZE = 16
LUMA_WEIGHTS = np.array([0.2126, 0.7152, 0.0722])
# Each pair compares frequencies with their row and column indices swapped.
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
TARGET_DIFFERENCE = 0.020
TARGET_TOLERANCE = 0.004
SMALL_DIFFERENCE_LIMIT = 0.010


def score_image(image_path: Path) -> np.float64:
    """Measure how strongly an image matches the watermark's frequency pattern."""
    with Image.open(image_path) as image:
        rgb_pixels = np.array(image.convert("RGB"))

    # Combine the RGB channels into one brightness channel scaled from 0 to 1.
    # @ is matrix multiplication, which sums the weighted channels for each pixel.
    luma = (rgb_pixels @ LUMA_WEIGHTS) / 255.0

    # Crop partial blocks at the bottom and right edges.
    height, width = luma.shape
    block_rows, block_columns = height // BLOCK_SIZE, width // BLOCK_SIZE
    cropped_luma = luma[: block_rows * BLOCK_SIZE, : block_columns * BLOCK_SIZE]

    # Put the two pixel axes last so the DCT transforms each block independently.
    blocks = cropped_luma.reshape(block_rows, BLOCK_SIZE, block_columns, BLOCK_SIZE)
    blocks = blocks.transpose(0, 2, 1, 3)
    coefficients = dctn(blocks, axes=(-2, -1), norm="ortho")

    differences = np.abs(
        [
            coefficients[..., first_row, first_column]
            - coefficients[..., second_row, second_column]
            for (first_row, first_column), (second_row, second_column) in COEFFICIENT_PAIRS
        ]
    )

    # The watermark pushes small differences toward the target magnitude.
    near_target = np.abs(differences - TARGET_DIFFERENCE) < TARGET_TOLERANCE
    small_differences = differences < SMALL_DIFFERENCE_LIMIT
    return np.mean(near_target) - np.mean(small_differences)


def main() -> None:
    scores = []
    # Score each evidence image and print the results.
    print("EVIDENCE\t SCORE")
    for image_path in sorted(EVIDENCE_DIR.rglob("evidence_*.png")):
        score = score_image(image_path)
        scores.append(score)
        print(image_path.name, round(score, 3))

    # Each sorted image contributes one bit. Use the full scores for comparison.
    threshold_input = input("\nThreshold (default 0): ").strip()
    threshold = float(threshold_input or "0")
    bits = "".join("1" if score > threshold else "0" for score in scores)
    print(f"\nSMDCC{{{int(bits, 2):010x}}}")


if __name__ == "__main__":
    main()
