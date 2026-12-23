#!/usr/bin/env python3
"""Draw entry.png: a cat secretly running a Christmas bakery.

An orange tabby in a chef's hat and oversized red apron stands behind the
bakery counter, one paw on a rolling pin, caught mid-bake and staring at the
viewer with wide "caught!" eyes. Behind it: a glowing brick oven, shelves of
Christmas bakes, a snowy window, garland and string lights. A small sign on
the counter reads "BACK IN 5 MINUTES — THE CAT IS IN CHARGE".

Procedural PIL drawing, fully deterministic (no randomness, no time, no
network). Renders at 2x supersampling, downscales with LANCZOS to 1024x1024.
Run:  python3 gen_image.py   (writes entry.png next to this file)
"""
import math
import os

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

S = 2  # supersample factor
W = H = 1024

# ---- palette ---------------------------------------------------------------
WALL_TOP = (252, 236, 203)
WALL_BOT = (238, 209, 164)
WALL_SHADOW = (226, 192, 146)
WOOD = (172, 118, 62)
WOOD_DARK = (134, 88, 42)
WOOD_LINE = (112, 72, 34)
WOOD_TOP = (196, 142, 78)
FUR = (235, 146, 58)
FUR_DARK = (198, 110, 28)
FUR_LIGHT = (252, 238, 210)
CREAM = (250, 236, 206)
EYE_GREEN = (58, 150, 76)
EYE_DARK = (34, 104, 50)
PINK = (232, 140, 140)
NOSE = (206, 96, 96)
OUTLINE = (62, 40, 22)
APRON = (178, 44, 44)
APRON_DARK = (138, 28, 28)
OVEN_GLOW = (255, 166, 66)
FIRE = (255, 122, 26)
NIGHT = (38, 58, 96)
NIGHT_DEEP = (24, 38, 70)
PINE = (46, 110, 62)
PINE_DARK = (30, 84, 46)
BAUBLE = (198, 52, 52)
GOLD = (232, 186, 84)
SNOW = (244, 248, 252)
FLOUR = (252, 250, 244)


def sc(v):
    return int(round(v * S))


def lerp(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def rrect(d, box, radius, **kw):
    d.rounded_rectangle([sc(box[0]), sc(box[1]), sc(box[2]), sc(box[3])],
                        radius=sc(radius), **kw)


def ell(d, box, **kw):
    d.ellipse([sc(box[0]), sc(box[1]), sc(box[2]), sc(box[3])], **kw)


def poly(d, pts, **kw):
    d.polygon([(sc(x), sc(y)) for x, y in pts], **kw)


def line(d, pts, width, **kw):
    d.line([(sc(x), sc(y)) for x, y in pts], width=sc(width), **kw)


def arc(d, box, start, end, width, **kw):
    d.arc([sc(box[0]), sc(box[1]), sc(box[2]), sc(box[3])],
          start, end, width=sc(width), **kw)


def text(d, xy, s, size, fill, font=FONT_BOLD, anchor="mm"):
    f = ImageFont.truetype(font, sc(size))
    d.text((sc(xy[0]), sc(xy[1])), s, font=f, fill=fill, anchor=anchor)


def soft_glow(img, box, color, blur):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.ellipse([sc(box[0]), sc(box[1]), sc(box[2]), sc(box[3])],
               fill=color + (255,))
    img.alpha_composite(layer.filter(ImageFilter.GaussianBlur(sc(blur))))


# ---- scene -----------------------------------------------------------------
def draw_wall(img):
    d = ImageDraw.Draw(img)
    for y in range(0, sc(710)):
        t = y / sc(710)
        c = lerp(WALL_TOP, WALL_BOT, t)
        d.line([(0, y), (sc(W), y)], fill=c + (255,))
    # warm glow from the oven (left) and cool moonlight (right)
    soft_glow(img, (-120, 380, 420, 760), (255, 190, 110), 90)
    soft_glow(img, (700, 40, 1080, 380), (170, 200, 240), 100)


def draw_window(img):
    d = ImageDraw.Draw(img)
    # frame
    rrect(d, (692, 84, 968, 336), 12, fill=(255, 255, 255),
          outline=OUTLINE, width=sc(5))
    # night sky
    for y in range(sc(98), sc(322)):
        t = (y - sc(98)) / sc(224)
        c = lerp(NIGHT, NIGHT_DEEP, t)
        d.line([(sc(706), y), (sc(954), y)], fill=c + (255,))
    # moon
    ell(d, (886, 116, 938, 168), fill=(255, 244, 200, 255))
    ell(d, (894, 124, 930, 160), fill=(255, 250, 220, 255))
    # snowflakes outside
    for (x, y, r) in [(730, 130, 4), (770, 210, 5), (830, 150, 4), (860, 250, 5),
                      (910, 210, 4), (740, 280, 4), (800, 290, 3), (940, 280, 4),
                      (760, 170, 3), (900, 130, 3)]:
        ell(d, (x - r, y - r, x + r, y + r), fill=SNOW + (255,))
    # pine silhouette at the bottom of the window
    poly(d, [(706, 322), (770, 250), (800, 322)], fill=(18, 48, 34, 255))
    poly(d, [(790, 322), (870, 230), (920, 322)], fill=(22, 58, 40, 255))
    poly(d, [(900, 322), (954, 260), (954, 322)], fill=(18, 48, 34, 255))
    # cross bars
    d.rectangle([sc(824), sc(98), sc(836), sc(322)], fill=(255, 255, 255, 255))
    d.rectangle([sc(706), sc(204), sc(954), sc(216)], fill=(255, 255, 255, 255))
    # snow on the sill
    rrect(d, (682, 336, 978, 356), 6, fill=SNOW, outline=OUTLINE, width=sc(3))
    ell(d, (700, 330, 760, 352), fill=SNOW + (255,))
    ell(d, (880, 330, 950, 354), fill=SNOW + (255,))


def draw_garland(img):
    d = ImageDraw.Draw(img)
    # pine swag across the top
    for cx in range(60, 1000, 46):
        sag = 26 + 34 * math.sin(math.pi * (cx - 40) / 920.0)
        ell(d, (cx - 30, 6 + sag - 22, cx + 30, 6 + sag + 22),
            fill=PINE + (255,), outline=PINE_DARK + (255,), width=sc(2))
    # baubles and lights hanging from the swag
    for i, cx in enumerate(range(90, 980, 74)):
        sag = 26 + 34 * math.sin(math.pi * (cx - 40) / 920.0)
        line(d, [(cx, 6 + sag + 14), (cx, 6 + sag + 34)], 2,
             fill=PINE_DARK + (255,))
        if i % 3 == 0:
            ell(d, (cx - 11, 6 + sag + 32, cx + 11, 6 + sag + 54),
                fill=BAUBLE + (255,), outline=OUTLINE + (255,), width=sc(2))
            ell(d, (cx - 4, 6 + sag + 38, cx + 2, 6 + sag + 44),
                fill=(255, 200, 200, 255))
        elif i % 3 == 1:
            ell(d, (cx - 10, 6 + sag + 32, cx + 10, 6 + sag + 52),
                fill=GOLD + (255,), outline=OUTLINE + (255,), width=sc(2))
        else:
            ell(d, (cx - 8, 6 + sag + 34, cx + 8, 6 + sag + 50),
                fill=(255, 226, 130, 255), outline=OUTLINE + (255,), width=sc(2))


def draw_oven(img):
    d = ImageDraw.Draw(img)
    # brick oven body, left
    rrect(d, (56, 360, 336, 700), 18, fill=(176, 96, 58),
          outline=OUTLINE, width=sc(4))
    # brick courses
    for y in (410, 460, 510, 560, 610, 660):
        d.line([(sc(56), sc(y)), (sc(336), sc(y))], fill=(140, 66, 38, 255),
               width=sc(3))
    for (x, y0, y1) in [(140, 360, 410), (230, 410, 460), (140, 460, 510),
                        (230, 510, 560), (140, 560, 610), (230, 610, 660),
                        (140, 660, 700)]:
        d.line([(sc(x), sc(y0)), (sc(x), sc(y1))], fill=(140, 66, 38, 255),
               width=sc(3))
    # arched opening
    d.pieslice([sc(106), sc(430), sc(286), sc(640)], 180, 360,
               fill=(40, 20, 12, 255))
    d.rectangle([sc(106), sc(535), sc(286), sc(640)], fill=(40, 20, 12, 255))
    # fire glow inside
    soft_glow(img, (120, 520, 272, 640), (255, 150, 40), 22)
    for (x0, y0, x1, y1) in [(140, 600, 170, 640), (176, 590, 210, 640),
                             (216, 602, 244, 640)]:
        poly(d, [(x0, y1), ((x0 + x1) // 2, y0), (x1, y1)],
             fill=FIRE + (255,))
    ell(d, (150, 616, 240, 640), fill=(255, 200, 90, 255))
    # arch trim
    arc(d, (100, 424, 292, 646), 180, 360, 10, fill=(232, 200, 160, 255))
    # loaf baking on the oven ledge
    ell(d, (150, 648, 242, 690), fill=(196, 128, 58, 255),
        outline=OUTLINE + (255,), width=sc(3))
    line(d, [(168, 662), (224, 662)], 3, fill=OUTLINE + (255,))
    line(d, [(168, 674), (224, 674)], 3, fill=OUTLINE + (255,))


def draw_shelves(img):
    d = ImageDraw.Draw(img)
    for sy in (392, 512):
        d.rectangle([sc(700), sc(sy), sc(968), sc(sy + 14)],
                    fill=WOOD_DARK + (255,), outline=OUTLINE + (255,),
                    width=sc(3))
    # top shelf: stollen loaf, mince pies, gingerbread house
    ell(d, (716, 356, 806, 392), fill=(188, 122, 52, 255),
        outline=OUTLINE + (255,), width=sc(3))
    line(d, [(730, 370), (792, 370)], 3, fill=OUTLINE + (255,))
    for (x, y) in [(830, 366), (866, 360), (902, 368)]:
        ell(d, (x - 16, y - 10, x + 16, y + 12), fill=(150, 84, 44, 255),
            outline=OUTLINE + (255,), width=sc(2))
        ell(d, (x - 7, y - 5, x + 7, y + 4), fill=(226, 170, 90, 255))
    # gingerbread house
    poly(d, [(930, 392), (930, 356), (954, 340), (968, 356), (968, 392)],
         fill=(150, 92, 46, 255), outline=OUTLINE + (255,))
    line(d, [(930, 360), (968, 360)], 2, fill=(255, 245, 220, 255))
    ell(d, (946, 368, 960, 382), fill=(255, 245, 220, 255))
    # bottom shelf: jars and a tray of cookies
    rrect(d, (716, 452, 758, 512), 8, fill=(214, 88, 88),
          outline=OUTLINE + (255,), width=sc(3))
    rrect(d, (766, 452, 808, 512), 8, fill=(88, 150, 88),
          outline=OUTLINE + (255,), width=sc(3))
    ell(d, (730, 430, 744, 444), fill=(255, 220, 150, 255))
    ell(d, (780, 430, 794, 444), fill=(255, 220, 150, 255))
    rrect(d, (824, 486, 962, 512), 6, fill=(120, 78, 44),
          outline=OUTLINE + (255,), width=sc(3))
    for x in (842, 876, 910, 944):
        ell(d, (x - 12, 462, x + 12, 486), fill=(196, 128, 58, 255),
            outline=OUTLINE + (255,), width=sc(2))


def draw_gingerbread_man(d, cx, cy, s):
    """Small gingerbread man, s = half-height."""
    w = int(s * 0.72)
    ell(d, (cx - w // 2, cy - s // 2, cx + w // 2, cy + s // 2),
        fill=(150, 92, 46, 255), outline=OUTLINE + (255,), width=sc(2))
    ell(d, (cx - int(w * 0.42), cy - s, cx + int(w * 0.42), cy - s // 3),
        fill=(150, 92, 46, 255), outline=OUTLINE + (255,), width=sc(2))
    # arms and legs
    for (x0, y0, x1, y1) in [(-w, -s // 4, -w // 3, s // 6),
                             (w // 3, s // 6, w, -s // 4),
                             (-w // 2, s // 2, -w // 4, s),
                             (w // 4, s, w // 2, s // 2)]:
        line(d, [(cx + x0, cy + y0), (cx + x1, cy + y1)], max(3, s // 6),
             fill=(150, 92, 46, 255))
    # icing dots
    ell(d, (cx - 5, cy - int(s * 0.72) - 3, cx + 5, cy - int(s * 0.72) + 3),
        fill=(255, 245, 220, 255))
    ell(d, (cx - 4, cy + 2, cx + 4, cy + 10), fill=(198, 52, 52, 255))
    ell(d, (cx - 4, cy + 16, cx + 4, cy + 24), fill=(88, 150, 88, 255))


# ---- the cat ----------------------------------------------------------------
def draw_cat(img):
    d = ImageDraw.Draw(img)
    # (no tail visible: the cat is tucked behind the counter)
    # body (behind the counter, apron covers it)
    ell(d, (356, 520, 668, 760), fill=FUR + (255,), outline=OUTLINE + (255,),
        width=sc(4))
    # belly fur tuft
    ell(d, (440, 600, 584, 700), fill=FUR_LIGHT + (255,))
    # apron: oversized red, tied at the neck
    poly(d, [(392, 580), (632, 580), (660, 760), (364, 760)],
         fill=APRON + (255,), outline=OUTLINE + (255,))
    poly(d, [(392, 580), (632, 580), (610, 640), (414, 640)],
         fill=APRON_DARK + (255,))
    # apron straps
    line(d, [(420, 580), (452, 520)], 10, fill=APRON_DARK + (255,))
    line(d, [(604, 580), (572, 520)], 10, fill=APRON_DARK + (255,))
    # paw-print emblem on the apron
    ell(d, (496, 648, 528, 676), fill=CREAM + (255,))
    for (x, y) in [(492, 636), (508, 628), (524, 636)]:
        ell(d, (x - 6, y - 8, x + 6, y + 8), fill=CREAM + (255,))
    # flour smudge on the apron
    ell(d, (420, 700, 470, 726), fill=FLOUR + (200,))
    ell(d, (560, 716, 606, 738), fill=FLOUR + (200,))
    # head
    ell(d, (372, 300, 652, 560), fill=FUR + (255,), outline=OUTLINE + (255,),
        width=sc(4))
    # ears
    poly(d, [(396, 340), (420, 236), (486, 316)], fill=FUR + (255,),
         outline=OUTLINE + (255,))
    poly(d, [(538, 316), (604, 236), (628, 340)], fill=FUR + (255,),
         outline=OUTLINE + (255,))
    poly(d, [(414, 322), (428, 262), (466, 308)], fill=PINK + (255,))
    poly(d, [(558, 308), (596, 262), (610, 322)], fill=PINK + (255,))
    # forehead stripes
    for (x0, y0, x1, y1) in [(472, 316, 488, 352), (512, 312, 512, 352),
                             (552, 316, 536, 352)]:
        line(d, [(x0, y0), (x1, y1)], 7, fill=FUR_DARK + (255,))
    # cheek stripes
    for (x0, y0, x1, y1) in [(384, 430, 414, 442), (388, 458, 416, 464),
                             (640, 430, 610, 442), (636, 458, 608, 464)]:
        line(d, [(x0, y0), (x1, y1)], 6, fill=FUR_DARK + (255,))
    # muzzle
    ell(d, (440, 452, 584, 548), fill=FUR_LIGHT + (255,))
    # chef hat (tilted, puffy)
    ell(d, (400, 196, 520, 300), fill=(255, 255, 255, 255),
        outline=OUTLINE + (255,), width=sc(3))
    ell(d, (480, 176, 600, 292), fill=(255, 255, 255, 255),
        outline=OUTLINE + (255,), width=sc(3))
    ell(d, (540, 210, 628, 296), fill=(255, 255, 255, 255),
        outline=OUTLINE + (255,), width=sc(3))
    rrect(d, (420, 272, 606, 316), 12, fill=(250, 250, 250),
          outline=OUTLINE + (255,), width=sc(3))
    # flour dust on the hat
    ell(d, (452, 226, 500, 252), fill=(238, 232, 220, 255))
    # eyes: wide, caught in the act
    for cx in (452, 572):
        ell(d, (cx - 42, 380, cx + 42, 452), fill=(255, 255, 255, 255),
            outline=OUTLINE + (255,), width=sc(3))
        ell(d, (cx - 26, 392, cx + 26, 444), fill=EYE_GREEN + (255,))
        ell(d, (cx - 13, 396, cx + 13, 440), fill=(16, 24, 16, 255))
        ell(d, (cx - 18, 396, cx - 4, 410), fill=(255, 255, 255, 255))
    # raised eyebrows
    arc(d, (414, 356, 492, 392), 200, 340, 6, fill=OUTLINE + (255,))
    arc(d, (532, 356, 610, 392), 200, 340, 6, fill=OUTLINE + (255,))
    # blush
    ell(d, (392, 462, 428, 486), fill=(244, 160, 150, 160))
    ell(d, (596, 462, 632, 486), fill=(244, 160, 150, 160))
    # nose + open "o" mouth
    poly(d, [(498, 462), (526, 462), (512, 482)], fill=NOSE + (255,),
         outline=OUTLINE + (255,))
    ell(d, (496, 492, 528, 522), fill=(96, 40, 36, 255),
        outline=OUTLINE + (255,), width=sc(2))
    ell(d, (504, 508, 520, 520), fill=(214, 110, 110, 255))
    # whiskers
    for (x0, y0, x1, y1) in [(440, 470, 372, 452), (442, 488, 376, 490),
                             (442, 504, 380, 522), (584, 470, 652, 452),
                             (582, 488, 648, 490), (582, 504, 644, 522)]:
        line(d, [(x0, y0), (x1, y1)], 3, fill=(255, 255, 255, 220))


# ---- counter, props, sign ---------------------------------------------------
def draw_counter(img):
    d = ImageDraw.Draw(img)
    # counter top surface
    d.rectangle([0, sc(700), sc(W), sc(748)], fill=WOOD_TOP + (255,))
    d.line([(0, sc(748)), (sc(W), sc(748))], fill=WOOD_LINE + (255,),
           width=sc(4))
    # front face
    d.rectangle([0, sc(748), sc(W), sc(H)], fill=WOOD + (255,))
    for y in (820, 900, 972):
        d.line([(0, sc(y)), (sc(W), sc(y))], fill=WOOD_LINE + (255,),
               width=sc(3))
    for x in (180, 470, 760):
        d.line([(sc(x), sc(748)), (sc(x), sc(H))], fill=WOOD_DARK + (255,),
               width=sc(2))
    # flour dust on the surface
    for (x, y, rx, ry, a) in [(120, 716, 60, 10, 200), (260, 726, 46, 8, 180),
                              (700, 720, 56, 9, 200), (880, 712, 40, 8, 170),
                              (520, 736, 70, 8, 160)]:
        ell(d, (x - rx, y - ry, x + rx, y + ry), fill=FLOUR + (a,))
    # paw prints in flour, trailing from the oven toward the cat
    for i, (x, y, s) in enumerate([(300, 716, 9), (350, 724, 9), (400, 730, 10),
                                  (640, 730, 10), (690, 722, 9), (740, 714, 9)]):
        ell(d, (x - s, y - s // 2, x + s, y + s // 2), fill=FLOUR + (230,))
        for (dx, dy) in [(-s, -s), (0, -s - 2), (s, -s)]:
            ell(d, (x + dx - 3, y + dy - 3, x + dx + 3, y + dy + 3),
                fill=FLOUR + (230,))


def draw_paws_and_pin(img):
    d = ImageDraw.Draw(img)
    # rolling pin lying on the counter in front of the cat, gripped by a paw
    rrect(d, (392, 706, 636, 736), 14, fill=(206, 152, 84),
          outline=OUTLINE + (255,), width=sc(3))
    ell(d, (636, 710, 668, 732), fill=(172, 118, 62, 255),
        outline=OUTLINE + (255,), width=sc(2))
    ell(d, (360, 710, 392, 732), fill=(172, 118, 62, 255),
        outline=OUTLINE + (255,), width=sc(2))
    line(d, [(420, 716), (610, 716)], 2, fill=(140, 92, 44, 255))
    # front paws resting on the counter edge
    for cx in (440, 584):
        ell(d, (cx - 44, 676, cx + 44, 730), fill=FUR + (255,),
            outline=OUTLINE + (255,), width=sc(3))
        for dx in (-18, 0, 18):
            line(d, [(cx + dx, 700), (cx + dx, 724)], 3,
                 fill=FUR_DARK + (255,))
    # a dusting of flour on the paws
    ell(d, (404, 682, 436, 700), fill=FLOUR + (220,))
    ell(d, (588, 684, 616, 700), fill=FLOUR + (220,))


def draw_counter_props(img):
    d = ImageDraw.Draw(img)
    # tray of gingerbread men, left
    rrect(d, (96, 706, 330, 748), 10, fill=(120, 78, 44),
          outline=OUTLINE + (255,), width=sc(3))
    for (x, y) in [(140, 692), (212, 686), (284, 692)]:
        draw_gingerbread_man(d, x, y, 32)
    # mixing bowl, right of the cat
    ell(d, (700, 686, 812, 748), fill=(214, 88, 88, 255),
        outline=OUTLINE + (255,), width=sc(3))
    ell(d, (706, 682, 806, 700), fill=(250, 240, 220, 255))
    ell(d, (716, 672, 796, 692), fill=FLOUR + (255,))
    # wooden spoon in the bowl
    line(d, [(790, 676), (852, 606)], 8, fill=(172, 118, 62, 255))
    ell(d, (842, 588, 872, 620), fill=(172, 118, 62, 255),
        outline=OUTLINE + (255,), width=sc(2))
    # flour sack behind the bowl
    rrect(d, (846, 636, 936, 730), 10, fill=(238, 226, 200),
          outline=OUTLINE + (255,), width=sc(3))
    line(d, [(846, 664), (936, 664)], 3, fill=OUTLINE + (255,))
    text(d, (891, 700), "FLOUR", 22, OUTLINE)
    # candy cane in a jar, far right
    rrect(d, (946, 664, 992, 736), 8, fill=(220, 235, 245, 200),
          outline=OUTLINE + (255,), width=sc(3))
    line(d, [(958, 736), (972, 660)], 8, fill=(198, 52, 52, 255))
    line(d, [(972, 736), (958, 660)], 8, fill=(255, 255, 255, 255))


def draw_sign(img):
    d = ImageDraw.Draw(img)
    # small paper sign taped to the counter front, right side
    rrect(d, (700, 800, 990, 910), 8, fill=(252, 246, 228),
          outline=OUTLINE + (255,), width=sc(3))
    # tape strips
    rrect(d, (810, 792, 880, 812), 4, fill=(255, 240, 170, 220))
    text(d, (845, 830), "BACK IN 5 MINUTES", 22, OUTLINE)
    text(d, (845, 866), "THE CAT IS IN CHARGE", 17, (138, 28, 28))
    # tiny paw print on the sign, clear of the text
    ell(d, (716, 884, 732, 898), fill=OUTLINE + (255,))
    for (x, y) in [(712, 878), (724, 872), (736, 878)]:
        ell(d, (x - 3, y - 4, x + 3, y + 4), fill=OUTLINE + (255,))
    # striped towel draped over the counter edge, left
    poly(d, [(120, 748), (220, 748), (214, 850), (126, 850)],
         fill=(250, 244, 228, 255), outline=OUTLINE + (255,))
    for y in (776, 806, 836):
        d.line([(sc(122), sc(y)), (sc(218), sc(y))], fill=BAUBLE + (255,),
               width=sc(5))


def main():
    img = Image.new("RGBA", (sc(W), sc(H)), (0, 0, 0, 255))
    draw_wall(img)
    draw_window(img)
    draw_garland(img)
    draw_oven(img)
    draw_shelves(img)
    draw_cat(img)
    draw_counter(img)
    draw_paws_and_pin(img)
    draw_counter_props(img)
    draw_sign(img)
    # vignette: gentle warm darkening at the corners
    vig = Image.new("RGBA", img.size, (0, 0, 0, 0))
    vd = ImageDraw.Draw(vig)
    vd.ellipse([sc(-260), sc(-260), sc(1284), sc(1284)],
               outline=(60, 30, 10, 70), width=sc(240))
    img.alpha_composite(vig.filter(ImageFilter.GaussianBlur(sc(120))))
    out = img.convert("RGB").resize((W, H), Image.LANCZOS)
    out.save(OUT, "PNG", optimize=True)
    print("wrote %s (%d bytes)" % (OUT, os.path.getsize(OUT)))


if __name__ == "__main__":
    main()
