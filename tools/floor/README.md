# Floor textures

Floor 3D tools live here (no prior `tools/floor/` tree in this repo). Procedural plates for UE materials. numpy + Pillow. Output tiles by construction: every warp uses integer frequencies on a 2π torus.

**For performers:** drop the PNG on a repeating floor / panel material. No seam to hide.

**For developers:** domain-warped sinusoid stripes, wrap-safe gradient anti-aliasing. CLI in `textures/`.

```bash
python3 -m pip install -e tools/floor
```

## Op-art wave (`textures/opwave.py`)

Black/white liquid stripes. `--calm` flattens warp in a horizontal band (periodic in Y, so the band itself tiles).

Approved look (seed 11). 8K for the stage plate; `--size 4096` for 4K:

![Op-art wave, seed 11](textures/opwave_preview_256.png)

```bash
python3 tools/floor/textures/opwave.py --size 8192 --seed 11 --warp 2.0 --calm 0.5 --calm-y 0.42 --calm-width 0.6 --out wave.png
python3 tools/floor/textures/opwave.py --size 4096 --seed 11 --warp 2.0 --calm 0.5 --calm-y 0.42 --calm-width 0.6 --out wave.png
```

`--preview` writes a 2×2 tiled `*_preview2x2.png` next to `--out`. Generated PNGs stay off git except `textures/opwave_preview_256.png`.

```bash
# from repo root
PYTHONPATH=tools/floor/textures python3 -m unittest discover -s tools/floor/tests -q
```
