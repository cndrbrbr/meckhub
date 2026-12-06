#!/usr/bin/env python3
"""MeckMinecraft icon matching teenbanner.py: robot head with pink gaming headset."""
import sys
OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
HEAD = [
    "................................",
    "...............aa...............",
    "...............RR...............",
    "......hhhhhhhhhhhhhhhhhhhh......",
    ".....hHHHHHHHHHHHHHHHHHHHHh.....",
    ".....hHkkkkkkkkkkkkkkkkkkHh.....",
    ".....hHkMMMMMMMMMMMMMMMMkHh.....",
    "...hhhhkMLLLLLLLLLLLLLLMkhhhh...",
    "..hPPPhkMLvvvvvvvvvvvvLMkhPPPh..",
    "..hPppPkMLvEEEvvvvEEEvLMkPppPh..",
    "..hPppPkMLvEWEvvvvEWEvLMkPppPh..",
    "..hPppPkMLvEEEvvvvEEEvLMkPppPh..",
    "..hPppPkMLvvvvvvvvvvvvLMkPppPh..",
    "..hPPPhkMLLLLgggggLLLLLMkhPPPh..",
    "...hhhhkMMMMMMMMMMMMMMMMkhhhh...",
    "....hh.kkkkkkkkkkkkkkkkkk.......",
    "....hh..........................",
    "....hhhhhhhhhh..................",
    ".........hhhhhG.................",
    ".........kkkkkkkkkkkkkkkk.......",
    "........kPPPPPPPPPPPPPPPPk......",
    "........kPPwPPPPPPPPPPyPPk......",
    "........kPwwwPPPPPPPPgPrPk......",
    "........kPPwPPPPPPPPPPbPPk......",
    "........kPPPPPkkkkkkPPPPPk......",
    ".........kkkkk......kkkkk.......",
]
PAL = {"h": "#0b0e14", "H": "#ff3df0", "P": "#ff3df0", "p": "#ff9af6", "k": "#0b0e14",
       "M": "#8a96a8", "L": "#b8c3d3", "v": "#0e2a30", "E": "#3fd8e8", "W": "#e8fdff",
       "g": "#5d6878", "a": "#ff5a6a", "R": "#c9c2b6", "G": "#a3ff3d",
       "w": "#eef0ff", "y": "#ffd24a", "r": "#ff5a6a", "b": "#3fd8e8"}
PAL["P"] = "#ff3df0"
# gamepad body uses a dark colour, override inside the pad rows
rects = []
for j, row in enumerate(HEAD):
    for i, ch in enumerate(row):
        if ch == '.':
            continue
        col = PAL[ch]
        if j >= 19 and ch == "P":
            col = "#2a2d3a"
        rects.append(f'<rect x="{4 + i}" y="{7 + j}" width="1" height="1" fill="{col}"/>')
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" width="256" height="256" shape-rendering="crispEdges">
<title>MeckMinecraft</title>
<defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a0533"/><stop offset="1" stop-color="#3d0b55"/></linearGradient>
<linearGradient id="bd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#a3ff3d"/><stop offset=".5" stop-color="#3fd8e8"/><stop offset="1" stop-color="#ff3df0"/></linearGradient></defs>
<rect x="0" y="0" width="40" height="40" rx="7" fill="url(#bg)" shape-rendering="geometricPrecision"/>
<g opacity=".55">{"".join(f'<rect x="2" y="{30 + k * 2 + k}" width="36" height="{.6 + k * .3:.1f}" fill="#ff3df0"/>' for k in range(3))}</g>
{chr(10).join(rects)}
<rect x="0.75" y="0.75" width="38.5" height="38.5" rx="6.4" fill="none" stroke="url(#bd)" stroke-width="1.5" shape-rendering="geometricPrecision"/>
</svg>
'''
open(f"{OUT}/meckminecraft-icon.svg", "w").write(svg)
print("ok")
