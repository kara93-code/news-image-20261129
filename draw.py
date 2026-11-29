#!/usr/bin/env python3
"""Draw the 29 November 2026 broadsheet (1024x1024, Pillow, dev machine only).

Design plan (section 5C, written before any code):
Direction -- "High-Contrast Broadsheet, Sunday Edition". One newspaper
page in hard black, red and navy on warm newsprint, so the date, the
hero lead and the big numbers read at 300 pixels across.
Philosophy -- The day is young and the news is still arriving, so the
page leads with what Sunday itself produced (Taiwan's count, Spain's
vote, the Hormuz fire) and proves the date before it reports: a black
date bar, a UTC strip and a DATE CHECK box naming the big Saturday
stories left out.
Palette (6 named hexes): Newsprint #F7F3E8, Ink #111418, Signal Red
#C1121F, Navy #0F2A4A, Ochre #D98E00, Slate #5B6470.
Typography: masthead DejaVu Serif Bold 52; date bar Sans Bold 27;
UTC strip Sans Bold 11; hero headline Serif Bold 25; card headlines
Sans Bold 13; source badges Sans Bold 9 caps; region tags Sans Bold
10 caps; stat numbers Sans Bold 19; grid headlines Sans Bold 10;
DATE CHECK Sans Bold 11; footer Sans 9.
Layout: masthead + black date bar + two-line UTC strip; hero Taiwan
(scene left, results panel right); three rows of four drawn cards;
black stat band; red DATE CHECK; four-column text grid of 22; sources
footer with HOW SURE legend. No outer border.
One differentiating principle: no lead without a picture, a source
label and a checkable fact, plus a WHY IT MATTERS line; no story
first reported before 29 Nov anywhere except the DATE CHECK box.
"""

import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "assets", "entry.png")

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (17, 20, 24)
RED = (193, 18, 31)
NAVY = (15, 42, 74)
OCHRE = (217, 142, 0)
SLATE = (91, 100, 112)
WHITE = (255, 255, 255)
CREAM = (232, 226, 208)
LIGHTRED = (246, 220, 220)

FD = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FD + name, size)


F_MAST = font("DejaVuSerif-Bold.ttf", 52)
F_DATE = font("DejaVuSans-Bold.ttf", 27)
F_SUB = font("DejaVuSans.ttf", 13)
F_UTC = font("DejaVuSans-Bold.ttf", 11)
F_HERO = font("DejaVuSerif-Bold.ttf", 25)
F_HERO_SUB = font("DejaVuSans.ttf", 13)
F_TAG = font("DejaVuSans-Bold.ttf", 10)
F_HEAD = font("DejaVuSans-Bold.ttf", 13)
F_BODY = font("DejaVuSans.ttf", 11)
F_WHY = font("DejaVuSans-Bold.ttf", 10)
F_BADGE = font("DejaVuSans-Bold.ttf", 9)
F_STAT_N = font("DejaVuSans-Bold.ttf", 19)
F_STAT_L = font("DejaVuSans.ttf", 9)
F_GRID = font("DejaVuSans-Bold.ttf", 10)
F_GRID_S = font("DejaVuSans.ttf", 9)
F_CHECK = font("DejaVuSans-Bold.ttf", 11)
F_FOOT = font("DejaVuSans.ttf", 9)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap to a pixel width; returns list of lines."""
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, fill, max_w, leading=None):
    """Draw wrapped text; returns y after the last line."""
    if leading is None:
        leading = fnt.size + 3
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def badge(draw, x, y, label, bg=RED, fg=WHITE):
    """Small caps source badge; returns width used."""
    w = draw.textlength(label, font=F_BADGE) + 10
    draw.rectangle([x, y, x + w, y + 15], fill=bg)
    draw.text((x + 5, y + 2), label, font=F_BADGE, fill=fg)
    return w


def rule(draw, x, y, w, color=INK, h=2):
    draw.rectangle([x, y, x + w, y + h - 1], fill=color)


# ---------------------------------------------------------------- scenes
# Every scene is a flat vector vignette, drawn with rectangles, ellipses
# and polygons. Each takes the draw object and a box (x, y, w, h).

def scene_ballot(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    d.rectangle([x + 8, y + h - 26, x + w - 8, y + h - 8], fill=PAPER)
    d.rectangle([x + w // 2 - 14, y + 12, x + w // 2 + 14, y + h - 26], fill=RED)
    d.rectangle([x + w // 2 - 14, y + 12, x + w // 2 + 14, y + 22], fill=OCHRE)
    d.text((x + w // 2 - 6, y + 30), "✓", font=font("DejaVuSans-Bold.ttf", 26), fill=WHITE)
    d.ellipse([x + 6, y + 6, x + 18, y + 18], fill=OCHRE)
    d.ellipse([x + w - 18, y + 6, x + w - 6, y + 18], fill=OCHRE)


def scene_vote(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=RED)
    d.rectangle([x + 10, y + 10, x + w - 10, y + h - 10], fill=PAPER)
    d.rectangle([x + 16, y + 16, x + w - 16, y + 30], fill=INK)
    d.text((x + 20, y + 17), "VOTE", font=font("DejaVuSans-Bold.ttf", 11), fill=WHITE)
    for i, yy in enumerate((38, 52, 66)):
        d.rectangle([x + 16, y + yy, x + 26, y + yy + 10], fill=NAVY if i != 1 else RED)
        d.rectangle([x + 30, y + yy + 2, x + w - 16, y + yy + 8], fill=CREAM)


def scene_fire(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    d.rectangle([x, y + h - 22, x + w, y + h], fill=(28, 58, 90))
    d.polygon([(x + 14, y + h - 22), (x + 30, y + h - 22), (x + 26, y + 34),
               (x + 18, y + 34)], fill=INK)
    d.rectangle([x + 12, y + 30, x + 32, y + 40], fill=RED)
    d.polygon([(x + 38, y + 30), (x + 52, y + 14), (x + 66, y + 30)], fill=OCHRE)
    d.polygon([(x + 44, y + 30), (x + 52, y + 20), (x + 60, y + 30)], fill=RED)
    d.ellipse([x + 58, y + 12, x + 78, y + 32], fill=SLATE)
    d.ellipse([x + 66, y + 6, x + 82, y + 22], fill=(150, 158, 168))


def scene_flag(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=PAPER)
    d.rectangle([x, y, x + w, y + 26], fill=RED)
    d.ellipse([x + w // 2 - 11, y + 30, x + w // 2 + 11, y + 52], fill=NAVY)
    d.rectangle([x + 10, y + 60, x + w - 10, y + 66], fill=INK)
    d.rectangle([x + 10, y + 70, x + w - 10, y + 76], fill=OCHRE)
    d.polygon([(x + w // 2 - 16, y + 80), (x + w // 2 + 16, y + 80),
               (x + w // 2, y + h - 6)], fill=RED)


def scene_tennis(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(46, 110, 62))
    d.rectangle([x + 8, y + 8, x + w - 8, y + h - 8], outline=WHITE, width=2)
    d.line([x + w // 2, y + 8, x + w // 2, y + h - 8], fill=WHITE, width=2)
    d.ellipse([x + w // 2 - 9, y + h // 2 - 9, x + w // 2 + 9, y + h // 2 + 9],
              fill=OCHRE, outline=WHITE, width=2)


def scene_football(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(34, 96, 52))
    for i in range(4):
        d.line([x + 6, y + 14 + i * 18, x + w - 6, y + 14 + i * 18], fill=(255, 255, 255, 90) if False else (120, 170, 130), width=1)
    d.ellipse([x + w // 2 - 16, y + h // 2 - 16, x + w // 2 + 16, y + h // 2 + 16],
              fill=WHITE, outline=INK, width=2)
    d.polygon([(x + w // 2, y + h // 2 - 8), (x + w // 2 + 7, y + h // 2),
               (x + w // 2, y + h // 2 + 8), (x + w // 2 - 7, y + h // 2)],
              fill=INK)


def scene_offline(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=INK)
    d.rectangle([x + 10, y + 12, x + w - 10, y + h - 22], fill=NAVY)
    d.rectangle([x + 16, y + 18, x + w - 16, y + 30], fill=RED)
    d.text((x + 20, y + 19), "OFFLINE", font=font("DejaVuSans-Bold.ttf", 10), fill=WHITE)
    for yy in (38, 50):
        d.rectangle([x + 16, y + yy, x + w - 16, y + yy + 6], fill=CREAM)
    d.line([x + 8, y + h - 8, x + w - 8, y + 36], fill=RED, width=4)


def scene_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=OCHRE)
    d.polygon([(x + 12, y + 16), (x + 44, y + 8), (x + 70, y + 22),
               (x + 62, y + 52), (x + 34, y + 66), (x + 10, y + 48)], fill=NAVY)
    d.ellipse([x + 38, y + 26, x + 50, y + 38], fill=RED)
    d.line([x + 10, y + 70, x + w - 10, y + 70], fill=INK, width=2)


def scene_tv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SLATE)
    d.rectangle([x + 8, y + 12, x + w - 8, y + h - 26], fill=INK)
    d.rectangle([x + 14, y + 18, x + w - 14, y + h - 32], fill=NAVY)
    d.line([x + 14, y + 18, x + w - 14, y + h - 32], fill=RED, width=5)
    d.line([x + w - 14, y + 18, x + 14, y + h - 32], fill=RED, width=5)
    d.rectangle([x + w // 2 - 12, y + h - 20, x + w // 2 + 12, y + h - 10], fill=INK)


def scene_chip(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    d.rectangle([x + 22, y + 22, x + w - 22, y + h - 22], fill=INK, outline=OCHRE, width=2)
    for xx in (30, 44, 58):
        d.line([x + xx, y + 8, x + xx, y + 22], fill=OCHRE, width=2)
        d.line([x + xx, y + h - 22, x + xx, y + h - 8], fill=OCHRE, width=2)
    d.text((x + 30, y + 34), "AI", font=font("DejaVuSans-Bold.ttf", 22), fill=WHITE)


def scene_oranges(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=CREAM)
    d.rectangle([x + 8, y + 46, x + w - 8, y + h - 8], fill=(150, 96, 48))
    for cx, cy in ((24, 40), (48, 32), (70, 42), (36, 56), (60, 58)):
        d.ellipse([x + cx - 11, y + cy - 11, x + cx + 11, y + cy + 11], fill=OCHRE)
    d.rectangle([x + 8, y + 12, x + 34, y + 24], fill=RED)
    d.text((x + 11, y + 13), "1 t", font=font("DejaVuSans-Bold.ttf", 10), fill=WHITE)


def scene_stage(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=INK)
    d.polygon([(x + 10, y + h - 10), (x + 30, y + 18), (x + 50, y + h - 10)], fill=OCHRE)
    d.polygon([(x + 34, y + h - 10), (x + 54, y + 18), (x + 74, y + h - 10)], fill=RED)
    d.ellipse([x + 12, y + 10, x + 24, y + 22], fill=WHITE)
    d.ellipse([x + 60, y + 8, x + 72, y + 20], fill=WHITE)
    d.rectangle([x + 8, y + h - 8, x + w - 8, y + h - 4], fill=RED)


def scene_church(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    d.rectangle([x + 30, y + 26, x + w - 30, y + h - 8], fill=PAPER)
    d.polygon([(x + 26, y + 28), (x + w // 2, y + 8), (x + w - 26, y + 28)], fill=RED)
    d.rectangle([x + w // 2 - 2, y + 2, x + w // 2 + 2, y + 12], fill=OCHRE)
    d.rectangle([x + w // 2 - 7, y + 44, x + w // 2 + 7, y + h - 8], fill=INK)

# ---------------------------------------------------------------- layout

def draw_card(d, x, y, w, h, scene, tag, headline, body, why, source, source_bg=RED):
    d.rectangle([x, y, x + w, y + h], outline=INK, width=1)
    d.rectangle([x + 1, y + 1, x + w - 1, y + 21], fill=INK)
    d.text((x + 6, y + 4), tag, font=F_TAG, fill=WHITE)
    bw = d.textlength(source, font=F_BADGE) + 10
    badge(d, x + w - 6 - bw, y + 4, source, bg=source_bg)
    sw = 68
    scene(d, x + 6, y + 28, sw, 64)
    tx = x + 6 + sw + 8
    tw = w - sw - 20
    head_lines = wrap(d, headline, F_HEAD, tw)[:2]
    yy = y + 27
    for line in head_lines:
        d.text((tx, yy), line, font=F_HEAD, fill=INK)
        yy += 15
    body_lines = wrap(d, body, F_BODY, tw)[:4]
    yy += 2
    for line in body_lines:
        d.text((tx, yy), line, font=F_BODY, fill=INK)
        yy += 13
    d.text((x + 6, y + h - 16), "WHY: " + why, font=F_WHY, fill=RED)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 28  # side margin

    # Masthead
    d.text((mx, 8), "THE WORLD IN ONE DAY", font=F_MAST, fill=INK)
    d.text((mx, 66), "Sunday's news from every region, checked against the date  —  one page, 35 stories.",
           font=F_SUB, fill=SLATE)
    rule(d, mx, 92, W - 2 * mx, color=RED, h=3)

    # Black date bar
    d.rectangle([mx, 100, W - mx, 134], fill=INK)
    d.text((mx + 10, 107), "SUNDAY 29 NOVEMBER 2026", font=F_DATE, fill=WHITE)
    right = "35 STORIES  ·  11 REGIONS  ·  8 FIELDS"
    d.text((W - mx - 10 - d.textlength(right, font=F_TAG), 114), right,
           font=F_TAG, fill=OCHRE)

    # UTC strip, two lines
    d.text((mx, 140), "THE DAY IN UTC  —  00:11 DWP STILL OFFLINE  ·  01:11 US HAS 3 FRONTIER AI FIRMS  ·  02:10 BLOCKADE SQUEEZES IRAN",
           font=F_UTC, fill=RED)
    d.text((mx, 156), "03:11 LE SSERAFIM IN SINGAPORE  ·  08:00 SPAIN POLLS OPEN  ·  16:30 ARSENAL v MAN CITY  ·  19:00 SPAIN POLLS CLOSE",
           font=F_UTC, fill=RED)
    rule(d, mx, 174, W - 2 * mx, color=INK, h=2)

    # ---- Hero: Taiwan
    hy, hh = 182, 160
    d.rectangle([mx, hy, W - mx, hy + hh], outline=INK, width=2)
    d.rectangle([mx, hy, W - mx, hy + 22], fill=RED)
    d.text((mx + 8, hy + 4), "TAIWAN  ·  ELECTION  —  THE DAY'S BIGGEST STORY", font=F_TAG, fill=WHITE)
    hbw = d.textlength("OFFICIAL · CEC", font=F_BADGE) + 10
    badge(d, W - mx - 8 - hbw, hy + 4, "OFFICIAL · CEC", bg=WHITE, fg=RED)
    scene_ballot(d, mx + 10, hy + 32, 120, 116)
    hx = mx + 142
    hw = 560
    yy = text_block(d, hx, hy + 30, "KMT WINS 11–10 AS TAIWAN VOTES NUCLEAR BACK",
                    F_HERO, INK, hw, leading=29)
    yy = text_block(d, hx, yy + 4,
                    "Final count out 00:20 Sunday: KMT 11 of 22 mayor posts, DPP 10, one "
                    "independent. Referendum passes 7.43m–4.56m (62%).",
                    F_HERO_SUB, INK, hw, leading=16)
    d.text((hx, yy + 4), "WHY IT MATTERS: a split verdict sets up the 2028 race — and Beijing says",
           font=F_WHY, fill=RED)
    d.text((hx, yy + 18), "reunification “cannot be stopped”.", font=F_WHY, fill=RED)
    # Results panel
    px = W - mx - 210
    d.rectangle([px, hy + 30, W - mx - 8, hy + hh - 8], fill=INK)
    d.text((px + 10, hy + 36), "THE COUNT", font=F_TAG, fill=OCHRE)
    rows = [("KMT", "11"), ("DPP", "10"), ("IND", "1"),
            ("YES", "7,434,677"), ("NO", "4,557,768")]
    ry = hy + 54
    for label, val in rows:
        d.text((px + 10, ry), label, font=F_TAG, fill=WHITE)
        vw = d.textlength(val, font=F_STAT_N)
        d.text((W - mx - 18 - vw, ry - 4), val, font=F_STAT_N, fill=WHITE)
        ry += 17
    d.text((px + 10, ry), "YES 62.0%  ·  TURNOUT 62.79%", font=F_STAT_L, fill=OCHRE)

    # ---- Cards: 3 rows x 4
    cards = [
        (scene_vote, "SPAIN · VOTES TODAY", "SPAIN VOTES IN SNAP ELECTION",
         "Polls 09:00–20:00 CET; 38.7m voters, 350 seats. Final polls: PP 31.4%, PSOE 29.1%, Vox 17.9%.",
         "PP–Vox rule brings in the far right.", "REUTERS"),
        (scene_fire, "HORMUZ · TANKER FIRE", "TANKER ABLAZE AFTER MINE HIT OFF HORMUZ",
         "Iran navy: a tanker caught fire east of the strait early Sunday after hitting a mine.",
         "Strait shut; the war moves to the mines.", "IRAN NAVY"),
        (scene_flag, "CHINA · TAIWAN", "BEIJING: REUNIFICATION “CANNOT BE STOPPED”",
         "China reacts Sunday to Taiwan's split verdict; the DPP doubled its local tally.",
         "Sets the tone into the 2028 race.", "REPORTED"),
        (scene_tennis, "DAVIS CUP · FINAL", "SPAIN v ITALY IN DAVIS CUP FINAL TODAY",
         "Alcaraz leads Spain into the Bologna final; holders Italy chase a fourth straight title.",
         "Last year's final, rematched.", "REPORTED"),
        (scene_football, "FOOTBALL · TODAY 16:30", "ARSENAL HOST MAN CITY AT 16:30",
         "Top-of-table clash at the Emirates. City have won one of their last six in league and Europe.",
         "A home win stretches Arsenal's lead.", "REPORTED"),
        (scene_offline, "UK · CYBER", "DWP SYSTEMS STILL OFFLINE ON SUNDAY",
         "Benefits and pension portals stay down after a confirmed attack; payments continue as normal.",
         "Millions locked out of claims.", "OFFICIAL"),
        (scene_map, "SUDAN · BLUE NILE", "ARMY RETAKES SAMSOUR IN BLUE NILE",
         "The Sudanese army seizes the village after clashes with the RSF and its allies in the south.",
         "Fighting grinds on, no end in sight.", "REPORTED"),
        (scene_tv, "TURKEY · MEDIA", "OWNER: OFFICIALS “DESTROYED” OPPOSITION TV",
         "A pro-opposition channel is dismantled, its owner tells the BBC.",
         "Another independent voice goes dark.", "BBC"),
        (scene_chip, "TECH · AI RACE", "US HAS 3 FRONTIER AI FIRMS; CHINA DOZENS",
         "America's AI lead narrows to three frontier labs as China fields dozens of rival firms.",
         "The AI race is now a numbers game.", "REPORTED"),
        (scene_oranges, "UK · CRIME", "8 ARRESTED IN ORANGE-BOX COCAINE HAUL",
         "Almost a tonne of cocaine is found hidden in boxes of oranges, police say.",
         "Drugs hidden inside fruit boxes.", "BBC"),
        (scene_stage, "CULTURE · SINGAPORE", "LE SSERAFIM PLAY SINGAPORE",
         "The K-pop group holds its Pureflow concert in Singapore on Sunday.",
         "One stage, one city, one night.", "REPORTED"),
        (scene_church, "GREECE · ISTANBUL", "GREEK PRESIDENT IN ISTANBUL FOR FEAST",
         "President Tassoulas visits the Ecumenical Patriarchate for its thronal feast and liturgy.",
         "A rare Athens–Istanbul moment.", "REUTERS"),
    ]
    cw = (W - 2 * mx - 3 * 10) // 4
    ch = 132
    cy = hy + hh + 8
    for i, (scene, tag, head, body, why, src) in enumerate(cards):
        r, c = divmod(i, 4)
        x = mx + c * (cw + 10)
        y = cy + r * (ch + 6)
        draw_card(d, x, y, cw, ch, scene, tag, head, body, why, src)

    grid_y = cy + 3 * (ch + 6) + 6

    # ---- Stat band
    sy = grid_y
    d.rectangle([mx, sy, W - mx, sy + 52], fill=INK)
    stats = [("35", "STORIES"), ("11", "REGIONS"), ("8", "FIELDS"),
             ("7,434,677", "YES VOTES"), ("38.7M", "SPAIN VOTERS"), ("62%", "REFERENDUM YES")]
    seg = (W - 2 * mx) // 6
    for i, (num, lab) in enumerate(stats):
        cx = mx + i * seg + seg // 2
        nw = d.textlength(num, font=F_STAT_N)
        d.text((cx - nw // 2, sy + 6), num, font=F_STAT_N, fill=WHITE)
        lw = d.textlength(lab, font=F_STAT_L)
        d.text((cx - lw // 2, sy + 30), lab, font=F_STAT_L, fill=OCHRE)

    # ---- DATE CHECK
    dy = sy + 52 + 8
    d.rectangle([mx, dy, W - mx, dy + 56], outline=RED, width=2)
    d.text((mx + 8, dy + 5), "DATE CHECK — LEFT OUT BECAUSE THEY ARE NOT 29 NOVEMBER:",
           font=F_CHECK, fill=RED)
    text_block(d, mx + 8, dy + 22,
               "Myanmar strikes (~60 dead in 3 days), LA quake M5.0, Sea Lion ruling (18–3), "
               "Macy's 100th parade, Kunar blast (10 dead), Moscow drone night (1,246 claimed) — "
               "all Saturday 28 Nov. Trump–Putin post Thu 26 Nov; SpaceX Starmind Wed 25 Nov.",
               F_BODY, INK, W - 2 * mx - 16, leading=14)

    # ---- Text grid: 22 more stories, 4 columns
    gy = dy + 56 + 8
    d.text((mx, gy), "MORE OF THE DAY — 22 STORIES IN BRIEF", font=F_TAG, fill=RED)
    rule(d, mx, gy + 14, W - 2 * mx, color=INK, h=1)
    grid = [
        "Taipei: Chiang re-elected, 53.7%",
        "Taichung flips to DPP after 8 years",
        "Yunlin by 173 votes; Hualien by 357",
        "Councils: KMT 341, DPP 309, TPP 34",
        "Referendum yes hit 37.17% (25% needed)",
        "Independent Ann Kao took Hsinchu City",
        "DPP doubled its tally — best in a decade",
        "Spain: 176 of 350 seats for a majority",
        "Spain: first results about 22:30 local",
        "Spain: Vox campaigned on deportations",
        "Spain: housing drove a 4m-worker strike",
        "Spain: Sanchez seeks another term",
        "Hormuz: 2nd tanker hit near Khasab (CLAIM)",
        "Hormuz: tanker crew fate not disclosed",
        "Davis Cup: Italy chase a 4th straight title",
        "Davis Cup: Musetti v Jodar; Cobolli v Alcaraz",
        "Davis Cup: Ferrer captains Spain last time",
        "Arsenal: City won one of their last six",
        "Arsenal: kick-off 16:30 at the Emirates",
        "DWP: NCSC and cyber centre investigating",
        "DWP: claimants locked out of accounts",
        "Riemann: Claude claim unverified (CLAIM)",
    ]
    col_w = (W - 2 * mx - 3 * 12) // 4
    row_h = 13
    yy = gy + 20
    for i, item in enumerate(grid):
        r, c = divmod(i, 4)
        x = mx + c * (col_w + 12)
        y = yy + r * row_h
        while d.textlength(item, font=F_GRID_S) > col_w - 10 and len(item) > 10:
            item = item.rsplit(" ", 1)[0] + "…"
        d.text((x, y), "▪ ", font=F_GRID_S, fill=RED)
        d.text((x + 10, y), item, font=F_GRID_S, fill=INK)

    # ---- Footer: sources + HOW SURE legend
    fy = yy + 6 * row_h + 4
    rule(d, mx, fy, W - 2 * mx, color=INK, h=1)
    d.text((mx, fy + 5),
           "Sources: Taiwan CEC · Reuters · Iran navy · BBC · UKMTO · NCSC · wires.  HOW SURE:  OFFICIAL = confirmed by authority  ·  "
           "REPORTED = reported by wires  ·  CLAIM = one side's claim, unverified.",
           font=F_FOOT, fill=SLATE)
    d.text((mx, fy + 18), "THE WORLD IN ONE DAY — Sunday 29 November 2026. All 35 stories first reported, or happening, on 29 November 2026.",
           font=F_FOOT, fill=SLATE)

    return img, d, mx, grid_y


if __name__ == "__main__":
    img, d, mx, grid_y = main()
    img.save(OUT)
    print("saved", OUT, img.size, os.path.getsize(OUT))
