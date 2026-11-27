"""Scale the render and write the two judge-size previews."""
import sys
from pathlib import Path

from PIL import Image

source, destination = map(Path, sys.argv[1:])
with Image.open(source) as render:
    artwork = render.convert("RGB").resize((1024, 1024), Image.Resampling.LANCZOS)
artwork.save(destination, optimize=True)
if destination.stat().st_size > 1024 * 1024:
    artwork = artwork.quantize(colors=256, dither=Image.Dither.NONE)
    artwork.save(destination, optimize=True)
for size in (300, 480):
    artwork.convert("RGB").resize((size, size), Image.Resampling.LANCZOS).save(
        source.with_name(f"thumb{size}.png"), optimize=True
    )
print(f"{destination.name}: 1024×1024, {destination.stat().st_size:,} bytes")
