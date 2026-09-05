#!/usr/bin/env python3

import os
import shutil
import numpy as np
from PIL import Image

BAREBONES_DIR = "barebonesdatapack"
SPLIT_DIR = "./split"
OUTPUT_DIR = "outdatapack"
CHUNK_SIZE = 18
THRESHOLD = 0.90
IMAGE_EXTS = (".png", ".jpg", ".jpeg")


def load_chunks(split_dir):
    names, arrays = [], []
    for fname in sorted(os.listdir(split_dir)):
        if not fname.lower().endswith(".png"):
            continue
        img = Image.open(os.path.join(split_dir, fname)).convert("RGBA")
        arrays.append(np.asarray(img, dtype=np.uint8).reshape(-1, 4))
        names.append(fname)
        img.close()
    return names, np.stack(arrays)


def similarity_all(chunks, img_arr):
    matches = np.all(chunks == img_arr[None, :, :], axis=2)  # (N, H*W)
    return matches.sum(axis=1) / img_arr.shape[0]


def main():
    names, chunks = load_chunks(SPLIT_DIR)
    print(f"Loaded {len(names)} chunks from {SPLIT_DIR}")

    matched_count = 0
    fallback_img_count = 0
    non_img_count = 0

    for root, _dirs, files in os.walk(BAREBONES_DIR):
        for fname in files:
            src = os.path.join(root, fname)
            rel_path = os.path.relpath(src, BAREBONES_DIR)
            dst = os.path.join(OUTPUT_DIR, rel_path)
            os.makedirs(os.path.dirname(dst) or ".", exist_ok=True)

            if not fname.lower().endswith(IMAGE_EXTS):
                shutil.copy2(src, dst)
                non_img_count += 1
                continue

            try:
                img = Image.open(src).convert("RGBA")
            except Exception as e:
                print(f"  FALLBACK (unreadable): {rel_path} ({e})")
                shutil.copy2(src, dst)
                fallback_img_count += 1
                continue

            if img.size != (CHUNK_SIZE, CHUNK_SIZE):
                img = img.resize((CHUNK_SIZE, CHUNK_SIZE), Image.NEAREST)
            arr = np.asarray(img, dtype=np.uint8).reshape(-1, 4)
            img.close()

            sims = similarity_all(chunks, arr)
            best_idx = int(np.argmax(sims))
            best_sim = float(sims[best_idx])

            if best_sim > THRESHOLD:
                shutil.copy2(os.path.join(SPLIT_DIR, names[best_idx]), dst)
                matched_count += 1
                print(f"  MATCH    {best_sim:7.2%}  {rel_path}  <-  {names[best_idx]}")
            else:
                shutil.copy2(src, dst)
                fallback_img_count += 1
                print(f"  FALLBACK {best_sim:7.2%}  {rel_path}  <-  original")

    print(f"\nDone.")
    print(f"  Copied chunks:    {matched_count}")
    print(f"  Fallback images:  {fallback_img_count}")
    print(f"  Non-image files:  {non_img_count}")
    print(f"  Total files:      {matched_count + fallback_img_count + non_img_count}")


if __name__ == "__main__":
    main()

