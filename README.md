# Bare Bones x Merl Patcher

Cuts up `WorkshopTextureAtlas.png` into 18x18 chunks and drops them into `outdatapack/` wherever they match textures from `barebonesdatapack/`.

Finished pack downloads are over on Modrinth: [Bare Bones x Merl Resource Pack](https://modrinth.com/resourcepack/bb-merl-official).

## How it works

1. `split_atlas.py` splits the 1024x1024 atlas into 3,136 images (18x18 each) inside `split/`.
2. `match_atlas.py` scans every texture in `barebonesdatapack/`.
3. Standard 16x16 files are upscaled to 18x18 via nearest neighbor so they line up with atlas tiles.
4. If a chunk matches over 90% of the pixels, that chunk replaces the texture in `outdatapack/`.
5. Everything else (textures under 90% match, non-image files, folders) stays untouched.

## Setup

Grab Python 3, then install packages:

```
pip install -r requirements.txt
```

## Running it

1. Make your folders:
```
mkdir barebonesdatapack outdatapack split
```

2. Download [Bare Bones](https://modrinth.com/resourcepack/bare-bones) for your game version, unzip it, and dump its contents right into `barebonesdatapack/` (`pack.mcmeta` should be right in that folder).

3. Slice the atlas:
```
python split_atlas.py
```

4. Match and copy files:
```
python match_atlas.py
```
*(If PowerShell swallows print outputs, run `python match_atlas.py > match_report.txt 2>&1` instead).*

5. Turn it into a pack:
Copy `pack.mcmeta` into `outdatapack/`, then zip up everything inside `outdatapack/` (select the files inside, not the folder itself). Drop the zip into `.minecraft/resourcepacks/`.

## Options

Config options at the top of `match_atlas.py`:

- `CHUNK_SIZE`: 18
- `THRESHOLD`: 0.90
- `BAREBONES_DIR`: "barebonesdatapack"
- `SPLIT_DIR`: "./split"
- `OUTPUT_DIR`: "outdatapack"
