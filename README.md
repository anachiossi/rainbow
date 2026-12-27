<h1 align="center">🌈 rainbow 🎨</h1>

<p align="center">
  <b>Terminal colours by name instead of by number.</b><br>
  <i>Because nobody ever said "paint it 196" with a straight face.</i> 🖌️
</p>

<p align="center">
  <img alt="Python 3.10+" src="https://img.shields.io/badge/python-3.10%2B-ffd43b?logo=python&logoColor=white">
  <img alt="no dependencies" src="https://img.shields.io/badge/dependencies-zero-8a2be2">
  <img alt="256 colours named" src="https://img.shields.io/badge/colours%20named-256%2F256-ff4500">
  <img alt="typed" src="https://img.shields.io/badge/typing-typed-00b3b3">
  <img alt="MIT licence" src="https://img.shields.io/badge/licence-MIT-2e8b57">
</p>

<p align="center">
  <img src="docs/ribbons.svg" alt="every colour of the palette, sorted into ribbons" width="100%">
</p>

> 🔴🟠🟡🟢🔵🟣 **Tired of feeling blue about ANSI codes?** Stop seeing red over
> `\033[38;5;196m`. rainbow gives all 256 terminal colours a real pigment
> name — `vermilion`, `gamboge`, `ultramarine`, `tyrian` — so your code reads
> like a painter's palette instead of a phone number. It's a *hue*-ge
> improvement. 😉

```python
from rainbow import write

print(write("careful", ink="vermilion"))   # 🟥 that's it. that's the library.
```

<p align="center">
  <img src="docs/demo.svg" alt="write, nearest and a friendly typo message in a terminal" width="80%">
</p>

✨ **What's in the box**

- 🎨 **256 names**, every one a real pigment, paint or dye — earths, minerals, plant lakes.
- 🧭 **`nearest(r, g, b)`** finds the closest palette colour to any RGB you throw at it.
- 🙅 **Typos are caught, not swallowed**: `ink("vermilon")` suggests `vermilion`.
- 🪶 **Zero dependencies**, pure Python, fully typed.
- 🖼️ **`python3 -m rainbow`** prints the whole palette as ribbons so you can shop by eye.

---

## 🖍️ Ink and paper

A terminal writes every character with two colours: the **ink** the
symbol is drawn in, and the **paper** behind it. Both are asked for by
number, 0 to 255, and nobody remembers which number is which. This
gives all 256 of them a name.

## 📦 Install once, use everywhere

```bash
pip install git+https://github.com/anachiossi/rainbow    # inside any venv
# or, from a clone you want to tinker with:
pip install -e ./rainbow
```

## 🚀 Use

```python
from rainbow import ink, paper, write

ink("vermilion")    # '38;5;196'   the code that writes in that colour
paper("blackberry") # '48;5;53'    the code that puts it behind
write("careful", ink="vermilion", paper="soot")   # the text, wrapped
```

A number works anywhere a name does, so `ink(196)` is `ink("vermilion")`.

## 🔍 Finding a colour

```bash
python3 -m rainbow        # every colour as a rainbow, with its name
```

<p align="center">
  <img src="docs/palette.svg" alt="the start of python3 -m rainbow: colour stripes with their names and numbers" width="70%">
</p>

It prints four ribbons, one for each kind of colour the palette holds,
and each one walked so that every colour sits beside the one most like
it:

| Ribbon | Colours | What is in it |
|---|---|---|
| **saturated** | 90 | a hue at full strength, dark ones included — `(0, 0, 135)` is a deep navy, not a dusty one |
| **muted** | 54 | a hue with grey stirred through it |
| **clear** | 42 | a hue with white stirred through it: the pastels |
| **tinted** | 24 | tinted greys — `(175, 135, 135)` is not a red, it is a warm grey |
| **grey** | 30 | no hue left at all, near-black to near-white |

Everything is decided from the three parts a colour is mixed from: the
strongest, the weakest, and the gap between them. No gap is a grey. A
gap too small against the colour's own strength is a tinted grey. A
gap wide enough that most of the strongest part is missing from the
weakest is saturated. Plenty of light left in the weakest part — white
in the mix — is clear. What remains is muted.

Keeping the tinted greys apart matters more than it sounds: they are
the colours that make a ribbon of real colours look muddled, because
at a glance they read as grey and only afterwards as a hue.

Within a ribbon the colours run through the spectrum — red, orange,
yellow, green, turquoise, blue, violet, magenta — and colours of the
same hue go dark to light. Sorting by hue only reads well because the
kinds are separated first: within one kind the colours at a given hue
differ by little else, so the list fades instead of jumping, which is
exactly what a single sort over the whole palette cannot do.

The sixteen the terminal owns come last, on their own: **those are
whatever the person's terminal theme says they are**, so `red` may not
be red on someone else's screen, and they cannot honestly be placed
among the rest. Everything from 16 up is fixed. That is also why
`nearest()` never returns one of them.

```python
from rainbow import name, nearest

name(196)               # 'vermilion'
name(nearest(255, 136, 0))   # 'tangerine' — the closest the palette has
```

Every colour is named after the pigment, paint or dye it is — the
earths, the minerals, the plant lakes, and the plain words painters
have always used:

| Family | Names |
|---|---|
| reds | `vermilion` `scarlet` `oxblood` `carmine` `madder` `garnet` `terracotta` `russet` `dustyrose` |
| oranges | `minium` `sienna` `umber` `rust` `apricot` `buff` `adobe` `sandstone` `linen` |
| yellows | `gamboge` `cadmium` `ochre` `orpiment` `amber` `saffron` `khaki` `straw` `parchment` |
| greens | `malachite` `viridian` `terreverte` `sapgreen` `hooker` `celadon` `olivine` `laurel` |
| blues | `ultramarine` `cobalt` `cerulean` `lapis` `prussian` `indanthrone` `smalt` `delft` `chambray` |
| violets | `dioxazine` `amethyst` `heliotrope` `mauve` `byzantium` `lavender` `crocus` |
| magentas | `mauveine` `quinacridone` `tyrian` `purpurin` `mulberry` `plum` `heather` |
| greys | `lampblack` `graphite` `flint` `anthracite` `oyster` `alabaster` `titanium` `zinc` |

The sixteen a terminal has always had keep their old names — `black`,
`red`, `lime`, `silver` — since those are the ones everybody already
says.

Nothing is invented at run time: the names are written down, one list
per family, in the order the family is sorted in. That is the only
thing keeping them in step with the colours, so the tests check that
all 256 are named and that no two names collide — a hand-written list
gets one wrong sooner or later.

A wrong name is an error, not a silent default, and the message
suggests the nearest names:

```python
>>> ink("vermilon")
UnknownColour: no colour called 'vermilon', did you mean vermilion?
```

Spelling is forgiving otherwise: `"Vermilion"`, `"dusty rose"`,
`"dusty_rose"` and `"dustyrose"` all find their colour, and `gray`
finds `grey`.

## 🔢 What the codes mean

`"38;5;220"` is what goes inside the escape sequence `\033[…m`:

- **38** colour the symbol, **48** colour what is behind it
- **5** pick from the 256-colour palette, by number
- **220** that number

The palette is three ranges: **0–15** the terminal's own sixteen (which
the person using it can change, so they may not look the same on
another screen), **16–231** a 6×6×6 cube of red, green and blue mixed
from six levels each, and **232–255** a grey ramp of twenty-four steps.

## 🧪 Tests

```bash
python3 -m unittest discover -s tests -t .
```

They check that all 256 colours are named and that no two names collide. ✅

## 📜 Licence

[MIT](LICENSE) © 2026 anachiossi — free to use, change and share. Go paint the town *vermilion*. 🎉
