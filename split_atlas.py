#!/usr/bin/env python3

import os
from PIL import Image

IMAGE_PATH = "WorkshopTextureAtlas.png"
OUTPUT_DIR = "./split"
CHUNK_SIZE = 18

def main():
    img = Image.open(IMAGE_PATH)
    width, height = img.size
    print(f"Image size: {width}x{height}, Mode: {img.mode}")

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    cols = width // CHUNK_SIZE
    rows = height // CHUNK_SIZE
    total_chunks = cols * rows
    print(f"Chunk size: {CHUNK_SIZE}x{CHUNK_SIZE}")
    print(f"Grid: {cols} cols x {rows} rows = {total_chunks} chunks")
    print(f"Remaining pixels: {width % CHUNK_SIZE} horizontal, {height % CHUNK_SIZE} vertical")

    count = 0
    for row in range(rows):
        for col in range(cols):
            left = col * CHUNK_SIZE
            upper = row * CHUNK_SIZE
            right = left + CHUNK_SIZE
            lower = upper + CHUNK_SIZE

            chunk = img.crop((left, upper, right, lower))
            filename = f"chunk_{row:03d}_{col:03d}.png"
            chunk.save(os.path.join(OUTPUT_DIR, filename))
            count += 1

    print(f"Saved {count} chunks to '{OUTPUT_DIR}/'")

if __name__ == "__main__":
    main()