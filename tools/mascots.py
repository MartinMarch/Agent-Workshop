"""Builds mascots/*.svg from the 16x16 pixel maps below.

Each map is 16 rows of 16 characters; "." is transparent and every other
character is a colour from that mascot's palette. Edit a map, run
`python tools/mascots.py`, and the SVG is regenerated.
"""
from pathlib import Path

MASCOTS = {
    # Code explorer: a small green monster holding a magnifying glass.
    "code-explorer": {
        "palette": {"g": "#6fd08c", "d": "#3e9a5c", "k": "#13261a", "w": "#f4fff6",
                    "m": "#8a6a3a", "l": "#bfe9ff", "o": "#3a3f4a"},
        "map": [
            "................",
            "...g......g.....",
            "...gg....gg.....",
            "..gggggggggg....",
            "..gwkggggwkg....",
            "..gkkggggkkg....",
            "..gggggggggg..oo",
            "..gggddddggg.oll",
            "..gggggggggg.oll",
            "..gggggggggg..oo",
            "...gggggggg..m..",
            "...gg....gg.m...",
            "...gg....ggm....",
            "...dd....dd.....",
            "................",
            "................",
        ],
    },
    # Diff reviewer: a little person with round glasses and a teal jumper.
    "diff-reviewer": {
        "palette": {"h": "#3b2a22", "s": "#f2c9a0", "k": "#1b1b24", "g": "#d9dde8",
                    "t": "#2fb3a6", "d": "#1f7f76", "p": "#2c3550"},
        "map": [
            "................",
            ".....hhhhhh.....",
            "....hhhhhhhh....",
            "....hssssssh....",
            "....gkgssgkg....",
            "....ggg..ggg....",
            "....ssssssss....",
            ".....ssddss.....",
            "......ssss......",
            "....tttttttt....",
            "...tttttttttt...",
            "...stttttttts...",
            "....tttttttt....",
            "....pp....pp....",
            "....kk....kk....",
            "................",
        ],
    },
    # Implementer: a steel robot with an orange wrench (it hands work to Codex).
    "implementer": {
        "palette": {"r": "#9fb3c8", "d": "#6b7f96", "k": "#141a24", "c": "#5cc8ff",
                    "a": "#ff9f43", "y": "#ffd23f"},
        "map": [
            ".......y........",
            ".......d........",
            "....rrrrrrrr....",
            "....rddddddr....",
            "....rdcddcdr....",
            "....rddddddr....",
            "....rrkkkkrr....",
            "......dddd......",
            "...rrrrrrrrrr...",
            "..rrrddddddrrra.",
            "..rr.rrrrrr.raa.",
            "..rr.rrrrrr..a..",
            ".....rr..rr.....",
            ".....dd..dd.....",
            "....ddd..ddd....",
            "................",
        ],
    },
    # Homelab SRE: a blue monster in a yellow hard hat with a head lamp.
    "sre-homelab": {
        "palette": {"y": "#ffcf4a", "o": "#e0a91f", "w": "#fffbe6", "b": "#5b7fa6",
                    "d": "#3d5a7c", "k": "#0f1724"},
        "map": [
            "................",
            ".....yyyyyy.....",
            "....yyyywyyy....",
            "...ooyyyyyyoo...",
            "...bbbbbbbbbb...",
            "...bwkbbbbwkb...",
            "...bkkbbbbkkb...",
            "...bbbbbbbbbb...",
            "...bbbkkkkbbb...",
            "...bbbbbbbbbb...",
            "..bbbbbbbbbbbb..",
            "..bb.bbbbbb.bb..",
            ".....bb..bb.....",
            ".....dd..dd.....",
            "................",
            "................",
        ],
    },
    # Designer: a little person with a red beret and a paint palette.
    "designer": {
        "palette": {"r": "#e0525a", "R": "#b93a42", "h": "#1f1a2e", "s": "#f5cfa8",
                    "k": "#1b1b24", "m": "#a371f7", "p": "#f1e6d2", "1": "#ff8f70",
                    "2": "#5cc8ff", "3": "#6fd08c"},
        "map": [
            "................",
            "....rrrrrrr.....",
            "...rrrrrrrrrR...",
            "....hhhhhhh.....",
            "....hssssssh....",
            "....skssskss....",
            "....ssssssss....",
            ".....ssRRss.....",
            "......ssss......",
            "....mmmmmmmm....",
            "...mmmmmmmmmmpp.",
            "...smmmmmmmmp12.",
            "....mmmmmmmmp3p.",
            "....hh....hh....",
            "....kk....kk....",
            "................",
        ],
    },
    # Web builder: an orange monster with a hard-hat visor and a trowel (builds pages via Codex).
    "web-builder": {
        "palette": {"o": "#ff9f43", "d": "#d9762a", "k": "#1a1208", "w": "#fff4e6",
                    "v": "#5cc8ff", "t": "#c9ced8", "h": "#6b4a2a"},
        "map": [
            "................",
            "................",
            "....oooooooo....",
            "...oooooooooo...",
            "...ovvvvvvvvo...",
            "...ovwkvvwkvo...",
            "...oooooooooo...",
            "...oooookoooo...",
            "...oooooooooo...",
            "..oooooooooooo..",
            "..oo.oooooo.oo.t",
            "..dd.oooooo.ddtt",
            ".....oo..oo...h.",
            ".....dd..dd..h..",
            "................",
            "................",
        ],
    },
    # Web auditor: a little person with a clipboard and a green check (a11y, speed, SEO).
    "web-auditor": {
        "palette": {"h": "#2b2b3a", "s": "#f2c9a0", "k": "#1b1b24", "j": "#4b6cb7",
                    "c": "#e9e2cf", "g": "#3fb96b", "p": "#2c3550"},
        "map": [
            "................",
            ".....hhhhhh.....",
            "....hhhhhhhh....",
            "....hssssssh....",
            "....sksssks.....",
            "....ssssssss....",
            ".....ssssss.....",
            "......ssss......",
            "....jjjjjjjj....",
            "...jjjjjjjccccc.",
            "...sjjjjjjjcgcc.",
            "....jjjjjjjccgc.",
            "....jjjjjjjcccc.",
            "....pp....pp....",
            "....kk....kk....",
            "................",
        ],
    },
    # Copywriter: a pink monster with a big pencil behind its ear.
    "copywriter": {
        "palette": {"p": "#ff8fc7", "d": "#d9649f", "k": "#2a0f1d", "w": "#fff0f7",
                    "y": "#ffd23f", "e": "#f2c9a0", "g": "#3a3f4a"},
        "map": [
            "..........g.....",
            ".........yg.....",
            "........yy......",
            "....pppyyppp....",
            "...pppyppppp....",
            "...pwkpppwkp....",
            "...pkkpppkkp....",
            "...pppppppppp...",
            "...ppkkkkkkpp...",
            "...pppppppppp...",
            "..pppppppppppp..",
            "..pp.pppppp.pp..",
            ".....pp..pp.....",
            ".....dd..dd.....",
            "................",
            "................",
        ],
    },
    # Team badge for "web-design": a browser window with the team's colours.
    "team-web-design": {
        "palette": {"f": "#2a3150", "b": "#3b4470", "r": "#ff6b6b", "y": "#ffd23f",
                    "g": "#6fd08c", "c": "#5cc8ff", "m": "#a371f7", "w": "#eef2ff"},
        "map": [
            "................",
            ".ffffffffffffff.",
            ".frfyfgffffffff.",
            ".ffffffffffffff.",
            ".fbbbbbbbbbbbbf.",
            ".fbccccccbwwwbf.",
            ".fbccccccbwwwbf.",
            ".fbccccccbbbbbf.",
            ".fbbbbbbbbmmmbf.",
            ".fbwwwwwwbmmmbf.",
            ".fbbbbbbbbbbbbf.",
            ".fbwwwwbwwwwwbf.",
            ".fbbbbbbbbbbbbf.",
            ".ffffffffffffff.",
            "................",
            "................",
        ],
    },
}


def svg(spec: dict) -> str:
    rows = spec["map"]
    assert len(rows) == 16 and all(len(r) == 16 for r in rows), "maps are 16x16"
    rects = []
    for y, row in enumerate(rows):
        x = 0
        while x < 16:
            ch = row[x]
            if ch == ".":
                x += 1
                continue
            run = 1
            while x + run < 16 and row[x + run] == ch:
                run += 1
            rects.append(f'<rect x="{x}" y="{y}" width="{run}" height="1" fill="{spec["palette"][ch]}"/>')
            x += run
    body = "".join(rects)
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16" '
        f'shape-rendering="crispEdges">{body}</svg>\n'
    )


if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "mascots"
    out.mkdir(exist_ok=True)
    for name, spec in MASCOTS.items():
        (out / f"{name}.svg").write_text(svg(spec), encoding="utf-8")
        print("wrote", name)
