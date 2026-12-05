"""Rasterize the SVG to a PNG with resvg and the bundled DejaVu Sans Mono fonts."""

import struct
from contextlib import ExitStack
from importlib.resources import as_file, files

import resvg_py

from .glyphs import FONTS


def svg_to_png(svg: str, scale: float = 2) -> bytes:
    """Render `svg` at `scale` pixels per SVG unit and return the PNG data."""
    folder = files(__package__) / "fonts"
    with ExitStack() as stack:
        fonts = [str(stack.enter_context(as_file(folder / name))) for name in FONTS]
        # the fonts of the system are left in: they draw the characters that the bundled one lacks, emoji for example
        return bytes(resvg_py.svg_to_bytes(svg_string=svg, zoom=scale, font_files=fonts, skip_system_fonts=False))


def png_size(png: bytes) -> tuple[int, int]:
    """Width and height in pixels, read from the PNG header."""
    return struct.unpack(">II", png[16:24])
