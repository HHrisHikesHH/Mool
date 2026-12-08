#!/usr/bin/env python3
"""Turn the raw app textures in art-inbox/app/ into app/public/art/app/.
wall-bg.png    -> wall.webp (1280px wide)
frame-wide.png -> frame-l.png (ink as black+alpha), mask-l.png (silhouette: ink + hole, not outside)
                  and frame-p.png / mask-p.png (the same, rotated 90 degrees, for portrait panels)
Usage: python3 tools/ingest-app-art.py"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageChops, ImageOps

root = Path(__file__).resolve().parent.parent
src = root / 'art-inbox' / 'app'; out = root / 'app' / 'public' / 'art' / 'app'; out.mkdir(parents=True, exist_ok=True)

wall = Image.open(src / 'wall-bg.png').convert('RGB'); wall.thumbnail((1280, 1280))
wall.save(out / 'wall.webp', 'WEBP', quality=78, method=6)

g = Image.open(src / 'frame-wide.png').convert('L'); g.thumbnail((1280, 1280))
ink = ImageOps.invert(g).point(lambda v: 0 if v < 24 else min(255, int((v - 24) * 1.25)))  # alpha: dark = ink
bw = g.point(lambda v: 255 if v > 140 else 0)            # white=255 background, black=0 ink
flood = bw.copy()
ImageDraw.floodfill(flood, (2, 2), 128)                  # outside white becomes 128
outside = flood.point(lambda v: 255 if v == 128 else 0)
silhouette = ImageChops.invert(outside)                  # ink + hole
sil = silhouette.filter(__import__('PIL.ImageFilter', fromlist=['x']).MaxFilter(3))
def rgba_black(alpha):
    im = Image.new('RGBA', alpha.size, (8, 5, 3, 0)); im.putalpha(alpha); return im
rgba_black(ink).save(out / 'frame-l.png', optimize=True)
rgba_black(sil).save(out / 'mask-l.png', optimize=True)
rgba_black(ink.rotate(90, expand=True)).save(out / 'frame-p.png', optimize=True)
rgba_black(sil.rotate(90, expand=True)).save(out / 'mask-p.png', optimize=True)
print('done', [p.name + ' ' + str(p.stat().st_size // 1024) + 'KB' for p in sorted(out.iterdir())])
