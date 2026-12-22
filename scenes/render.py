from PIL import Image, ImageDraw
from random import Random
from math import *


def paint(f, phase):
    night = phase == "night"
    t = f * pi / 24
    im = Image.new("RGB", (400, 144))
    d = ImageDraw.Draw(im)
    R = Random(153)
    r = R.randint
    pick = R.choice

    def box(x, y, w, h, c):
        d.rectangle((x, y, x + w - 1, y + h - 1), "#" + c)

    def oval(x, y, w, h, c):
        d.ellipse((x - w, y - h, x + w, y + h), "#" + c)

    def line(a, c, w=1):
        d.line(a, "#" + c, w)

    def poly(a, c):
        d.polygon(a, "#" + c)

    ink = "392342"
    dark = "242041"
    sun = "fff3af"
    sky = {
        "dawn": "8073bc b184c2 e5a3bb ffb594 ffc893 ffdd9f ffecae fff3bc ffe196 ffd58e",
        "day": "378cca 409bd6 52a9e0 60b6e5 72c0ea 80cfee 99dcf4 aeeafa c3ecf7 ffeecd",
        "night": "101132 14153b 191d48 202659 252e65 303973 38447e 49538e 555a97 605e99",
    }.get(phase)
    for y, c in enumerate(
        sky.split()
        if sky
        else [
            "49478a",
            "575399",
            "695ca5",
            "8166ae",
            "9671b2",
            "b87bab",
            "d986a1",
            "f69a91",
            "ffb080",
            "ffd58e",
        ]
    ):
        box(0, y * 8, 400, 9, c)
    for i in range(77):
        x, y = r(0, 399), r(0, 46)
        a = sin(t * 2 + i)
        if phase == "day":
            continue
        box(x, y, 1, 1, "b7ade1" if a < 0 else sun)
        if a > 0.8 and i % 3 == 0:
            box(x - 1, y, 3, 1, sun)
            box(x, y - 1, 1, 3, sun)
    oval(235, 27, 14, 14, "faafa2")
    oval(235, 27, 13, 13, sun)
    if night:
        oval(240, 22, 12, 12, "191d48")
    cloud, edge = {
        "day": ("f1ffff", "cbebfa"),
        "night": ("41467b", "51558a"),
        "dawn": ("fff4c7", "ffdb99"),
    }.get(phase, ("f4a1a0", "ffca9f"))
    for i in range(22):
        x, y = r(-15, 410) + int(3 * sin(t)), r(34, 73)
        for j in range(6):
            w = r(4, 18)
            h = r(1, 5)
            xx = x + r(-24, 24)
            box(xx, y - h, w, h, cloud)
            box(xx, y, w, 1, edge)
    for k, c in enumerate(
        {
            "night": ["38366c", "2d2b5a", "212146"],
            "day": ["8bb6cc", "6696aa", "46768c"],
            "dawn": ["d48f91", "a5738e", "746488"],
        }.get(phase, ["a46592", "785888", "4a4573"])
    ):
        y = 70 + k * 9
        for x in range(400):
            yy = int(y + sin(x / 19 + k * 7) * 8 + cos(x / 8 + k) * 4 + r(-1, 1))
            box(x, yy, 1, 105 - yy, c)
            if x % 3 == 0:
                line((x, yy, x, yy - r(0, 6)), c)

    def pine(x, y, h, a, b):
        box(x - 1, y - h, 3, h, ink)
        for j in range(6):
            yy = y - h + j * h // 8
            w = int(h * (0.055 + j * 0.03))
            poly(
                [
                    (x, yy),
                    (x + w, yy + h // 4),
                    (x, yy + h // 4 - 2),
                    (x - w, yy + h // 4),
                ],
                a,
            )
            for m in range(w):
                if r(0, 2):
                    box(x - m, yy + int(m * h / 4 / w), 2, r(1, 4), b)

    for x in range(0, 402, 7):
        pine(x, 102, r(12, 31), "34436a", "526083")
    box(
        0,
        98,
        400,
        46,
        {"night": "273765", "day": "37acbe", "dawn": "9d98c2"}.get(phase, "5583a2"),
    )
    for i in range(390):
        x, y = r(0, 400), r(98, 143)
        box(
            x + int(3 * cos(t + i)),
            y,
            r(1, 12),
            1,
            pick(["7ec1be", "686da1", "9fbec9"])
            if abs(x - 230) > r(2, 21)
            else pick([sun, "ffb08a"]),
        )

    def bank(x, y, w):
        oval(x, y, w, 16, ink)
        oval(x, y - 4, w, 16, "935453")
        oval(x, y - 7, w, 15, "486243")
        oval(x, y - 9, w, 14, "749445")
        for i in range(w * 2):
            xx = r(-w, w)
            yy = int((1 - (xx / w) ** 2) ** 0.5 * 12)
            box(
                x + xx,
                y - 10 + r(-yy, yy),
                r(1, 5),
                1,
                pick(["aab64d", "c9cb64", "557238"]),
            )

    bank(360, 120, 107)
    bank(50, 121, 142)
    for x in [2, 18, 160, 181, 365, 399, 380, 271]:
        pine(x, 110, r(43, 88), "233654", "34615e")

    # Orchard trees
    def tree(x, y, h):
        box(x - 4, y - h, 9, h, ink)
        box(x - 2, y - h, 4, h, "975046")
        for i in range(30):
            xx = x + r(-15, 15)
            yy = y - h + r(-10, 11)
            for off, c in [(0, ink), (-2, "8c3c43"), (-5, "d55a38"), (-7, "f38638")]:
                oval(xx, yy + off, 9, 8, c)
            for j in range(7):
                box(xx + r(-6, 5), yy - r(8, 13), 3, 2, "ffbd4d")

    tree(390, 109, 52)
    tree(8, 111, 58)
    # chimney, cedar siding and glowing windows
    for i in range(6):
        a = (i + f / 8) % 6
        oval(
            int(332 - 3 * a + sin(t + a) * 3),
            int(39 - 6 * a),
            int(2 + a * 0.65),
            int(2 + a * 0.43),
            "c890b0" if a > 3 else "ffd5bd",
        )
    box(327, 34, 10, 37, ink)
    box(329, 35, 6, 33, "ad5556")
    box(325, 33, 14, 4, ink)
    box(326, 34, 12, 2, "e79467")
    box(276, 69, 80, 41, ink)
    for y in range(72, 107, 4):
        box(278, y, 76, 3, "c16a41")
        box(278, y, 76, 1, "ee994f")
    for x in [278, 315, 351]:
        box(x, 69, 3, 39, "6e3840")

    def roof(x, y, w, h):
        for i in range(h):
            n = int(i * 0.82)
            box(x - n - 2, y + i, w + n * 2 + 4, 5, ink)
            box(
                x - n,
                y + i,
                w + n * 2,
                2,
                ["ffaf58", "ee6937", "cd4933", "ac3841", "872e40"][i % 5],
            )
            for k in range(x - n + 2, x + w + n, 7):
                box(k, y + i, 1, 1, "ff8941")

    roof(296, 44, 40, 33)
    poly([(268, 80), (294, 49), (320, 80)], ink)
    poly([(272, 80), (294, 54), (316, 80)], "f5a452")
    for y in range(60, 81, 4):
        box(294 - (y - 55) * 0.8, y, int((y - 55) * 1.6), 1, "b45938")
    for m in [-1, 1]:
        line((294, 48, 294 + 28 * m, 81), ink, 5)
        line((294, 47, 294 + 28 * m, 80), "ffae53", 2)

    def window(x, y, w, h):
        box(x - 2, y - 2, w + 4, h + 5, ink)
        box(x, y, w, h, "ff9e2c")
        box(x + 1, y + 1, w - 2, h - 3, sun if f % 19 > 1 else "ffe490")
        box(x + w // 2, y, 1, h, "97402d")
        box(x, y + h // 2, w, 1, "97402d")
        box(x - 2, y + h + 1, w + 4, 1, "ffaf52")

    window(290, 66, 9, 9)
    window(325, 83, 18, 13)
    box(286, 83, 16, 26, ink)
    box(288, 85, 12, 22, "924532")
    window(290, 86, 8, 8)
    box(297, 100, 2, 2, sun)
    for i in range(3):
        box(282 - 2 * i, 108 + i * 3, 24 + i * 4, 3, ink)
        box(282 - 2 * i, 108 + i * 3, 24 + i * 4, 1, "ffad66")
    for x in [0, 118, 346]:
        for y in [104, 109]:
            box(x, y, 60, 3, ink)
            box(x, y, 60, 1, "ffb764")
        for i in range(5):
            box(x + i * 14, 100, 5, 16, ink)
            box(x + i * 14 + 1, 101, 3, 13, "cf7942")
            box(x + i * 14, 100, 5, 2, "ffd87a")
    # dock and cat
    for i in range(7):
        x = 167 + 7 * i
        box(x, 115, 7, 14, ink)
        box(x, 115, 6, 12, "b56b45")
        box(x, 115, 6, 2, "ffbf72")
        box(x + 2, 120, 1, 6, "864044")
    box(209, 127, 4, 9, ink)
    a = int(sin(t) * 3)
    for w, c in [(6, ink), (4, "fff4d1")]:
        line([(199, 119), (207, 121), (212, 119 + a), (214, 115 + a)], c, w)
    oval(197, 115, 8, 8, ink)
    oval(197, 115, 7, 7, "fff1d4")
    for c, o in [(ink, 0), ("ffffea", 1)]:
        poly(
            [
                (187 + o, 107),
                (187 + o, 94 + 2 * o),
                (193, 98 + o),
                (201, 98 + o),
                (206 - o, 94 + 2 * o),
                (207 - o, 107),
                (203, 111 - o),
                (191, 111 - o),
            ],
            c,
        )
    box(191, 110, 13, 3, "d43734")
    box(187, 112, 6, 2, "fa5735")
    for x in (192, 202):
        box(x, 103, 2, 1 if f in (14, 15) else 3, ink)
    box(196, 106, 2, 1, "ec8279")
    for x in (190, 202):
        box(x, 106, 3, 1, "ffb8a3")
    # flowers
    for i in range(240):
        x, y = r(0, 400), r(118, 151)
        if 157 < x < 302:
            continue
        h = r(4, 13)
        line((x, y, x, y - h), "243f40", 2)
        box(x - 2, y - h + 3, 3, 2, "a9bb41")
        if i % 3 == 0:
            c = pick(["ff7762", "ffc945", "f9e4ba", "ee8797"])
            oval(x, y - h, 3, 2, c)
            oval(x, y - h, 2, 3, c)
            box(x - 1, y - h - 1, 3, 3, "af562f")
    if night:
        shadow = im.point(
            [int(v * 0.51) for v in range(256)]
            + [int(v * 0.60) for v in range(256)]
            + [min(255, int(v * 0.85) + 24) for v in range(256)]
        )
        for area in [(0, 80, 400, 144), (262, 30, 400, 80), (0, 24, 42, 80)]:
            im.paste(shadow.crop(area), area)
        window(290, 66, 9, 9)
        window(325, 83, 18, 13)
        window(290, 86, 8, 8)
        for i in range(18):
            box(
                229 + (i * 17) % 13,
                99 + i * 2,
                1 + int(3 + 3 * sin(t + i)),
                1,
                "dce8ff",
            )
    # wooden sign
    for x in [46, 153]:
        box(x, 58, 10, 54, ink)
        box(x + 2, 58, 6, 52, "9c4c30")
        box(x + 2, 58, 2, 52, "f69f4d")
    for x, y, w, h, c in [
        (19, 25, 171, 67, ink),
        (21, 27, 167, 62, "994429"),
        (22, 27, 165, 59, "ffca69"),
        (24, 29, 161, 56, "b85c32"),
        (26, 31, 157, 52, ink),
    ]:
        d.rounded_rectangle((x, y, x + w, y + h), radius=4, fill="#" + c)
    for j in range(4):
        box(28, 33 + j * 12, 154, 12, "874032")
        box(28, 33 + j * 12, 154, 1, "b35c35")
        for i in range(23):
            box(r(29, 171), r(35, 43) + j * 12, r(2, 10), 1, pick(["9d4b31", "733530"]))
    for x in (29, 180):
        for y in (34, 79):
            oval(x, y, 2, 2, ink)
            box(x - 1, y - 1, 2, 2, "ffde85")
    glyph = dict(
        I="f22222f",
        C="7888887",
        T="f222222",
        D="e99999e",
        U="9999996",
        A="699f999",
        N="9ddbb99",
        Y="9996622",
        L="888888f",
        E="f88e88f",
        V="9999966",
        O="6999996",
        P="e99e888",
        R="e99ea99",
        B="e99e99e",
        S="788611e",
    )

    def label(s, y, z, c):
        for dx, dy, col in [
            (0, 2, ink),
            (0, 1, ink),
            (1, 0, ink),
            (-1, 0, ink),
            (0, -1, ink),
            (0, 0, c),
        ]:
            x = 105 - (len(s) * 5 - 1) * z // 2
            for ch in s:
                for j, b in enumerate(glyph.get(ch, "")):
                    for k in range(4):
                        if int(b, 16) & (8 >> k):
                            box(
                                x + k * z + dx,
                                y + j * z + dy,
                                z,
                                z,
                                col if dy or dx or j < 5 else "ffcb64",
                            )
                x += 5 * z

    label("PERSIANCAT", 35, 3, "fff4b8")
    label("VALLEY", 60, 3, "fff5cc")
    for x in (50, 159):
        box(x - 1, 65, 3, 11, "ffae30")
        box(x - 5, 69, 11, 3, "ffae30")
        box(x - 2, 68, 5, 5, sun)
    for i in range(22):
        x = r(3, 397)
        y = r(78, 140)
        if 15 < x < 190 and y < 95:
            continue
        if sin(i + t * 2) > 0.15:
            box(x + int(3 * cos(i + t)), y + int(3 * sin(t + i)), 2, 2, "fff695")
    return im.resize((1200, 432), Image.Resampling.NEAREST)


if __name__ == "__main__":
    for phase in ("dawn", "day", "dusk", "night"):
        frames = [paint(i, phase) for i in range(48)]
        frames[0].save(
            "scenes/" + phase + ".gif",
            save_all=True,
            append_images=frames[1:],
            duration=100,
            loop=0,
            optimize=True,
        )
