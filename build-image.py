#!/usr/bin/env python3
"""Draw the news-image-20261128 entry: a newspaper front page summing up
Saturday 28 November 2026. Output: entry.png, 1024x1024, flat colours.
Stories verified 29 Nov 2026 from AP/Reuters via search (see NOTES.md)."""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

PAPER = (247, 242, 231)
INK = (22, 22, 22)
NAVY = (22, 35, 63)
RED = (179, 32, 44)
GOLD = (232, 193, 90)
CARD = (255, 253, 247)
GREY = (90, 86, 78)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = f"{cur} {w}".strip()
        if d.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(lines, fnt, x, y, fill, leading):
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


# ---- frame ----
d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=3)
d.rectangle([18, 18, W - 19, H - 19], outline=INK, width=1)

# ---- masthead ----
d.rectangle([24, 24, W - 25, 148], fill=NAVY)
title = "THE WORLD TODAY"
tf = font(SERIF_B, 62)
d.text(((W - d.textlength(title, font=tf)) / 2, 34), title, font=tf, fill=(255, 255, 255))
sub = "SATURDAY  ·  28 NOVEMBER 2026"
sf = font(SANS_B, 30)
d.text(((W - d.textlength(sub, font=sf)) / 2, 106), sub, font=sf, fill=GOLD)

# ---- lead story: Kunar school blast ----
d.text((40, 168), "AFGHANISTAN  —  LEAD STORY", font=font(SANS_B, 20), fill=RED)
head = ["Blast beside school", "kills 7 pupils, injures 99"]
y = 196
for ln in head:
    d.text((40, y), ln, font=font(SERIF_B, 40), fill=INK)
    y += 50
body = ("An explosion at a depot storing mining explosives next to a "
        "school in Asadabad, Kunar province, killed seven students. "
        "Officials blame negligence.")
y = draw_lines(wrap(body, font(SANS, 21), 600), font(SANS, 21), 40, y + 8, (40, 40, 40), 26)
# lead stat panel
d.rectangle([680, 168, 984, 392], fill=RED)
d.text((832 - d.textlength("7", font=font(SERIF_B, 150)) / 2, 178), "7",
       font=font(SERIF_B, 150), fill=(255, 255, 255))
d.text((832 - d.textlength("STUDENTS KILLED", font=font(SANS_B, 22)) / 2, 330),
       "STUDENTS KILLED", font=font(SANS_B, 22), fill=(255, 255, 255))
d.text((832 - d.textlength("99 INJURED", font=font(SANS_B, 22)) / 2, 360),
       "99 INJURED", font=font(SANS_B, 22), fill=GOLD)
d.line([40, 400, W - 40, 400], fill=INK, width=2)

# ---- story grid: 2 cols x 3 rows ----
stories = [
    ("RUSSIA – UKRAINE", (31, 78, 140), "Record drone night over Russia",
     "Moscow says it shot down 1,246 Ukrainian drones overnight; Kyiv offers a Black Sea ceasefire so grain can flow."),
    ("SAUDI ARABIA", (24, 110, 74), "Houthi missile aimed at Riyadh shot down",
     "Saudi defences stop a cruise missile headed for Riyadh — the third attack in 72 hours."),
    ("TAIWAN", (14, 110, 110), "Taiwan votes as Chinese jets circle",
     "Local elections and a nuclear-power vote, as China sends 33 warplanes around the island."),
    ("AUSTRALIA", (176, 92, 20), "Victoria swings right in landslide",
     "Conservatives end 12 years of Labor rule in Australia's second-biggest state."),
    ("KENYA", (104, 52, 130), "Cult leader guilty over 123 deaths",
     "Paul Mackenzie convicted of manslaughter over the Shakahola fasting deaths."),
    ("UNITED STATES", (40, 60, 110), "Black Friday sales hit $13.1bn",
     "US online spending jumps 11% to a record; a Trump-backed crypto token halves in value overnight."),
]
cw, ch, gx, gy = 462, 152, 20, 14
for i, (tag, colour, hl, summary) in enumerate(stories):
    x = 40 + (i % 2) * (cw + gx)
    yy = 414 + (i // 2) * (ch + gy)
    d.rectangle([x, yy, x + cw, yy + ch], fill=CARD, outline=INK, width=2)
    d.rectangle([x, yy, x + cw, yy + 10], fill=colour)
    d.text((x + 14, yy + 18), tag, font=font(SANS_B, 17), fill=colour)
    hl_lines = wrap(hl, font(SERIF_B, 24), cw - 28)
    draw_lines(hl_lines, font(SERIF_B, 24), x + 14, yy + 42, INK, 29)
    sum_lines = wrap(summary, font(SANS, 17), cw - 28)
    end_y = yy + 42 + 29 * len(hl_lines) + 4 + 21 * len(sum_lines)
    assert end_y <= yy + ch - 6, f"card {tag} overflows: ends {end_y - yy} of {ch}"
    draw_lines(sum_lines, font(SANS, 17), x + 14, yy + 42 + 29 * len(hl_lines) + 4, (50, 50, 50), 21)

# ---- bottom ticker ----
d.rectangle([24, 910, W - 25, 984], fill=NAVY)
tick = ("ALSO TODAY:  Myanmar airstrikes kill dozens, including 20 at a wedding  •  "
        "Spain votes Sunday in a snap election  •  Germany passes a record €556bn budget")
tf2 = font(SANS_B, 19)
lines = wrap(tick, tf2, W - 80)
y = 922
for ln in lines:
    d.text(((W - d.textlength(ln, font=tf2)) / 2, y), ln, font=tf2, fill=(255, 255, 255))
    y += 25

img.save(os.path.join(HERE, "entry.png"), "PNG", optimize=True)
print("saved", os.path.join(HERE, "entry.png"))
