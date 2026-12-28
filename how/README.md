# How it works, on every machine

Down on the title opens one page: WHAT YOU DO in yellow, WHAT IT DOES in blue, WHAT IT IS FOR in green. Down again draws a QR code that opens the machine's manual on a phone. NUMERON, ASTRON, ARCANON, HEXON and ESPERON have it.

To give it to a new machine, copy `src/how.inc`, `tools/how.py` and `tests/test_how.py` from [esperon-2600](https://github.com/retroverse-studios/esperon-2600) unchanged, and write its words in `words/how.txt`. It needs:

- a slice of its own, and a room, `ROOM_HOW`
- `HOW_BACK`, the room that shows the title. If the title's own slice does not start it, use the room that does
- `tools/qr.py`, with the machine's address in `SITE`, and a manual at `manual.html` there
- a title that says DOWN: HOW IT WORKS

## The colours of the words

One rule on every machine. It is in `tools/ink.py`, the same file in each repo, and `tests/test_ink.py` checks it on the screen.

| Colour | What it is for |
| --- | --- |
| White, `$0E` | Telling you something: a question, a name, an answer |
| Yellow, `$1C` | Something to do with the stick or fire, choices between < and > too |
| Grey, `$08` | The other lines of a list. The one you are on is yellow |
| Any other | The reading. Each part has a colour of its own, and none of them is yellow, except on ASTRON, where the twelve signs go right round the rainbow |

Copy both files to a new machine unchanged. The test wants the names of its lists.
