"""Refresh the public profile art in a separate worktree."""

from datetime import datetime
from zoneinfo import ZoneInfo
import re, sys, shutil
from pathlib import Path
from urllib.request import Request, urlopen
from random import Random
from math import sin, cos, pi
from PIL import Image, ImageDraw


def field(levels, f):
    t = 2 * pi * f / 32
    im = Image.new("RGB", (400, 96), "#a6cf67")
    d = ImageDraw.Draw(im)
    r = Random(75).randint

    def b(x, y, w, h, c):
        d.rectangle((x, y, x + w - 1, y + h - 1), "#" + c)

    def e(x, y, w, h, c):
        d.ellipse((x - w, y - h, x + w, y + h), "#" + c)

    ink = "482e42"
    for i in range(1000):
        x, y = r(0, 399), r(0, 95)
        b(x, y, r(1, 4), 1, ["77ab4f", "d5e976", "93bf52"][i % 3])
    for y in [7, 85]:
        for j in [0, 5]:
            b(0, y + j, 400, 4, "794537")
            b(0, y + j, 400, 2, "ffbe65")
        for x in range(3, 400, 16):
            b(x, y - 4, 5, 15, ink)
            b(x + 1, y - 3, 3, 12, "bf7546")
            b(x, y - 4, 5, 2, "ffdf8d")
    for i, v in enumerate(levels):
        x = 15 + (i % 14) * 23
        y = 36 + (i // 14) * 29
        for dy, c in [(3, "799840"), (1, "813e33"), (-1, "c16d3c")]:
            d.rounded_rectangle(
                (x - 11, y - 9 + dy, x + 10, y + 11 + dy), 3, fill="#" + c
            )
        for j in range(17):
            b(x + r(-9, 7), y + r(-8, 8), 2, 1, ["a75637", "e2904c"][j % 2])
        e(x, y + 4, 6, 2, "87402f")
        if not v:
            b(x - 2, y, 4, 3, "583330")
            b(x - 1, y, 2, 1, "ffdb88")
            continue
        a = int(1.7 * sin(t + i * 0.3))
        b(x - 1, y - 2 - v, 2, 7 + v, "365932")
        for j in (-1, 1):
            e(x + j * 4, y, 4, 3, "375432")
            e(x + j * 4, y - 1, 3, 2, "79b82e")
            b(x + j * 5 - 1, y - 3, 3, 1, "d4f262")
        if v > 1:
            e(x + a, y - 6, 5, 5, ink)
            e(x + a, y - 7, 5, 5, ["", "", "fff4c0", "fc7143", "f94453"][v])
            e(x + a, y - 7, 2, 2, "feb831")
            if v >= 3:
                b(x + a - 2, y - 10, 3, 1, "fff8cc")
                b(x + a - 2, y - 13, 5, 2, "49732c")
            if v == 4:
                for j in (-1, 1):
                    e(x + 6 * j, y + 2, 3, 3, "ff5336")
                    b(x + 6 * j - 1, y, 2, 1, "ffcb60")
    # Windmill
    e(364, 77, 29, 5, "769740")
    d.polygon([(344, 78), (350, 39), (377, 39), (383, 78)], fill="#854335")
    d.polygon([(347, 76), (352, 41), (375, 41), (380, 76)], fill="#ffdc9d")
    for x in (353, 369):
        b(x, 54, 6, 9, ink)
        b(x + 1, 55, 4, 6, "ff9b29")
    b(360, 65, 8, 12, ink)
    b(362, 67, 4, 10, "b26337")
    for y in range(23):
        b(364 - y, 18 + y, 1 + y * 2, 4, ink)
        b(364 - y, 18 + y, 1 + y * 2, 2, "cd4431" if y % 4 else "ff8951")
    for j in range(4):
        a = t / 4 + j * pi / 2

        def pt(u, v):
            return (
                round(364 + u * cos(a) - v * sin(a)),
                round(38 + u * sin(a) + v * cos(a)),
            )

        d.polygon(
            [pt(6, 0), pt(29, 0), pt(29, 7), pt(10, 5)],
            fill="#fff1bf",
            outline="#723c35",
        )
        for u in range(10, 29, 5):
            d.line([pt(u, 0), pt(u, 5)], "#ce945e")
        d.line([pt(0, 0), pt(30, 0)], "#6a3430", 2)
    e(364, 38, 4, 4, ink)
    e(364, 38, 2, 2, "ffb348")
    for i in range(4):
        x = int(55 + 80 * i + 15 * cos(t + i))
        y = int(16 + 8 * sin(t + i * 2))
        e(x, y, 3, 2, "ffae2b")
        b(x, y - 1, 2, 4, ink)
        b(x + 2, y - 1, 2, 3, ink)
        b(x - 2, y - 3, 4, 1 + f % 3, "fff9dc")
    return im.resize((1200, 288), Image.Resampling.NEAREST)


def update(out):
    hour = datetime.now(ZoneInfo("Asia/Singapore")).hour
    phase = (
        "dawn"
        if 6 <= hour < 9
        else "day"
        if 9 <= hour < 17
        else "dusk"
        if 17 <= hour < 20
        else "night"
    )
    print(phase)
    shutil.copyfile(Path(__file__).with_name(phase + ".gif"), out / "valley.gif")
    request = Request(
        "https://github.com/users/jity16/contributions",
        headers={"User-Agent": "PersianCat-Valley"},
    )
    with urlopen(request, timeout=25) as response:
        html = response.read().decode()
    days = dict(re.findall(r'data-date="([0-9-]+)"[^>]*data-level="([0-4])"', html))
    if len(days) < 28:
        raise ValueError("Incomplete public contribution calendar")
    dates = sorted(days)[-28:]
    levels = [int(days[date]) for date in dates]
    print(dates[0], dates[-1], levels)
    frames = [field(levels, i) for i in range(32)]
    frames[0].save(
        out / "garden.gif",
        save_all=True,
        append_images=frames[1:],
        duration=120,
        loop=0,
        optimize=True,
    )


if __name__ == "__main__":
    update(Path(sys.argv[1]))
