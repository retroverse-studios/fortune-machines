# The Fortune Machines

An arcade of fortune tellers for the Atari 2600, at **https://fortune.retroverse.studio/**. This is its front page. Each machine is a project of its own.

| Machine | What it does | |
| --- | --- | --- |
| [NUMERON](https://github.com/retroverse-studios/numeron-2600) | Numbers from a birthday and a name | [Play](https://numeron-2600.retroverse.studio/) |
| [ASTRON](https://github.com/retroverse-studios/astron-2600) | The sky on the day you were born | [Play](https://astron-2600.retroverse.studio/) |
| [ARCANON](https://github.com/retroverse-studios/arcanon-2600) | Tarot cards | [Play](https://arcanon-2600.retroverse.studio/) |
| [HEXON](https://github.com/retroverse-studios/hexon-2600) | The I Ching, with three coins | [Throw the coins](https://hexon-2600.retroverse.studio/) |
| [ESPERON](https://github.com/retroverse-studios/esperon-2600) | Lenormand cards, and a dice game | [Take a card](https://esperon-2600.retroverse.studio/) |
| [RUNON](https://github.com/retroverse-studios/runon-2600) | Runes, three from a bag | [Shake the bag](https://runon-2600.retroverse.studio/) |
| [SABLON](https://github.com/retroverse-studios/sablon-2600) | Geomancy, marks in the sand | [Poke the sand](https://sablon-2600.retroverse.studio/) |
| [BIORON](https://github.com/retroverse-studios/bioron-2600) | Biorhythms | [Drop a coin](https://bioron-2600.retroverse.studio/) |
| [BESTION](https://github.com/retroverse-studios/bestion-2600) | Your Chinese horoscope | [Coming soon](https://bestion-2600.retroverse.studio/) |

They are for fun. There is no scientific evidence that any of this tells anybody anything, and none of the machines predicts the future. Mistakes may remain. If you find one, please [tell us](https://github.com/retroverse-studios/fortune-machines/issues).

All nine have a bigger version for the web as well: [NUMERON](https://numeron.retroverse.studio/), [ASTRON](https://astron.retroverse.studio/), [ARCANON](https://arcanon.retroverse.studio/), [HEXON](https://hexon.retroverse.studio/), [ESPERON](https://esperon.retroverse.studio/), [SABLON](https://sablon.retroverse.studio/), [BIORON](https://bioron.retroverse.studio/), [RUNON](https://runon.retroverse.studio/) and [BESTION](https://bestion.retroverse.studio/).

## Working on the page

`site/` is the page, with nothing to build and nothing loaded from anywhere else. `python3 tools/page.py` writes `site/index.html` from the list of machines at its top. To take a sheet off for good, give the machine `ready=True` and run it again. `python3 tools/soon.py` writes the pages of the unfinished ones, into their folders beside this one. The BESTION cartridge is the only one now. `tools/paint.py` made the paintings and `tools/cut.py` cuts them.

The [journal](JOURNAL.md) tells how it was made.

## Who made this, and how

The Fortune Machines are made with the help of generative AI models, under the direction of Michael Borck. [`AI-USE.md`](AI-USE.md) says which parts, and how the work is checked.

## Licence

MIT. See [`LICENSE`](LICENSE). The fonts in `site/fonts/` are Limelight, by Eben Sorkin, and Alegreya Sans, by Juan Pablo del Peral, both under the SIL Open Font License.
