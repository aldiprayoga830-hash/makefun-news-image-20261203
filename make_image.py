#!/usr/bin/env python3
"""Draw the entry image for make.fun bounty news-image-20261203.

A front-page style poster that sums up the world news of Thursday
3 December 2026 in one 1024x1024 PNG. Run:  python3 make_image.py
Writes entry.png next to this file. The stories, as reported that day:

  * Kyiv: a Russian missile hit the Oasis shopping centre in the Obolon
    district, killing at least four (Mayor Klitschko); Germany summoned
    Russia's ambassador after its embassy was damaged. (Reuters/AP)
  * Strait of Hormuz: an oil tanker exploded and caught fire after
    hitting a sea mine while leaving the strait, Iran's Revolutionary
    Guards said. (Reuters)
  * Nepal: 3,915 people missing since August's floods were declared
    legally dead, taking the toll to 5,366. (AP)
  * Washington: Nvidia CEO Jensen Huang testified for about three hours
    before the Senate Banking Committee over China chip sales; shares
    fell 1.3%. (Reuters)
  * Markets: bitcoin fell nearly 14%, dragging the global crypto market
    below $2 trillion amid the AI/quantum encryption scare. (Reuters)
  * Ticker: WMO on the record El Nino lasting into 2027; November the
    hottest on record (Copernicus); US Senate votes to force release of
    Epstein files; South Korea's Supreme Court upholds former first
    lady Kim Keon Hee's conviction.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 233)
INK = (22, 22, 22)
RED = (176, 32, 32)
GREY = (90, 90, 90)
WHITE = (255, 255, 255)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def fit_font(draw, text, path, size, max_w, min_size=14):
    """Largest font at or below `size` whose text fits `max_w`."""
    while size > min_size and draw.textlength(text, font=font(path, size)) > max_w:
        size -= 2
    return font(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, text, fnt, fill, max_w, leading=1.12):
    x, y = xy
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += int(fnt.size * leading)
    return y


# ---------------------------------------------------------------- scenes
def scene_kyiv(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(52, 62, 88))
    # distant blocks
    for bx, bw, bh in [(x0 + 16, 50, 118), (x0 + 80, 38, 86), (x0 + 268, 44, 128), (x0 + 322, 54, 94)]:
        d.rectangle([bx, y1 - bh - 44, bx + bw, y1 - 44], fill=(30, 36, 54))
        for wy in range(y1 - bh - 32, y1 - 58, 21):
            for wx in range(bx + 7, bx + bw - 9, 15):
                d.rectangle([wx, wy, wx + 6, wy + 9], fill=(255, 205, 92))
    # shopping centre: wide low block with a glass band
    d.rectangle([x0 + 112, y1 - 112, x0 + 262, y1 - 44], fill=(16, 20, 32))
    d.rectangle([x0 + 120, y1 - 98, x0 + 254, y1 - 79], fill=(120, 170, 205))
    d.rectangle([x0 + 120, y1 - 71, x0 + 254, y1 - 62], fill=(70, 90, 110))
    # missile streak
    d.line([x0 + 300, y0 + 14, x0 + 214, y0 + 88], fill=(255, 226, 150), width=6)
    d.polygon([(x0 + 214, y0 + 88), (x0 + 202, y0 + 74), (x0 + 226, y0 + 76)], fill=(255, 240, 190))
    # explosion burst over the mall roof
    cx, cy = x0 + 186, y1 - 122
    for r, col in [(42, (255, 122, 26)), (28, (255, 166, 48)), (16, (255, 214, 96))]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    # smoke plume
    for sx, sy, sr in [(cx + 58, cy - 30, 20), (cx + 88, cy - 48, 27), (cx + 122, cy - 58, 34)]:
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(105, 108, 118))
    # ground
    d.rectangle([x0, y1 - 44, x1, y1], fill=(12, 14, 20))


def scene_hormuz(d, box):
    x0, y0, x1, y1 = box
    h = y1 - y0
    d.rectangle(box, fill=(168, 205, 214))                        # sky
    d.ellipse([x1 - 52, y0 + 6, x1 - 20, y0 + 38], fill=(255, 196, 64))  # sun
    sea = y0 + int(h * 0.42)
    d.rectangle([x0, sea, x1, y1], fill=(38, 105, 128))           # sea
    for wx in range(x0 + 16, x1 - 30, 62):                        # wave ticks
        d.line([wx, y1 - 12, wx + 20, y1 - 12], fill=(120, 180, 198), width=3)
    # tanker: hull, deck stripe, superstructure, containers
    hx, hy = x0 + 92, sea + 12
    d.polygon([(hx, hy), (hx + 218, hy), (hx + 202, hy + 20), (hx + 14, hy + 20)], fill=(38, 42, 50))
    d.rectangle([hx + 6, hy - 6, hx + 212, hy], fill=(150, 52, 44))
    d.rectangle([hx + 158, hy - 30, hx + 188, hy - 6], fill=(232, 232, 226))
    d.rectangle([hx + 165, hy - 25, hx + 181, hy - 18], fill=(70, 110, 140))
    for i, col in enumerate([(196, 84, 60), (70, 120, 160), (90, 150, 96)]):
        d.rectangle([hx + 28 + i * 38, hy - 22, hx + 60 + i * 38, hy - 7], fill=col)
    # fire on the bow
    fx, fy = hx + 200, hy - 10
    for r, col in [(15, (255, 122, 26)), (10, (255, 176, 60)), (5, (255, 224, 120))]:
        d.ellipse([fx - r, fy - r, fx + r, fy + r], fill=col)
    d.ellipse([fx + 8, fy - 26, fx + 30, fy - 6], fill=(110, 110, 110))
    # sea mine, front left
    mx, my, mr = x0 + 42, y1 - 24, 14
    d.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=(24, 26, 30))
    for dx, dy in [(-17, -5), (17, -5), (-13, -13), (13, -13), (0, -18), (-17, 7), (17, 7), (0, 18)]:
        d.line([mx, my, mx + dx, my + dy], fill=(24, 26, 30), width=4)
        d.ellipse([mx + dx - 3, my + dy - 3, mx + dx + 3, my + dy + 3], fill=(24, 26, 30))


def scene_nepal(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(176, 192, 208))
    for i in range(22):                                            # rain
        rx = x0 + 10 + (i * 47) % (x1 - x0 - 18)
        ry = y0 + 4 + (i * 23) % 34
        d.line([rx, ry, rx - 4, ry + 11], fill=(110, 135, 160), width=2)
    # mountain layers
    d.polygon([(x0, y1 - 26), (x0 + 108, y0 + 12), (x0 + 216, y1 - 26)], fill=(96, 116, 142))
    d.polygon([(x0 + 150, y1 - 26), (x0 + 292, y0 + 4), (x0 + 434, y1 - 26)], fill=(80, 100, 128))
    for px, py in [(x0 + 108, y0 + 12), (x0 + 292, y0 + 4)]:
        d.polygon([(px - 20, py + 26), (px, py), (px + 20, py + 26), (px + 6, py + 19), (px, py + 26), (px - 8, py + 18)], fill=(245, 248, 250))
    # flood water and rooftops
    d.rectangle([x0, y1 - 30, x1, y1], fill=(104, 84, 60))
    d.rectangle([x0, y1 - 30, x1, y1 - 24], fill=(140, 116, 84))
    for hx in (x0 + 36, x0 + 178, x0 + 318):
        d.polygon([(hx, y1 - 27), (hx + 24, y1 - 44), (hx + 48, y1 - 27)], fill=(150, 58, 44))
        d.rectangle([hx + 6, y1 - 27, hx + 42, y1 - 21], fill=(90, 66, 48))


def scene_chip(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(18, 34, 30))
    cx, cy, s = (x0 + x1) // 2, (y0 + y1) // 2, 27
    for i in range(3):                                             # pins
        off = -14 + i * 14
        d.rectangle([cx - s - 13, cy + off - 3, cx - s, cy + off + 3], fill=(212, 172, 66))
        d.rectangle([cx + s, cy + off - 3, cx + s + 13, cy + off + 3], fill=(212, 172, 66))
        d.rectangle([cx + off - 3, cy - s - 13, cx + off + 3, cy - s], fill=(212, 172, 66))
        d.rectangle([cx + off - 3, cy + s, cx + off + 3, cy + s + 13], fill=(212, 172, 66))
    d.rectangle([cx - s, cy - s, cx + s, cy + s], fill=(24, 26, 30))
    d.rectangle([cx - s + 5, cy - s + 5, cx + s - 5, cy + s - 5], outline=(118, 190, 90), width=2)
    f = font(SANS_B, 30)
    d.text((cx - d.textlength("AI", font=f) / 2, cy - 17), "AI", font=f, fill=(150, 220, 120))
    for tx, ty in [(x0 + 30, y0 + 16), (x1 - 74, y0 + 20), (x0 + 44, y1 - 20), (x1 - 58, y1 - 16)]:
        d.line([tx, ty, tx + 20, ty], fill=(70, 130, 90), width=3)
        d.ellipse([tx + 18, ty - 4, tx + 26, ty + 4], fill=(70, 160, 100))


def scene_bitcoin(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(26, 24, 34))
    pts = [(x0 + 130, y0 + 10), (x0 + 190, y0 + 22), (x0 + 238, y0 + 14), (x0 + 292, y0 + 36),
           (x0 + 338, y0 + 30), (x0 + 392, y0 + 54), (x0 + 436, y0 + 62)]
    d.line(pts, fill=(224, 72, 62), width=5)
    ax, ay = pts[-1]
    d.polygon([(ax, ay), (ax - 18, ay - 3), (ax - 5, ay - 18)], fill=(224, 72, 62))
    # coin with a hand-drawn bitcoin mark (B + two strokes)
    cx, cy, r = x0 + 48, (y0 + y1) // 2, 27
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(243, 146, 30))
    d.ellipse([cx - r + 5, cy - r + 5, cx + r - 5, cy + r - 5], outline=(255, 190, 90), width=3)
    f = font(SANS_B, 36)
    bw = d.textlength("B", font=f)
    d.text((cx - bw / 2 + 2, cy - 21), "B", font=f, fill=WHITE)
    for sx in (cx - 6, cx + 3):
        d.line([sx, cy - 24, sx, cy + 24], fill=WHITE, width=4)
    f2 = font(SANS_B, 30)
    d.text((x0 + 300, y1 - 40), "-14%", font=f2, fill=(224, 72, 62))


# ---------------------------------------------------------------- layout
def panel(d, box, kicker, headline, caption, scene):
    x0, y0, x1, y1 = box
    sh = 80
    scene(d, (x0, y0, x1, y0 + sh))
    d.rectangle(box, outline=INK, width=3)
    tx = x0 + 14
    y = y0 + sh + 7
    d.text((tx, y), kicker, font=font(SANS_B, 19), fill=RED)
    y += 25
    y = text_block(d, (tx, y), headline, font(SANS_B, 30), INK, x1 - tx - 12, 1.05)
    y += 3
    text_block(d, (tx, y), caption, font(SANS, 20), (40, 40, 40), x1 - tx - 12, 1.12)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 34  # margin

    # masthead
    f_top = font(SANS_B, 21)
    top = "G L O B A L   N E W S   S U M M A R Y"
    d.text(((W - d.textlength(top, font=f_top)) / 2, 16), top, font=f_top, fill=GREY)
    title = "THE WORLD IN ONE DAY"
    f_title = fit_font(d, title, SERIF_B, 84, W - 2 * M)
    d.text(((W - d.textlength(title, font=f_title)) / 2, 42), title, font=f_title, fill=INK)
    d.rectangle([M, 136, W - M, 142], fill=INK)
    d.rectangle([M, 150, W - M, 196], fill=INK)                    # date band
    f_date = font(SANS_B, 34)
    date = "THURSDAY  3 DECEMBER 2026"
    d.text(((W - d.textlength(date, font=f_date)) / 2, 158), date, font=f_date, fill=WHITE)

    # lead story: Kyiv
    ly0, ly1 = 210, 446
    d.rectangle([M, ly0, W - M, ly1], outline=INK, width=3)
    scene_kyiv(d, (M, ly0, M + 372, ly1))
    tx = M + 396
    y = ly0 + 16
    d.text((tx, y), "UKRAINE WAR  \u2022  EUROPE", font=font(SANS_B, 22), fill=RED)
    y += 34
    y = text_block(d, (tx, y), "Russian missile hits Kyiv shopping centre", font(SANS_B, 44), INK, W - M - tx - 14, 1.08)
    y += 6
    text_block(d, (tx, y),
               "At least four killed when a missile struck the Oasis mall in Obolon. "
               "Germany summoned Russia's ambassador over embassy damage.",
               font(SANS, 24), (40, 40, 40), W - M - tx - 14, 1.16)

    # grid rows
    gx1 = (W - M) // 2 - 8
    gx2 = (W + M) // 2 + 8
    panel(d, (M, 460, gx1, 692), "STRAIT OF HORMUZ  \u2022  ENERGY",
          "Tanker hits sea mine in Strait of Hormuz",
          "It exploded and caught fire leaving the strait, Iran's Guards said.",
          scene_hormuz)
    panel(d, (gx2, 460, W - M, 692), "NEPAL  \u2022  DISASTER",
          "Nepal declares 3,915 flood-missing dead",
          "Missing since August's floods, they were declared legally dead; toll 5,366.",
          scene_nepal)
    panel(d, (M, 706, gx1, 938), "WASHINGTON  \u2022  TECH",
          "Nvidia chief grilled by Senate over China",
          "Jensen Huang testified three hours on chip sales to China; shares fell 1.3%.",
          scene_chip)
    panel(d, (gx2, 706, W - M, 938), "MARKETS  \u2022  CRYPTO",
          "Bitcoin plunges 14% in crypto sell-off",
          "The fall dragged the global crypto market below $2 trillion on encryption fears.",
          scene_bitcoin)

    # ticker band
    ty0 = 950
    d.rectangle([M, ty0, W - M, 1010], fill=INK)
    line1 = "CLIMATE: WMO \u2014 record El Ni\u00f1o to persist into 2027; November hottest on record"
    d.text((M + 14, ty0 + 7), line1,
           font=fit_font(d, line1, SANS_B, 20, W - 2 * M - 28), fill=(255, 205, 92))
    line2 = "ALSO: Senate votes to release Epstein files \u2022 S. Korea upholds Kim Keon Hee conviction"
    d.text((M + 14, ty0 + 34), line2,
           font=fit_font(d, line2, SANS, 19, W - 2 * M - 28), fill=WHITE)

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
