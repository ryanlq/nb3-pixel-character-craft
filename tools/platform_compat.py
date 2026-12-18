"""
Cross-Platform Compatibility Helpers (MIT)
===============================================================================
Shared utilities that make the nb3-pixel-character-craft toolchain run
identically on Windows, macOS and Linux.

Why this module exists
----------------------
The original toolchain had three platform assumptions that broke off macOS:

1. A hard-coded macOS font path (``/System/Library/Fonts/STHeiti Medium.ttc``)
   which crashed the QC poster renderer on Windows and Linux.
2. Unguarded ``os.makedirs(os.path.dirname(path))`` calls that raised
   ``FileNotFoundError: ''`` whenever an output path had no directory part.
3. ``print()`` of non-ASCII text to a legacy code-page console (e.g. GBK on
   Chinese Windows), which raised ``UnicodeEncodeError``.

Everything here is dependency-free (stdlib only) and degrades gracefully.
"""

from __future__ import annotations

import os
import sys

# --------------------------------------------------------------------------
# stdout encoding
# --------------------------------------------------------------------------

#: Characters that commonly break legacy code pages (cp936/GBK, cp1252, ...).
#: They are still perfectly valid UTF-8, we only need a safe way to emit them.
_SAFE_ASCII_MAP = {
    "\u00b7": "·",   # MIDDLE DOT -> full-width safe middle dot
    "\u00d7": "x",   # MULTIPLICATION SIGN -> ASCII 'x'
    "\u00b0": "deg",  # DEGREE SIGN
    "\u2713": "[ok]",  # CHECK MARK
    "\u2714": "[ok]",  # HEAVY CHECK MARK
    "\u2190": "<-",
    "\u2192": "->",
    "\u2026": "...",
    "\u2014": "--",
    "\u2013": "-",
    "\u2018": "'",
    "\u2019": "'",
    "\u201c": '"',
    "\u201d": '"',
}


def _console_encoding() -> str:
    """Return the encoding the interpreter will use for stdout."""
    enc = getattr(sys.stdout, "encoding", None)
    if not enc:
        return "utf-8"
    return enc.lower().replace("-", "")


def enable_utf8_console() -> bool:
    """
    Best-effort switch of stdout/stderr to UTF-8.

    On modern Windows (>= 3.6) this re-configures the console to UTF-8 so that
    Chinese/Japanese/Korean text prints correctly. Returns ``True`` when the
    reconfiguration succeeded.

    This is safe to call on POSIX systems (where it is a no-op) and never
    raises.
    """
    ok = False
    for stream in (sys.stdout, sys.stderr):
        try:
            if hasattr(stream, "reconfigure"):
                stream.reconfigure(encoding="utf-8", errors="replace")
                ok = True
        except Exception:
            continue
    if not ok and os.name == "nt":
        # Legacy Python / redirected stdout: nothing more we can do safely.
        pass
    return ok


def safe_print(*args, **kwargs) -> None:
    """
    ``print`` that never raises ``UnicodeEncodeError``.

    On a legacy code-page console, characters that cannot be encoded are
    transliterated to ASCII equivalents (see ``_SAFE_ASCII_MAP``); anything
    still unencodable is replaced with ``?``.
    """
    enc = _console_encoding()
    parts = []
    for a in args:
        parts.append(a if isinstance(a, str) else str(a))
    text = kwargs.pop("sep", " ").join(parts)
    if enc in ("utf8", "utf16", "utf32"):
        kwargs.pop("sep", None)
        print(text, **kwargs)
        return
    out = []
    for ch in text:
        try:
            ch.encode(enc)
            out.append(ch)
        except UnicodeEncodeError:
            out.append(_SAFE_ASCII_MAP.get(ch, "?"))
    kwargs.pop("sep", None)
    print("".join(out), **kwargs)


def sanitize_for_console(text: str) -> str:
    """Return ``text`` transliterated so it can be printed on any code page."""
    enc = _console_encoding()
    if enc in ("utf8", "utf16", "utf32"):
        return text
    out = []
    for ch in text:
        try:
            ch.encode(enc)
            out.append(ch)
        except UnicodeEncodeError:
            out.append(_SAFE_ASCII_MAP.get(ch, "?"))
    return "".join(out)


# --------------------------------------------------------------------------
# path helpers
# --------------------------------------------------------------------------


def ensure_parent_dir(path: str) -> None:
    """
    Create the parent directory of ``path`` if needed.

    Unlike ``os.makedirs(os.path.dirname(path))`` this is safe for paths
    without a directory component (``"out.png"`` -> parent is the CWD, which
    already exists).  Raises nothing on the happy path.
    """
    parent = os.path.dirname(os.path.abspath(path))
    if parent:
        os.makedirs(parent, exist_ok=True)


def j(*parts: str) -> str:
    """Join path components with the native separator."""
    return os.path.join(*parts)


# --------------------------------------------------------------------------
# fonts
# --------------------------------------------------------------------------

#: Candidate CJK-capable TrueType fonts, per platform. First hit wins.
_FONT_CANDIDATES = (
    # macOS
    "/System/Library/Fonts/Supplemental/Songti.ttc",
    "/System/Library/Fonts/STHeiti Medium.ttc",
    "/System/Library/Fonts/Hiragino Sans GB.ttc",
    "/Library/Fonts/Arial Unicode.ttf",
    # Windows
    "C:/Windows/Fonts/msyh.ttc",       # Microsoft YaHei
    "C:/Windows/Fonts/msyhbd.ttc",
    "C:/Windows/Fonts/simhei.ttf",     # SimHei
    "C:/Windows/Fonts/simsun.ttc",     # SimSun
    "C:/Windows/Fonts/segoeui.ttf",    # fallback (latin only)
    "C:/Windows/Fonts/arial.ttf",
    # Linux (Debian/Ubuntu/Fedora/Arch + fontconfig names)
    "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc",
    "/usr/share/fonts/truetype/wqy/wqy-microhei.ttc",
    "/usr/share/fonts/truetype/arphic/uming.ttc",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
    "/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/TTF/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    # relative to a virtualenv / conda prefix
    "Lib/site-packages/matplotlib/mpl-data/fonts/ttf/DejaVuSans.ttf",
)


def _iter_font_candidates():
    """Yield candidate font paths, platform-preferred order first."""
    import glob

    home = os.path.expanduser("~")
    for p in _FONT_CANDIDATES:
        yield p
    # fontconfig-style wildcard sweep (Linux)
    for pattern in (
        "/usr/share/fonts/**/NotoSansCJK*.ttc",
        "/usr/share/fonts/**/NotoSansCJK*.otf",
        "/usr/share/fonts/**/wqy*.ttc",
        "/usr/share/fonts/**/*CJK*.ttf",
        os.path.join(home, ".fonts", "**", "*.ttf"),
        os.path.join(home, ".local", "share", "fonts", "**", "*.ttf"),
    ):
        try:
            for hit in sorted(glob.glob(pattern, recursive=True)):
                yield hit
        except Exception:
            continue


def load_font(size: int = 14, prefer_cjk: bool = True):
    """
    Load a TrueType font of ``size`` px that can render CJK text.

    Resolution order:
      1. A platform-appropriate CJK font (Windows msyh/simhei, macOS Songti,
         Linux Noto/WQY) if one is installed.
      2. Any TrueType font found via the candidate list.
      3. Pillow's built-in default font (always works, no CJK glyphs).

    Never raises - a missing font degrades the QC poster, it does not abort
    the asset pipeline.  Returns ``(font, description)``.
    """
    from PIL import ImageFont

    last_err = None
    for path in _iter_font_candidates():
        try:
            if not os.path.isfile(path):
                continue
            return ImageFont.truetype(path, size), path
        except Exception as exc:  # pragma: no cover - platform dependent
            last_err = exc
            continue
    try:
        return ImageFont.load_default(), "builtin-default"
    except Exception as exc:  # pragma: no cover
        last_err = exc
        return None, "none (%s)" % (last_err,)


def font_supports_cjk(font) -> bool:
    """Heuristic: can this font render a CJK glyph?"""
    if font is None:
        return False
    try:
        from PIL import Image, ImageDraw

        im = Image.new("L", (24, 24), 0)
        d = ImageDraw.Draw(im)
        d.text((2, 2), "\u4e2d", font=font, fill=255)
        return im.getbbox() is not None
    except Exception:
        return False


__all__ = [
    "enable_utf8_console",
    "safe_print",
    "sanitize_for_console",
    "ensure_parent_dir",
    "j",
    "load_font",
    "font_supports_cjk",
]
