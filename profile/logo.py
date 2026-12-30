"""Draw the organization's avatar: the wanderer from aasimsani.net, holding up a lab flask.

Usage:
  uv run --no-project --with pillow python logo.py logo.png
"""

import math
import sys

from PIL import Image, ImageColor

N, SCALE = 32, 16
SKY_TOP, SKY_BOT = (11, 15, 36), (62, 32, 84)
MOON, MOON_SHADE, RIDGE = "#f2dca0", "#e0b878", "#1a1533"
# Copied from src/scripts/companion/sprites.ts in the website repo, in its "Normal human" colors.
WANDERER_PAL = {"0": "#05060e", "1": "#3a749b", "2": "#192146", "3": "#a91f54", "4": "#df5e63", "5": "#080916", "o": "#080a16", "c": "#2e3f74", "C": "#5070b8", "d": "#18203f", "f": "#06070f", "e": "#ffe08a", "s": "#d4364f", "b": "#1e1418"}
WANDERER = [
    "........0000000.........",
    "......001cccCC00........",
    ".....01ccccccCCC0.......",
    ".....01c1ccc1CCCCoo.....",
    ".....o1ccccccCCCCCo.....",
    "....01ccccccc1CCCCCo....",
    "....o1cccccffffffffo....",
    "....o1ccccfffffffffo....",
    "....o1ccccffeeffeeeo....",
    "....o1ccccffeeffeeeo....",
    "....o1ccccfffffffffo....",
    "....o1ccccfffffffffo....",
    "....o34444444444443o....",
    "...ooo4ssssssssss3ooo...",
    "...odd1111111111CCCCo...",
    "..oddd1cccccccccCCCCCo..",
    "..oddd1cccccccccCCCCCo..",
    "..odddd1ccccccccCCCCCo..",
    "..odddd1ccccccccCCCCCo..",
    "..odddddc2222222cCCCCo..",
    "..odddddc22222222CCCCo..",
    ".odddddddc2222222cCCCo..",
    ".odddddddc22222222CCCo..",
    "odddddddddc2222222cCooo.",
]
SCARF_TAIL = [
    "..oooo",
    "oo4sss",
    "4sss33",
    "s33ooo",
    "3oo...",
]
ARM = [
    "...offo.",
    "..oCffCo",
    ".oCCCCo.",
    "oCCCCo..",
    "CCCCo...",
    "CCCo....",
]
FLASK_PAL = {"W": "#ece4d4", "w": "#bdb4cc", "q": "#2b2850", "T": "#5fd8c6", "t": "#2f8f84", "l": "#b9f5ea",
             "A": "#ff9a3c", "Y": "#ffe08a"}
FLASK = [
    "....Y.....",
    "..A.......",
    ".....Y....",
    "..WWWWWw..",
    "...Wqqw...",
    "...Wqqw...",
    "..Wqqqqw..",
    "..Wllllw..",
    ".WTTYTTTw.",
    ".WTTTTTtw.",
    "WTTTTATTtw",
    "Wttttttttw",
    ".WWWWWWww.",
]


def main(out):
    img = Image.new("RGB", (N, N))
    for y in range(N):
        sky = tuple(round(a + (b - a) * y / (N - 1)) for a, b in zip(SKY_TOP, SKY_BOT))
        for x in range(N):
            img.putpixel((x, y), sky)
    for x, y in ((2, 3), (27, 2), (29, 5), (24, 5)):
        img.putpixel((x, y), ImageColor.getrgb("#6a6396"))
    for y in range(N):
        for x in range(N):
            if math.dist((x, y), (11, 11.5)) < 10.6:
                img.putpixel((x, y), ImageColor.getrgb(MOON if math.dist((x, y), (9.5, 10)) < 10.4 else MOON_SHADE))
            if y > 22 + min(abs(x - 3), abs(x - 27) + 1) * 0.8:
                img.putpixel((x, y), ImageColor.getrgb(RIDGE))

    def draw(sprite, pal, ox, oy):
        for y, row in enumerate(sprite, oy):
            for x, c in enumerate(row, ox):
                if c != "." and 0 <= x < N and 0 <= y < N:
                    img.putpixel((x, y), ImageColor.getrgb(pal[c]))

    draw(SCARF_TAIL, WANDERER_PAL, 0, 19)
    draw(WANDERER, WANDERER_PAL, 0, 8)
    draw(ARM, WANDERER_PAL, 20, 20)
    # A dark outline keeps the glass readable where it crosses the moon.
    glass = ["." * 10] * 3 + FLASK[3:]
    for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        draw(glass, dict.fromkeys(FLASK_PAL, WANDERER_PAL["o"]), 21 + dx, 7 + dy)
    draw(FLASK, FLASK_PAL, 21, 7)
    img.resize((N * SCALE, N * SCALE), Image.NEAREST).save(out)


if __name__ == "__main__":
    main(sys.argv[1])
