#!/usr/bin/env python3
"""Build the modern tactical-UI faces for 《AiGO!!!!! × Ai Mujica · 异界圣火 Engage》 (dev-time only; the game itself
has zero build step and simply loads the committed .woff2 files).

Usage:
  python3 -m venv /tmp/fontvenv && /tmp/fontvenv/bin/pip install fonttools brotli
  # download into <dl> from github.com/google/fonts (SIL OFL 1.1):
  #   ofl/notosanssc/NotoSansSC[wght].ttf      ofl/saira/Saira[wdth,wght].ttf
  /tmp/fontvenv/bin/python -I assets/fonts/build_engage_fonts.py . <dl> assets/fonts

Outputs (woff2):
  fe-engage-sans.woff2  Noto Sans SC variable, wght axis limited to 300-900, subset to every character the repo's
                        .js / .mjs / .html / .css / .md sources use + the 3,755 GB2312 level-1 hanzi (same inventory as
                        tools/fonts/build_fonts.py), renamed family 'FE Engage Sans'.
  fe-engage-num.woff2   Saira variable pinned to its SemiCondensed width (wdth 87.5), wght 300-900, Latin + UI
                        symbols, tabular figures kept ('tnum'), renamed family 'FE Engage Num'.
"""
import pathlib
import sys

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

repo = pathlib.Path(sys.argv[1])
dl = pathlib.Path(sys.argv[2])
out = pathlib.Path(sys.argv[3])
out.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------- character inventory (as build_fonts.py)
chars = set()
for p in repo.rglob('*'):
    if not p.is_file() or '.git' in p.parts or 'vendor' in p.parts:
        continue
    if p.suffix not in ('.js', '.mjs', '.html', '.css', '.md'):
        continue
    chars.update(p.read_text(encoding='utf-8', errors='ignore'))
gb_l1 = set()
for hi in range(0xB0, 0xD8):
    for lo in range(0xA1, 0xFF):
        try:
            gb_l1.add(bytes([hi, lo]).decode('gb2312'))
        except UnicodeDecodeError:
            pass
cps = set()
for c in chars | gb_l1:
    o = ord(c)
    if o < 0x20 or 0xD800 <= o <= 0xDFFF or o in (0xFE0E, 0xFE0F) or o >= 0x1F000:
        continue
    cps.add(o)
cps.update(range(0x20, 0x7F))
cps.update(range(0xA0, 0x100))
cps.update(range(0x2010, 0x2030))
cps.update(range(0x3000, 0x3020))
cps.update(range(0xFF01, 0xFF5F))
UI_SYMBOLS = [0x2190, 0x2191, 0x2192, 0x2193, 0x2212, 0x00D7, 0x00B7, 0x2026, 0x25C6, 0x25C7, 0x25B6, 0x25C0,
              0x25B2, 0x25BC, 0x2605, 0x2606, 0x221E, 0x2715, 0x2716, 0x2726]
cps.update(UI_SYMBOLS)


def rename(font, family):
    names = font['name']
    for rec in list(names.names):
        if rec.nameID in (1, 4, 16, 21):
            rec.string = family
        elif rec.nameID == 6:
            rec.string = family.replace(' ', '')
        elif rec.nameID in (2, 17, 22):
            rec.string = 'Regular'
        elif rec.nameID == 3:
            rec.string = f'{family}; aigo-subset'


def build(src, dst, family, limits, codepoints, features):
    # subset first, then limit / pin the variation axes (instancing first leaves gvar without entries for glyphs whose
    # deltas vanished, which the subsetter cannot handle)
    font = TTFont(src)
    opts = subset.Options()
    opts.flavor = 'woff2'
    opts.layout_features = features
    opts.name_IDs = ['*']
    opts.name_languages = ['*']
    opts.notdef_outline = True
    opts.glyph_names = False
    opts.hinting = False
    sub = subset.Subsetter(options=opts)
    sub.populate(unicodes=codepoints)
    sub.subset(font)
    font = instancer.instantiateVariableFont(font, limits)
    rename(font, family)
    font.flavor = 'woff2'
    font.save(dst)
    cmap = font.getBestCmap()
    print(f'{dst.name}: {dst.stat().st_size // 1024} KB, {len(cmap)} code points')
    return cmap


sans_cmap = build(dl / 'notosanssc__NotoSansSC[wght].ttf', out / 'fe-engage-sans.woff2', 'FE Engage Sans',
                  {'wght': (300, 900)}, cps,
                  ['ccmp', 'locl', 'kern', 'liga', 'palt', 'vert', 'vrt2', 'fwid', 'hwid'])
missing = sorted(o for o in cps if 0x3400 <= o <= 0x9FFF and o not in sans_cmap)
print(f'  hanzi missing from the sans: {len(missing)}', ''.join(chr(o) for o in missing[:40]))

latin = set(range(0x20, 0x7F)) | set(range(0xA0, 0x100)) | set(range(0x2010, 0x2030)) | set(UI_SYMBOLS)
build(dl / 'saira__Saira[wdth,wght].ttf', out / 'fe-engage-num.woff2', 'FE Engage Num',
      {'wdth': 87.5, 'wght': (300, 900)}, latin,
      ['ccmp', 'kern', 'liga', 'tnum', 'lnum', 'case', 'zero', 'locl'])
