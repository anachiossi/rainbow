<h1 align="center">🌈 rainbow 🎨</h1>

<p align="center">
  <b>Terminal colours by name instead of by number.</b><br>
  <i>She comes in colors everywhere.</i> 🌈
</p>

<p align="center">
  <img alt="Python 3.10+" src="https://img.shields.io/badge/python-3.10%2B-ffd43b?logo=python&logoColor=white">
  <img alt="no dependencies" src="https://img.shields.io/badge/dependencies-zero-8a2be2">
  <img alt="256 colours named" src="https://img.shields.io/badge/colours%20named-256%2F256-ff4500">
  <img alt="MIT licence" src="https://img.shields.io/badge/licence-MIT-2e8b57">
</p>

<p align="center">
  <img src="docs/ribbons.svg" alt="every colour of the palette, sorted into ribbons" width="100%">
</p>

> 🔴🟠🟡🟢🔵🟣 Feeling blue about `\033[38;5;196m`? rainbow names all 256
> terminal colours, from `tangerine` and `turquoise` to `lavender` and `emerald`.
> A *hue*-ge improvement. 😉

<p align="center">
  <img src="docs/wave.svg" alt="the words she comes in colors everywhere, each letter on a different colour, in a rainbow wave" width="90%">
</p>

## 📦 Install

```bash
pip install git+https://github.com/anachiossi/rainbow
```

## 🚀 Use

```python
from rainbow import ink, paper, write, name, nearest

write("mint condition", ink="lampblack", paper="mint")  # the text, coloured
ink("tangerine")                # '38;5;208'  code for the text colour
paper("lavender")               # '48;5;140'  code for the background
name(nearest(255, 136, 0))      # 'tangerine' closest colour to any RGB
```

A number works wherever a name does: `ink(208)` is `ink("tangerine")`.
Spelling is forgiving (`"Dusty Rose"`, `gray`), and a typo is an error with a hint:

<p align="center">
  <img src="docs/demo.svg" alt="write, nearest and a friendly typo message in a terminal" width="80%">
</p>

## 🔍 Pick a colour by eye

```bash
python3 -m rainbow
```

<p align="center">
  <img src="docs/palette.svg" alt="the start of python3 -m rainbow: colour stripes with their names and numbers" width="70%">
</p>

Five ribbons (vivid, dusty, pale, tinted greys, greys), each running red to
magenta. The 16 basic colours come last: your terminal theme decides how they
look, so `nearest()` never returns them.

Or see all 240 named colours at once, each tile wearing its own name:

<p align="center">
  <img src="docs/swatches.svg" alt="all 240 named colours as labelled tiles, grouped into vivid, dusty, pale, tinted greys and greys" width="100%">
</p>

## 🧪 Tests

```bash
python3 -m unittest discover -s tests -t .
```

## 📜 Licence

[MIT](LICENSE) © 2026 anachiossi. Go paint the town *vermilion*. 🎉
