# assets/fonts — vendored offline web fonts

Every face is loaded by relative `@font-face` rules at the top of `src/ui/styles.css` (zero CDN /
`fonts.googleapis.com` requests; `server.js` serves `.woff2` as `font/woff2` with `Range` support, and `sw.js` keeps
every face cache-first for offline play). `index.html` preloads the faces the title screen and the first dialogue
need. The `.woff2` files are release assets: never regenerate or overwrite them in place.

| CSS family | File(s) | Source & license | Used for (Phase 7 type order) |
| :--- | :--- | :--- | :--- |
| `FE Engage Sans` | `fe-engage-sans.woff2` (Regular 400, ≈0.8 MB) · `fe-engage-sans-medium.woff2` (Medium 500) · `fe-engage-sans-bold.woff2` (Bold 700) | Glow Sans SC, © 2021 Project Welai, built by Celestial Phineas, SIL OFL 1.1 (`OFL-GlowSans.txt`). Subset and renamed. | Interaction layer `var(--fe-ui)`: top-bar pills, command menu, tabs, attribute names, skill chips, equipment lists, modal bodies. Served for weights 300–450 / 451–620 / 621–900. |
| `FE Engage Num` | `fe-engage-num.woff2` (≈34 KB) | Outfit variable (`wght` 300–800), © 2021 The Outfit Project Authors, SIL OFL 1.1 (`OFL-Outfit.txt`). Subset (Latin + UI symbols) and renamed; `tnum` on. | Numeral layer `var(--fe-ui-num)`: HP, LV, EXP, the stats, forecasts, prices, turns, keycaps and the English sub-labels. |
| `FE WenKai` | `fe-wenkai.woff2` (Regular 400, ≈0.9 MB) · `fe-wenkai-medium.woff2` (Medium 500) | LXGW WenKai, © 2021-2026 LXGW (with the Klee heritage by Fontworks), SIL OFL 1.1 with its Reserved Font Names (`OFL-LXGWWenKai.txt`). Subset and renamed for web delivery. | Narrative layer `var(--fe-narrative)`: the VN dialogue box (Regular, 19px, line-height 1.74), the band and codex notebooks, `.rs-lore`, the epilogue. Served for 300–460 / 461–900. |
| `FE Serif SC` | `fe-serif-sc.woff2` (≈1.4 MB) | Noto Serif SC variable (`wght` 300–800), © Google / Adobe, SIL OFL 1.1 (`OFL-NotoSerifSC.txt`) | Ceremony layer `var(--fe-serif-c)` at 600–700: big modal titles, true names on portrait cards, ring and ultimate names, chapter banners, the verdict; the parchment chronicles. |
| `FE Cinzel` | `fe-cinzel.woff2` (≈28 KB) | Cinzel variable (`wght` 400–900), © The Cinzel Project Authors, SIL OFL 1.1 (`OFL-Cinzel.txt`) | Roman capitals of the ceremony layer `var(--fe-display-c)`: `ENGAGE`, `VICTORY / DEFEAT`, the wordmark. |
| `FE Digits` | `fe-digits.woff2` (≈1 KB) | Original design for this project (`tools/fonts/build_digits.py`), SIL OFL 1.1 | Tabular chunky GBA battle numerals `0-9 + − × % / : . ,` (via `unicode-range`), pixel-exact at 14 / 28 / 42 px. |
| `FE GBA Pixel` | `fe-gba-pixel-sc.woff2` (≈120 KB) | Fusion Pixel 12px Proportional SC by TakWolf, SIL OFL 1.1 (`OFL-FusionPixel.txt`). Subset and **renamed** (`AiGO GBA Pixel SC`) to honour the Reserved Font Name "Fusion Pixel". | The pixel World Map chart labels. Crisp at 12 / 24 / 36 px. |
| `FE Starblade` | `fe-starblade.woff2` (≈6 KB) | Original pure-Python chiseled astral blade vector display & tabular numeral font for this project, SIL OFL 1.1 | Primary Latin display capitals, small-caps & tabular battle numerals across `#title-screen`, `.aigo-hud`, `src/op/`, `src/pv/`, and standalone portals. |
| `FE Starblade SC` | `fe-starblade-sc.woff2` (≈805 KB) | Algorithmic vector sword-blade forge (`0.90 × 1.06` condensed heroic stance + `0.048` forward slant + sharpened convex blade tips) over Noto Serif SC (`OFL-NotoSerifSC.txt`) + `FE Starblade` Latin/Numerals, SIL OFL 1.1 | Primary Simplified Chinese face across `#title-screen`, `.aigo-hud`, `src/op/`, `src/pv/`, and standalone portals (`4,315` glyphs: GB2312 Level-1 + full game text). |
| `FE Starblade JP` | `fe-starblade-jp.woff2` (≈1.05 MB) | Algorithmic vector sword-blade forge over Shippori Mincho B1 Bold (`OFL-ShipporiMincho.txt`, © FONTDASU, SIL OFL 1.1, renamed per RFN) + `FE Starblade` Latin/Numerals | Primary Japanese face for `src/pv/` trilingual trailer & Japanese title/lyrics (`Hiragana + Katakana + 2,965 JIS X 0208 Level-1 Kanji`). |

`OFL-NotoSansSC.txt` and `OFL-Saira.txt` belong to the previous UI pair (Noto Sans SC / Saira SemiCondensed), which
`build_engage_fonts.py` still rebuilds; they are kept with that script.

## Coverage

`FE Serif SC`, the three `FE Engage Sans` files and both `FE WenKai` files are subset to every character found in the repository's
`.js / .mjs / .html / .css / .md` sources (plus `assets/i18n/{en,ja}.json`), **all 6,763 GB2312 Level-1 + Level-2 hanzi**, **all 8,105 General Standard Chinese Characters (`通用规范汉字表` 2013 / `kTGHZ2013`)**, and every previously shipped glyph (`8,699` CJK / `9,500–9,508` total per face). `FE GBA Pixel` (`fe-gba-pixel-sc.woff2`) carries every glyph upstream Fusion Pixel 12px `zh_hans` contains in that inventory (`8,570` CJK / `9,219` total; falls back to `FE Serif SC` for the remaining 292 ultra-rare/Ext-A glyphs).

## Which face where (the Phase 7 type order)

1. **Ceremony** — `FE Serif SC` + `FE Cinzel` at 600–700 (never 900): titles, true names, banners, the verdict.
2. **Interaction** — `FE Engage Sans`: everything pressed or scanned; buttons, tabs and list names at 500–600,
   card titles and selected pills at most 700, descriptions 400.
3. **Narrative** — `FE WenKai` at 400–500, a size up, line-height 1.68–1.78: dialogue, notebooks, endings.
4. **Numerals** — `FE Engage Num` with tabular figures at 600–700; English sub-labels at 9.5–11px, 0.08–0.14em.

Suite #74 in `tests/verify_fe_mechanics.mjs` checks the files, their licences, the coverage and these rules.

## Rebuilding (optional, dev-time only — the game itself has zero build step)

When new story text introduces a rare hanzi outside that set, re-run the subsetter:

```bash
python3 -m venv /tmp/fontvenv && /tmp/fontvenv/bin/pip install fonttools brotli
# download NotoSerifSC[wght].ttf, Cinzel[wght].ttf (google/fonts) and the
# @fontsource/fusion-pixel-12px-proportional-sc package into <dl>, then:
/tmp/fontvenv/bin/python -I tools/fonts/build_fonts.py . <dl> assets/fonts
/tmp/fontvenv/bin/python -I tools/fonts/build_digits.py assets/fonts/fe-digits.woff2
```

The two modern UI faces are rebuilt with the script beside them (subset first, then the variation axes are limited):

```bash
# download ofl/notosanssc/NotoSansSC[wght].ttf and ofl/saira/Saira[wdth,wght].ttf from github.com/google/fonts into <dl>
# (saved as notosanssc__NotoSansSC[wght].ttf / saira__Saira[wdth,wght].ttf), then:
/tmp/fontvenv/bin/python -I assets/fonts/build_engage_fonts.py . <dl> assets/fonts
```
