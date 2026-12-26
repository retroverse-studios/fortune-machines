# The Fortune Machines

An arcade of fortune tellers for the Atari 2600, at **https://fortune.retroverse.studio/**. This is its front page. Each machine is a project of its own.

| Machine | What it does | |
| --- | --- | --- |
| [NUMERON](https://github.com/retroverse-studios/numeron-2600) | Numbers from a birthday and a name | [Play](https://numeron-2600.retroverse.studio/) |
| [ASTRON](https://github.com/retroverse-studios/astron-2600) | The sky on the day you were born | [Play](https://astron-2600.retroverse.studio/) |
| [ARCANON](https://github.com/retroverse-studios/arcanon-2600) | Tarot cards | [Play](https://arcanon-2600.retroverse.studio/) |
| [HEXON](https://github.com/retroverse-studios/hexon-2600) | The I Ching, with three coins | Begun |
| [ESPERON](https://github.com/retroverse-studios/esperon-2600) | Lenormand cards | A brief |
| [RUNON](https://github.com/retroverse-studios/runon-2600) | Runes | A brief |
| [SABLON](https://github.com/retroverse-studios/sablon-2600) | Geomancy, marks in the sand | A brief |
| [BIORON](https://github.com/retroverse-studios/bioron-2600) | Biorhythms | A brief |

They are for fun. There is no scientific evidence that any of this tells anybody anything, and none of the machines predicts the future.

NUMERON, ASTRON and ARCANON each have a bigger version for the web as well: [NUMERON](https://numeron.retroverse.studio/), [ASTRON](https://astron.retroverse.studio/) and [ARCANON](https://arcanon.retroverse.studio/).

## Working on the page

`site/` is the page, with nothing to build and nothing loaded from anywhere else. `python3 tools/page.py` writes `site/index.html` from the list of machines at its top. To take a sheet off for good, give the machine `ready=True` and run it again. `tools/paint.py` made the paintings and `tools/cut.py` cuts them.

The [journal](JOURNAL.md) tells how it was made.

## Who made this, and how

The Fortune Machines are made with the help of generative AI models, under the direction of Michael Borck. [`AI-USE.md`](AI-USE.md) says which parts, and how the work is checked.

## Licence

MIT. See [`LICENSE`](LICENSE). The fonts in `site/fonts/` are Limelight, by Eben Sorkin, and Alegreya Sans, by Juan Pablo del Peral, both under the SIL Open Font License.
