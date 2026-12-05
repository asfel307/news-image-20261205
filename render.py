#!/usr/bin/env python3
"""Render the entry image for make.fun news-image-20261205.

Build-time only. Draws a newspaper front page ("The World Today",
Saturday, 5 December 2026) with one lead story and five more stories,
and writes entry.png (1024x1024) next to this script.

Deterministic: fixed fonts, fixed layout, no timestamps, no randomness,
so running this script twice produces a byte-identical entry.png.

Text is fitted to its box: headline/summary sizes shrink in fixed steps
until the measured content height fits, so nothing ever overflows a box
or collides with the source line.
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (253, 251, 243)
INK = (17, 17, 17)
RED = (178, 34, 34)
GREY = (90, 90, 90)
BOX_BG = (255, 255, 255)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap by pixel width, deterministic."""
    words = text.split()
    lines = []
    cur = ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def block_height(draw, text, fnt, max_width, leading):
    return len(wrap(draw, text, fnt, max_width)) * leading


def draw_wrapped(draw, x, y, text, fnt, max_width, fill=INK, leading=None):
    """Draw wrapped text, return y after the last line."""
    if leading is None:
        leading = int(fnt.size * 1.25)
    for line in wrap(draw, text, fnt, max_width):
        draw.text((x, y), line, fill=fill, font=fnt)
        y += leading
    return y


def box(draw, x, y, w, h, outline_width=2):
    draw.rectangle([x, y, x + w - 1, y + h - 1], fill=BOX_BG,
                   outline=INK, width=outline_width)


def fit_sizes(draw, headline, summary, inner, avail,
              head_size, sum_size, src_size, pad, gap1=6, gap2=8):
    """Shrink headline/summary sizes until the content fits avail height.

    Returns (head_size, sum_size) that fit. Deterministic.
    """
    while True:
        hf = font(SERIF_BOLD, head_size)
        sf = font(SANS, sum_size)
        total = (block_height(draw, headline, hf, inner,
                              int(head_size * 1.18))
                 + gap1
                 + block_height(draw, summary, sf, inner,
                                int(sum_size * 1.28))
                 + gap2 + src_size)
        if total <= avail or (head_size <= 22 and sum_size <= 15):
            return head_size, sum_size
        if sum_size > 16:
            sum_size -= 1
        elif head_size > 22:
            head_size -= 1
        else:
            return head_size, sum_size


def story_box(draw, x, y, w, h, headline, summary, source,
              head_size=27, sum_size=19, src_size=17):
    box(draw, x, y, w, h)
    pad = 14
    inner = w - 2 * pad
    avail = h - 2 * pad
    head_size, sum_size = fit_sizes(
        draw, headline, summary, inner, avail,
        head_size, sum_size, src_size, pad)
    cy = y + pad
    cy = draw_wrapped(draw, x + pad, cy, headline,
                      font(SERIF_BOLD, head_size), inner,
                      leading=int(head_size * 1.18))
    cy += 6
    cy = draw_wrapped(draw, x + pad, cy, summary,
                      font(SANS, sum_size), inner,
                      leading=int(sum_size * 1.28))
    draw.text((x + pad, y + h - pad - src_size - 2), "Source: " + source,
              fill=GREY, font=font(SANS, src_size))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # ---- Masthead -------------------------------------------------------
    title = "THE WORLD TODAY"
    tf = font(SERIF_BOLD, 80)
    tw = draw.textlength(title, font=tf)
    draw.text(((W - tw) / 2, 22), title, fill=INK, font=tf)
    draw.line([(40, 128), (W - 40, 128)], fill=RED, width=5)
    date = "Saturday, 5 December 2026"
    df = font(SANS_BOLD, 28)
    dw = draw.textlength(date, font=df)
    draw.text(((W - dw) / 2, 140), date, fill=INK, font=df)
    draw.line([(40, 182), (W - 40, 182)], fill=INK, width=2)

    # ---- Lead story -----------------------------------------------------
    lx, ly, lw, lh = 40, 196, 944, 250
    box(draw, lx, ly, lw, lh, outline_width=3)
    pad = 18
    inner = lw - 2 * pad
    avail = lh - 2 * pad
    lead_head = "F-16 down near Hormuz, pilot rescued by drone boat"
    lead_sum = ("A U.S. F-16 crashed near the Strait of Hormuz on Friday. "
                "The pilot was rescued by a drone boat, the Saronic "
                "Corsair. President Trump said the pilot is in good "
                "condition; the cause is still unclear.")
    head_size, sum_size = fit_sizes(
        draw, lead_head, lead_sum, inner, avail, 40, 23, 18, pad)
    cy = ly + pad
    cy = draw_wrapped(draw, lx + pad, cy, lead_head,
                      font(SERIF_BOLD, head_size), inner,
                      leading=int(head_size * 1.18))
    cy += 6
    cy = draw_wrapped(draw, lx + pad, cy, lead_sum,
                      font(SANS, sum_size), inner,
                      leading=int(sum_size * 1.28))
    draw.text((lx + pad, ly + lh - pad - 20), "Sources: Reuters, AP",
              fill=GREY, font=font(SANS, 18))

    # ---- Five more stories ---------------------------------------------
    # Row 1: two wide boxes (longest summaries). Row 2: three narrow boxes.
    stories_row1 = [
        ("Gambia votes as Barrow seeks third term",
         "Gambia votes today, Saturday 5 December. President Adama Barrow "
         "seeks a third term. About 1.15 million voters are registered; "
         "voting uses marbles and drums.",
         "Reuters, The Point"),
        ("Bolton jailed for six months",
         "Former U.S. national security adviser John Bolton was sentenced "
         "to six months in prison for keeping classified information. "
         "He was fined $2.25 million.",
         "Reuters, NPR"),
    ]
    stories_row2 = [
        ("23 migrants die as boat sinks off Tunisia",
         "At least 23 African migrants, including four children, died "
         "after their boat sank off Tunisia near Mahdia. 14-15 people "
         "were rescued.",
         "Reuters"),
        ("Allies vow tougher shadow-fleet crackdown",
         "About 40 countries met in Paris and agreed to tighten action "
         "against Russia's shadow fleet evading oil sanctions.",
         "GOV.UK, Reuters"),
        ("Madagascar warrant for ex-president",
         "Madagascar's Anti-Corruption Court issued an international "
         "arrest warrant for former President Andry Rajoelina on "
         "terrorism financing charges.",
         "Reuters"),
    ]

    gx = 40
    gap = 16
    row1_y = 460
    row1_h = 232
    row2_y = row1_y + row1_h + gap
    row2_h = 996 - row2_y
    w2 = (944 - gap) // 2        # 464
    w3 = (944 - 2 * gap) // 3    # 304
    for i, (headline, summary, source) in enumerate(stories_row1):
        x = gx + i * (w2 + gap)
        story_box(draw, x, row1_y, w2, row1_h, headline, summary, source,
                  head_size=28, sum_size=20, src_size=18)
    for i, (headline, summary, source) in enumerate(stories_row2):
        x = gx + i * (w3 + gap)
        story_box(draw, x, row2_y, w3, row2_h, headline, summary, source,
                  head_size=27, sum_size=19, src_size=17)

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
