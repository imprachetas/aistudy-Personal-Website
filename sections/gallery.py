"""Gallery tab — renders an aesthetic photo collage from assets/gallery/.

For each image file in assets/gallery/, looks for a sibling .txt file with the
same base name and uses its contents as the caption. Missing caption files
fall back to a humanized version of the filename.
"""

from __future__ import annotations

import base64
import mimetypes
from pathlib import Path

import streamlit as st

GALLERY_DIR = Path(__file__).resolve().parent.parent / "assets" / "gallery"

IMG_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".bmp", ".tiff", ".tif", ".heic"}

# Repeating tile size pattern that produces an organic, magazine-style collage.
# Each tuple is (column-span, row-span) on the masonry grid.
TILE_PATTERN = [
    (2, 2),
    (1, 1),
    (1, 1),
    (1, 2),
    (2, 1),
    (1, 1),
    (1, 1),
    (2, 2),
    (1, 1),
    (1, 1),
    (2, 1),
    (1, 1),
]


def _data_uri(path: Path) -> str:
    mime, _ = mimetypes.guess_type(path.name)
    if mime is None:
        # default for unrecognized (e.g. .heic) — browsers may still render most
        mime = "image/jpeg"
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{encoded}"


def _read_caption(image_path: Path) -> str:
    caption_path = image_path.with_suffix(".txt")
    if caption_path.exists():
        text = caption_path.read_text(encoding="utf-8", errors="replace").strip()
        if text:
            return text
    return image_path.stem.replace("_", " ").replace("-", " ").title()


def _collect_entries() -> list[tuple[Path, str]]:
    if not GALLERY_DIR.exists():
        return []
    entries: list[tuple[Path, str]] = []
    for path in sorted(GALLERY_DIR.iterdir()):
        if path.is_file() and path.suffix.lower() in IMG_EXTS:
            entries.append((path, _read_caption(path)))
    return entries


def _escape(text: str) -> str:
    return (
        text.replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
            .replace('"', "&quot;")
    )


def render_gallery() -> None:
    st.markdown(
        '<div class="section-intro">'
        '<p class="section-lede">A collection of moments — places I have been, '
        'people I have met, and frames that meant something. Hover any tile to '
        'read the story behind it.</p>'
        '</div>',
        unsafe_allow_html=True,
    )

    entries = _collect_entries()

    if not entries:
        st.markdown(
            '<div class="gallery-empty">'
            '<div class="gallery-empty-icon">🖼️</div>'
            '<div class="gallery-empty-title">No photos yet</div>'
            '<div class="gallery-empty-sub">'
            'Drop images into <code>assets/gallery/</code> along with a '
            '<code>&lt;same-name&gt;.txt</code> caption file for each.'
            '</div>'
            '</div>',
            unsafe_allow_html=True,
        )
        return

    parts = ['<div class="gallery-grid">']
    for idx, (path, caption) in enumerate(entries):
        col_span, row_span = TILE_PATTERN[idx % len(TILE_PATTERN)]
        try:
            src = _data_uri(path)
        except Exception:
            continue
        safe_caption = _escape(caption)
        parts.append(
            f'<figure class="gallery-tile gallery-span-c{col_span} gallery-span-r{row_span}">'
            f'<img class="gallery-img" src="{src}" alt="{safe_caption}" loading="lazy" />'
            f'<figcaption class="gallery-caption">'
            f'<span class="gallery-caption-text">{safe_caption}</span>'
            f'</figcaption>'
            f'</figure>'
        )
    parts.append('</div>')
    st.markdown("".join(parts), unsafe_allow_html=True)
