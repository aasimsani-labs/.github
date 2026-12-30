"""Render this page's tagline GIF with the generator from the aasimsani/aasimsani profile repo.

Usage:
  PYTHONPATH=../../aasimsani/scripts uv run --no-project --with pillow python tagline.py tagline.gif
"""

import sys

import tagline_gif

tagline_gif.LINES = [
    "Claude Code plugins 🤖",
    "Pottery tools to 3D print 🏺",
    "Git worktrees made simple 🌿",
    "Machine learning and manga 📚",
    "Open source by Aasim Sani 🚀",
]
tagline_gif.SPRITES |= {
    "🤖": [
        ".....AA.....",
        ".....oo.....",
        "..oooooooo..",
        ".oQWWWWWWQo.",
        ".oWooooooWo.",
        "ooWoTooToWoo",
        "oQWoTooToWQo",
        ".oWooooooWo.",
        ".oWWWWWWWWo.",
        ".owwRRRRwwo.",
        "..oooooooo..",
        "...oWWWWo...",
        "..oQQQQQQo..",
        "..oooooooo..",
    ],
    "🏺": [
        "....oooo....",
        "...oBNNBo...",
        "....oBBo....",
        "...oBNBBo...",
        "..oBNBBBBo..",
        ".oBNBBBBBBo.",
        ".oTtTtTtTto.",
        ".otTtTtTtTo.",
        ".oBNBBBBBBo.",
        ".oBNBBBBBBo.",
        "..oBBBBBBo..",
        "...oBBBBo...",
        "...oooooo...",
        "............",
    ],
    "🌿": [
        "..oo........",
        ".oAAo...oo..",
        ".oAAo..oTTo.",
        "..WW...oTTo.",
        "..WW....WW..",
        "..WW...WWW..",
        "..WW..WWW...",
        "..WWWWWW....",
        "..WWWW......",
        "..WW........",
        "..WW........",
        ".oAAo.......",
        ".oAAo.......",
        "..oo........",
    ],
}

if __name__ == "__main__":
    tagline_gif.main(sys.argv[1])
