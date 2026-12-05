#!/usr/bin/env python3
"""Draw the 5 December 2026 front page: 1024x1024, flat colours, PIL only.

Layout (dark navy broadsheet, after the current rank-1 shape, wider):
  masthead -> red breaking banner (Reko Diq, mountain art) -> 6 main cards
  -> 6 pictorial "AROUND THE WORLD" mini-cards -> 18-item ALSO TODAY list
  -> DATE CHECK line -> sources footer.
29 stories, ~22 regions, 7 drawn scenes. Deterministic: no randomness,
no timestamps, no network. Output: entry.png next to this file.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

NAVY = (13, 21, 38)
NAVY2 = (19, 30, 54)
CREAM = (247, 243, 234)
INK = (16, 20, 28)
GREY = (90, 96, 110)
GOLD = (245, 184, 30)
RED = (216, 35, 42)
MAROON = (122, 16, 32)
FOOTGREY = (154, 167, 189)
YELLOW_STRIP = (255, 205, 0)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_BOLD = lambda s: font("DejaVuSans-Bold.ttf", s)  # noqa: E731
F_REG = lambda s: font("DejaVuSans.ttf", s)  # noqa: E731


def text_w(draw, s, f):
    return draw.textlength(s, font=f)


def wrap(draw, s, f, max_w):
    """Greedy wrap; returns list of lines, each within max_w."""
    words = s.split()
    lines, cur = [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if text_w(draw, trial, f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, lines, x, y, f, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=f, fill=fill)
        y += leading
    return y


def rrect(draw, box, radius, fill=None, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


# ---------------------------------------------------------------- masthead
def masthead(img, draw):
    # rainbow diagonal stripes, top-right (rank-1 accent)
    stripes = [(216, 35, 42), (232, 130, 30), (245, 184, 30), (18, 165, 160)]
    for i, col in enumerate(stripes):
        x0 = 838 + i * 26
        draw.polygon([(x0, 0), (x0 + 26, 0), (x0 - 34, 66), (x0 - 60, 66)], fill=col)
    draw.text((16, 12), "THE WORLD IN ONE DAY", font=F_BOLD(30), fill=GOLD)
    draw.text((16, 46), "SATURDAY 5 DECEMBER 2026", font=F_BOLD(44), fill=(255, 255, 255))
    draw.line([(16, 96), (1008, 96)], fill=(255, 255, 255), width=2)


# ------------------------------------------------------------------- banner
def banner(img, draw):
    x0, y0, x1, y1 = 16, 104, 1008, 250
    rrect(draw, (x0, y0, x1, y1), 14, fill=RED)
    # mountain scene, right side
    mx0, my1 = 716, 238
    draw.polygon([(mx0, my1), (mx0 + 110, 138), (mx0 + 220, my1)], fill=MAROON)
    draw.polygon([(mx0 + 150, my1), (mx0 + 236, 158), (mx0 + 300, my1)], fill=(94, 10, 24))
    draw.polygon([(mx0 + 110, 138), (mx0 + 88, 168), (mx0 + 132, 168)], fill=(255, 255, 255))
    draw.polygon([(mx0 + 236, 158), (mx0 + 220, 180), (mx0 + 252, 180)], fill=(255, 255, 255))
    draw.ellipse([mx0 + 238, 116, mx0 + 262, 140], fill=GOLD)
    draw.text((mx0 + 244, 118), "!", font=F_BOLD(20), fill=(16, 20, 28))
    # text, left side
    draw.text((36, 112), "PAKISTAN \u00b7 BALOCHISTAN \u00b7 BREAKING",
              font=F_BOLD(19), fill=GOLD)
    draw.text((36, 134), "HOSTAGES TAKEN AT", font=F_BOLD(43), fill=(255, 255, 255))
    draw.text((36, 178), "COPPER-GOLD MINE", font=F_BOLD(43), fill=(255, 255, 255))
    sub = ("Militants seized several people, including foreigners, "
           "at Reko Diq camp.")
    lines = wrap(draw, sub, F_REG(15), 664)
    assert len(lines) <= 1, f"banner sub wrapped to {len(lines)} lines"
    draw.text((36, 228), lines[0], font=F_REG(15), fill=(255, 225, 225))


# -------------------------------------------------------------------- cards
CARDS = [
    ("MARKETS", (232, 130, 30), "Bitcoin crashes below $50,000",
     "First time since Aug 2024; $48,688 at Friday\u2019s US close, worst week since Nov 2022."),
    ("UNITED STATES", (46, 125, 225), "Firing-squad execution set for today",
     "Supreme Court cleared Nidal Hasan\u2019s 1pm Texas execution \u2014 first US military execution since 1961."),
    ("LEBANON", (18, 165, 160), "Grenade wounds 3 soldiers in Beirut",
     "Attack near the airport road amid Hezbollah protests over an explosives-case referral."),
    ("GAZA", (225, 78, 138), "Winter storm floods the tent camps",
     "22,500 tents flooded or damaged; WHO warns over disease as rain drags into the weekend."),
    ("US ECONOMY", (47, 168, 102), "America shed 6,000 jobs in November",
     "Payrolls fell instead of rising 90,000 as forecast; unemployment ticked down to 4.0%."),
    ("CHESS \u00b7 GENEVA", (216, 35, 42), "Sindarov still leads Gukesh 5.5\u20133.5",
     "Game 9 drawn in 41 moves; challenger needs 2 points from 5 games for the world title."),
]


def card(draw, x, y, w, h, label, colour, headline, body):
    rrect(draw, (x, y, x + w, y + h), 10, fill=CREAM)
    rrect(draw, (x, y, x + w, y + 26), 10, fill=colour)
    draw.rectangle([x, y + 16, x + w, y + 26], fill=colour)
    draw.text((x + 12, y + 3), label, font=F_BOLD(17), fill=(255, 255, 255))
    hl = wrap(draw, headline, F_BOLD(24), w - 24)
    assert len(hl) <= 2, f"card headline too long: {headline!r} -> {hl}"
    draw_wrapped(draw, hl, x + 12, y + 32, F_BOLD(24), INK, 27)
    bl = wrap(draw, body, F_REG(15), w - 24)
    assert len(bl) <= 2, f"card body too long: {body!r} -> {bl}"
    draw_wrapped(draw, bl, x + 12, y + 32 + len(hl) * 27 + 2, F_REG(15), GREY, 18)


def cards_section(draw):
    xs = (16, 516)
    ys = (256, 390, 524)
    for i, (label, colour, headline, body) in enumerate(CARDS):
        card(draw, xs[i % 2], ys[i // 2], 492, 128, label, colour, headline, body)

# ------------------------------------------------------- around the world
MINIS = [
    ("kyiv", "Russian strikes kill 25 in Kyiv",
     "German embassy hit; envoy summoned"),
    ("rbi", "RBI lifts repo rate to 6%",
     "+50bp to tame inflation"),
    ("kim", "Kim wraps up China visit",
     "Talks with Xi end in Beijing"),
    ("space", "SpaceX launches spy satellites",
     "Falcon 9 lifts off from Vandenberg"),
    ("venezuela", "Gonz\u00e1lez and Machado at Coromoto",
     "Saint\u2019s feast in Guanare"),
    ("madagascar", "Warrant for ex-president",
     "Rajoelina wanted on terror charges"),
]


def icon(draw, kind, x, y):
    """Tiny flat icon inside a 48x48 box at (x, y)."""
    if kind == "kyiv":
        draw.rectangle([x + 6, y + 22, x + 18, y + 44], fill=(90, 96, 110))
        draw.rectangle([x + 22, y + 14, x + 34, y + 44], fill=(60, 64, 76))
        draw.rectangle([x + 38, y + 26, x + 44, y + 44], fill=(90, 96, 110))
        for dx, dy in [(30, 4), (38, 10), (22, 6)]:
            draw.line([(x + dx - 6, y + dy), (x + dx + 6, y + dy)], fill=(245, 184, 30), width=3)
            draw.line([(x + dx, y + dy - 6), (x + dx, y + dy + 6)], fill=(245, 184, 30), width=3)
    elif kind == "rbi":
        draw.polygon([(x + 4, y + 16), (x + 24, y + 4), (x + 44, y + 16)], fill=(47, 168, 102))
        for cx in (10, 22, 34):
            draw.rectangle([x + cx, y + 20, x + cx + 4, y + 40], fill=(60, 64, 76))
        draw.rectangle([x + 4, y + 40, x + 44, y + 44], fill=(60, 64, 76))
    elif kind == "kim":
        draw.rectangle([x + 4, y + 8, x + 22, y + 40], fill=(216, 35, 42))
        draw.polygon([(x + 8, y + 12), (x + 10, y + 16), (x + 14, y + 16), (x + 11, y + 19),
                      (x + 12, y + 23), (x + 8, y + 21), (x + 4, y + 23), (x + 5, y + 19),
                      (x + 2, y + 16), (x + 6, y + 16)], fill=(245, 184, 30))
        draw.rectangle([x + 26, y + 8, x + 44, y + 40], fill=(232, 130, 30))
        draw.rectangle([x + 26, y + 8, x + 44, y + 15], fill=(46, 125, 225))
        draw.rectangle([x + 26, y + 33, x + 44, y + 40], fill=(46, 125, 225))
    elif kind == "space":
        draw.polygon([(x + 24, y + 2), (x + 30, y + 18), (x + 18, y + 18)], fill=(216, 35, 42))
        draw.rectangle([x + 19, y + 18, x + 29, y + 34], fill=(230, 232, 236))
        draw.rectangle([x + 19, y + 34, x + 29, y + 36], fill=(60, 64, 76))
        draw.polygon([(x + 24, y + 36), (x + 20, y + 46), (x + 28, y + 46)], fill=(245, 184, 30))
        draw.ellipse([x + 4, y + 10, x + 8, y + 14], fill=(245, 184, 30))
        draw.ellipse([x + 40, y + 6, x + 44, y + 10], fill=(245, 184, 30))
    elif kind == "venezuela":
        draw.rectangle([x + 4, y + 10, x + 44, y + 20], fill=(245, 184, 30))
        draw.rectangle([x + 4, y + 20, x + 44, y + 30], fill=(46, 125, 225))
        draw.rectangle([x + 4, y + 30, x + 44, y + 40], fill=(216, 35, 42))
        for sx in (14, 24, 34):
            draw.ellipse([x + sx, y + 22, x + sx + 3, y + 25], fill=(255, 255, 255))
    elif kind == "madagascar":
        draw.line([(x + 24, y + 6), (x + 24, y + 42)], fill=(60, 64, 76), width=3)
        draw.line([(x + 10, y + 10), (x + 38, y + 10)], fill=(60, 64, 76), width=3)
        draw.polygon([(x + 6, y + 12), (x + 14, y + 12), (x + 10, y + 26)], fill=(245, 184, 30))
        draw.polygon([(x + 34, y + 12), (x + 42, y + 12), (x + 38, y + 26)], fill=(245, 184, 30))
        draw.rectangle([x + 16, y + 42, x + 32, y + 45], fill=(60, 64, 76))


def minis_section(draw):
    draw.text((16, 660), "AROUND THE WORLD", font=F_BOLD(20), fill=GOLD)
    draw.line([(230, 670), (1008, 670)], fill=(90, 96, 110), width=1)
    xs = (16, 349, 682)
    ys = (686, 754)
    for i, (kind, headline, sub) in enumerate(MINIS):
        x, y = xs[i % 3], ys[i // 3]
        rrect(draw, (x, y, x + 325, y + 62), 8, fill=CREAM)
        icon(draw, kind, x + 8, y + 7)
        hl = wrap(draw, headline, F_BOLD(17), 252)
        assert len(hl) <= 2, f"mini headline too long: {headline!r}"
        draw_wrapped(draw, hl, x + 64, y + 6, F_BOLD(17), INK, 19)
        draw.text((x + 64, y + 6 + len(hl) * 19 + 1), sub, font=F_REG(12), fill=GREY)


# ---------------------------------------------------------------- also today
ALSO = [
    "Bolton jailed 6 months, fined $2.25m over classified notes",
    "Vance meets Qatari, Emirati officials on Iran outreach",
    "Trump: Putin won\u2019t attend G20 in Florida; Lavrov to lead",
    "WMO: El Ni\u00f1o could run into 2027",
    "Macron urges firms to keep hiring young people",
    "23 African migrants die as boat sinks off Tunisia",
    "Hasina plans return to Bangladesh in early December",
    "Syria won\u2019t pay Assad-era debts to Russia, Iran",
    "Joshua Wong appeals 10-year Hong Kong sentence",
    "China jails US researcher Min Zin before summit",
    "India passes women\u2019s reservation, delimitation bills",
    "Amarinder Singh back in Congress, vows Punjab fight",
    "Andhra and Baroda reach SMAT cricket final",
    "Botswana cheetah welcomes 4 cubs at Kuno",
    "Trump loses bid to sell seized oil tanker",
    "UK: \u00a31.2bn miners\u2019 pension cash move confirmed",
]


def also_section(draw):
    draw.text((16, 824), "ALSO TODAY", font=F_BOLD(20), fill=GOLD)
    draw.line([(150, 834), (1008, 834)], fill=(90, 96, 110), width=1)
    f = F_REG(14)
    half = (len(ALSO) + 1) // 2
    for col, items in enumerate((ALSO[:half], ALSO[half:])):
        x = 16 + col * 500
        y = 850
        for item in items:
            assert text_w(draw, item, f) <= 470, f"ALSO item too wide: {item!r}"
            draw.text((x, y), "\u2022", font=f, fill=GOLD)
            draw.text((x + 14, y), item, font=f, fill=(230, 234, 240))
            y += 14
    return y


# ------------------------------------------------------------------ footer
def footer(draw, y_after_also):
    y = 968
    dc = ("DATE CHECK \u2014 NOT TODAY: Buffett died 1 Dec \u00b7 Kim visit ended 3 Dec "
          "\u00b7 Huang hearing 10 Dec \u00b7 Chess Game 7 was 3 Dec")
    draw.text((16, y), dc, font=F_REG(13), fill=FOOTGREY)
    y = 988
    ft = ("Sources: Reuters \u00b7 WSJ \u00b7 AP \u00b7 CNN \u00b7 Al Jazeera \u00b7 WHO/UN \u00b7 "
          "Chess.com \u2014 reported 5 Dec 2026 (Asia-Pacific) / set for 5 Dec.")
    draw.text((16, y), ft, font=F_REG(13), fill=FOOTGREY)
    return y + 18


def build():
    img = Image.new("RGB", (W, H), NAVY)
    draw = ImageDraw.Draw(img)
    masthead(img, draw)
    banner(img, draw)
    cards_section(draw)
    minis_section(draw)
    y = also_section(draw)
    end = footer(draw, y)
    assert end <= 1018, f"content ends at y={end}"
    img.save(OUT, optimize=True)
    size = os.path.getsize(OUT)
    if size > 250_000:
        img.quantize(colors=128, method=Image.MEDIAMAP).convert("RGB").save(OUT, optimize=True)
        size = os.path.getsize(OUT)
    print(f"wrote {OUT} {os.path.getsize(OUT)} bytes, content ends y={end}")
    return OUT


if __name__ == "__main__":
    build()
