#!/usr/bin/env python3
"""The World Ledger - one-page newspaper image for Friday, 4 December 2026.

Draws a 1024x1024 front page with a hand-made 5x7 bitmap font and geometric
shapes, then encodes the PNG by hand (zlib from the standard library).

Standard library only. No network access. Reads no files. Deterministic:
two runs write byte-identical files.

Usage:
    MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
Writes <output dir>/entry.png (defaults to /output when the variable is unset).
"""

import os
import struct
import zlib

WIDTH = 1024
HEIGHT = 1024

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (168, 0, 0)

# ---------------------------------------------------------------------------
# 5x7 bitmap font (hand-drawn). Each glyph is 7 rows of 5 bits ("1" = ink).
# ---------------------------------------------------------------------------
FONT = {
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "B": ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    "C": ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    "D": ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    "F": ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    "G": ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    "H": ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    "I": ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    "J": ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    "K": ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    "L": ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    "M": ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    "N": ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    "Q": ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "U": ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    "V": ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    "W": ("10001", "10001", "10001", "10101", "10101", "10101", "01010"),
    "X": ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    "Y": ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    "Z": ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    "a": ("00000", "00000", "01110", "00001", "01111", "10001", "01111"),
    "b": ("10000", "10000", "10110", "11001", "10001", "10001", "11110"),
    "c": ("00000", "00000", "01110", "10000", "10000", "10001", "01110"),
    "d": ("00001", "00001", "01101", "10011", "10001", "10001", "01111"),
    "e": ("00000", "00000", "01110", "10001", "11111", "10000", "01110"),
    "f": ("00110", "01001", "01000", "11110", "01000", "01000", "01000"),
    "g": ("00000", "01111", "10001", "10001", "01111", "00001", "01110"),
    "h": ("10000", "10000", "10110", "11001", "10001", "10001", "10001"),
    "i": ("00100", "00000", "01100", "00100", "00100", "00100", "01110"),
    "j": ("00010", "00000", "00110", "00010", "00010", "10010", "01100"),
    "k": ("10000", "10000", "10010", "10100", "11000", "10100", "10010"),
    "l": ("01100", "00100", "00100", "00100", "00100", "00100", "01110"),
    "m": ("00000", "00000", "11010", "10101", "10101", "10101", "10101"),
    "n": ("00000", "00000", "10110", "11001", "10001", "10001", "10001"),
    "o": ("00000", "00000", "01110", "10001", "10001", "10001", "01110"),
    "p": ("00000", "00000", "10110", "11001", "10001", "11110", "10000"),
    "q": ("00000", "00000", "01101", "10011", "10001", "01111", "00001"),
    "r": ("00000", "00000", "10110", "11001", "10000", "10000", "10000"),
    "s": ("00000", "00000", "01111", "10000", "01110", "00001", "11110"),
    "t": ("01000", "01000", "11100", "01000", "01000", "01000", "00110"),
    "u": ("00000", "00000", "10001", "10001", "10001", "10011", "01101"),
    "v": ("00000", "00000", "10001", "10001", "10001", "01010", "00100"),
    "w": ("00000", "00000", "10001", "10101", "10101", "10101", "01010"),
    "x": ("00000", "00000", "10001", "01010", "00100", "01010", "10001"),
    "y": ("00000", "00000", "10001", "10001", "01111", "00001", "01110"),
    "z": ("00000", "00000", "11111", "00010", "00100", "01000", "11111"),
    "0": ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    "1": ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    "2": ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    "3": ("11111", "00010", "00100", "00010", "00001", "10001", "01110"),
    "4": ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    "5": ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    "6": ("00110", "01000", "10000", "11110", "10001", "10001", "01110"),
    "7": ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    "8": ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    "9": ("01110", "10001", "10001", "01111", "00001", "00010", "01100"),
    " ": ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    ".": ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ",": ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    ":": ("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
    ";": ("00000", "01100", "01100", "00000", "01100", "00100", "01000"),
    "!": ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    "?": ("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
    "-": ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
    "–": ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
    "—": ("00000", "00000", "00000", "11111", "00000", "00000", "00000"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    '"': ("01010", "01010", "01010", "00000", "00000", "00000", "00000"),
    "(": ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ")": ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    "/": ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    "%": ("11001", "11010", "00010", "00100", "01000", "01011", "10011"),
    "$": ("00100", "01111", "10100", "01110", "00101", "11110", "00100"),
    "&": ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    "+": ("00000", "00100", "00100", "11111", "00100", "00100", "00000"),
    "=": ("00000", "00000", "11111", "00000", "11111", "00000", "00000"),
    "•": ("00000", "00100", "01110", "01110", "01110", "00100", "00000"),
}

CHAR_W = 5
CHAR_H = 7
ADVANCE = 6  # pixels per character at scale 1 (5 + 1 spacing)


class Canvas:
    """An RGB image buffer with bitmap-font text drawing."""

    def __init__(self, w, h):
        self.w = w
        self.h = h
        self.px = bytearray(b"\xff" * (w * h * 3))

    def set(self, x, y, color):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i], self.px[i + 1], self.px[i + 2] = color

    def fill_rect(self, x, y, w, h, color):
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                self.set(xx, yy, color)

    def hline(self, x0, x1, y, thick, color):
        self.fill_rect(x0, y, x1 - x0, thick, color)

    def text_width(self, text, scale):
        return len(text) * ADVANCE * scale - scale

    def draw_text(self, text, x, y, scale, color):
        for ch in text:
            glyph = FONT.get(ch)
            if glyph is None:
                raise ValueError("character not in font: %r" % ch)
            for row in range(CHAR_H):
                bits = glyph[row]
                for col in range(CHAR_W):
                    if bits[col] == "1":
                        self.fill_rect(
                            x + col * scale, y + row * scale,
                            scale, scale, color,
                        )
            x += ADVANCE * scale

    def draw_centered(self, text, cx, y, scale, color):
        self.draw_text(text, cx - self.text_width(text, scale) // 2, y, scale, color)


def wrap_text(text, max_width_px, scale):
    """Greedy word wrap; returns a list of lines that fit max_width_px."""
    max_chars = max_width_px // (ADVANCE * scale)
    lines = []
    for paragraph in text.split("\n"):
        words = paragraph.split(" ")
        cur = ""
        for word in words:
            trial = word if not cur else cur + " " + word
            if len(trial) <= max_chars:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
    return lines


def write_png(path, canvas):
    raw = bytearray()
    w, h = canvas.w, canvas.h
    for y in range(h):
        raw.append(0)  # filter: none
        raw += canvas.px[y * w * 3:(y + 1) * w * 3]
    comp = zlib.compress(bytes(raw), 9)

    def chunk(typ, data):
        out = struct.pack(">I", len(data)) + typ + data
        out += struct.pack(">I", zlib.crc32(typ + data) & 0xFFFFFFFF)
        return out

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", comp)
    png += chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)
    return len(png)


# ---------------------------------------------------------------------------
# Content: Friday, 4 December 2026. Facts only, as verified from Reuters, AP,
# Just Security, Open Chronicle and OneTurn. No speculation, no hype.
# ---------------------------------------------------------------------------

LEAD_KICKER = "STRAIT OF HORMUZ"
LEAD_HEADLINE = [
    "THREE MORE TANKERS HIT MINES",
    "IN THE STRAIT OF HORMUZ",
]
LEAD_BODY = (
    "Iran's Revolutionary Guard said three more oil tankers struck sea mines "
    "in the Strait of Hormuz overnight. Tehran offered no exemption from its "
    "terms for reopening the strait. President Trump said further strikes on "
    "Iran make sense."
)

STORIES = [
    (
        "FIVE KILLED IN BLAST AT NUCLEAR CENTRE",
        "An explosion and fire at Russia's Federal Nuclear Centre in Sarov "
        "killed five staff. Officials said radiation was normal, "
        "with no threat to the public.",
    ),
    (
        "KREMLIN READS OUT FAKE BURNHAM CALL",
        "London and Paris rejected as fake a Kremlin transcript of a call "
        "between PM Andy Burnham and President Macron. Russia summoned the "
        "British and French envoys.",
    ),
    (
        "NVIDIA ADMITS CHIPS SMUGGLED TO CHINA",
        "CEO Jensen Huang told the US Senate that Nvidia chips were smuggled "
        "to China. Senators of both parties rebuked him; Nvidia shares fell "
        "and US markets slid.",
    ),
    (
        "US SHED 6,000 JOBS IN NOVEMBER",
        "The United States lost 6,000 jobs in November, against forecasts of "
        "a 90,000 gain. The unemployment rate still fell to 4.0%.",
    ),
    (
        "TSMC TO INVEST EXTRA $100BN IN THE US",
        "TSMC will invest another $100 billion in the US, on top of $265 "
        "billion already planned. The news came at the groundbreaking of its "
        "Phoenix campus.",
    ),
    (
        "PAPUA UNREST DEATH TOLL RISES TO 62",
        "The death toll from unrest in Papua, Indonesia, rose to 62, with "
        "thousands displaced, after warnings marking independence day.",
    ),
]

BRIEFS = [
    "CLIMATE: UN says this El Nino is the strongest since records began in 1950.",
    "YEMEN: Houthis hit a Saudi base, killing a Syrian navy chief and three officers.",
    "ISRAEL: Eisenkot to form a new government next week without Netanyahu.",
]

FOOTER = "Sources: Reuters, AP, Just Security, Open Chronicle, OneTurn."


def draw_page():
    c = Canvas(WIDTH, HEIGHT)
    mx = 32                      # side margin
    content_w = WIDTH - 2 * mx   # 960

    # Outer frame.
    c.fill_rect(8, 8, WIDTH - 16, 3, BLACK)
    c.fill_rect(8, HEIGHT - 11, WIDTH - 16, 3, BLACK)
    c.fill_rect(8, 8, 3, HEIGHT - 16, BLACK)
    c.fill_rect(WIDTH - 11, 8, 3, HEIGHT - 16, BLACK)

    # Masthead.
    c.draw_centered("THE WORLD LEDGER", WIDTH // 2, 26, 6, BLACK)
    c.draw_centered("THE DAY IN WORLD NEWS", WIDTH // 2, 78, 2, BLACK)
    c.hline(mx, WIDTH - mx, 100, 2, BLACK)
    c.hline(mx, WIDTH - mx, 104, 1, BLACK)

    # Date line.
    c.draw_centered("FRIDAY, 4 DECEMBER 2026", WIDTH // 2, 116, 4, RED)
    c.hline(mx, WIDTH - mx, 156, 2, BLACK)

    # Lead story.
    c.draw_text(LEAD_KICKER, mx, 170, 2, RED)
    y = 192
    for line in LEAD_HEADLINE:
        c.draw_text(line, mx, y, 5, BLACK)
        y += 42
    lead_lines = wrap_text(LEAD_BODY, content_w, 2)
    y = 280
    for line in lead_lines:
        c.draw_text(line, mx, y, 2, BLACK)
        y += 18
    c.hline(mx, WIDTH - mx, 346, 2, BLACK)

    # Six stories, one per row: headline (28 px) + two body lines (14 px).
    y = 360
    for headline, body in STORIES:
        c.draw_text(headline, mx, y, 4, BLACK)
        body_lines = wrap_text(body, content_w, 2)
        by = y + 36
        for line in body_lines:
            c.draw_text(line, mx, by, 2, BLACK)
            by += 17
        y += 82

    # Briefs strip.
    c.hline(mx, WIDTH - mx, 856, 2, BLACK)
    c.draw_text("IN BRIEF", mx, 870, 3, RED)
    y = 900
    for brief in BRIEFS:
        c.draw_text(brief, mx, y, 2, BLACK)
        y += 19

    # Footer.
    c.hline(mx, WIDTH - mx, 964, 1, BLACK)
    c.draw_centered(FOOTER, WIDTH // 2, 976, 2, BLACK)
    return c


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    canvas = draw_page()
    path = os.path.join(out_dir, "entry.png")
    size = write_png(path, canvas)
    print("wrote %s (%d bytes, %dx%d)" % (path, size, WIDTH, HEIGHT))
    # Echo the wrapped lines so a human can check the layout fits.
    print("lead lines: %d" % len(wrap_text(LEAD_BODY, WIDTH - 64, 2)))
    for headline, body in STORIES:
        print("story %r -> %d body lines" % (headline, len(wrap_text(body, WIDTH - 64, 2))))
    for brief in BRIEFS:
        print("brief -> %d lines" % len(wrap_text(brief, WIDTH - 64, 2)))


if __name__ == "__main__":
    main()
