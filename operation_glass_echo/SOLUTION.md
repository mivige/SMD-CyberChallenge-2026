# Operation Glass Echo solution notes

The watermarking script converts each image to brightness values and uses a
discrete cosine transform (DCT) to represent each 16×16 block in terms of
spatial frequencies. It checks selected pairs of DCT coefficients. When a
pair's difference is smaller than the default margin in magnitude, the
embedder moves it to either `+0.020` or `-0.020`. The sign is randomized, so
the detector looks at the magnitude. [Watermarking source](embedder.py)

## Scoring and decoding

1. Convert each evidence PNG to brightness values and apply the DCT to each
   complete 16×16 block.
2. Compute the absolute differences for the same coefficient pairs as the
   embedder. Score the image by subtracting the fraction of differences below
   `0.010` from the fraction within `0.004` of `0.020`. The tolerance allows
   for changes when the watermarked image is converted back to 8-bit pixels.
3. Read the images in filename order. Assign a `1` to each score above the
   threshold and a `0` to every other score.
4. Convert the 40 bits into ten hexadecimal digits and print them as
   `SMDCC{...}`. [Solve script](solution.py)

## Running it

Use Python 3.12 or later and run these commands from the repository root.

```sh
python3 -m pip install -r operation_glass_echo/requirements.txt
python3 operation_glass_echo/solution.py
```

Press Enter at the threshold prompt to use the default of `0`.
