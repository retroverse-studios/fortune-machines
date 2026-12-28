# How it works, on every machine

Down on the title opens one page: WHAT YOU DO in yellow, WHAT IT DOES in blue, WHAT IT IS FOR in green. Down again draws a QR code that opens the machine's manual on a phone. NUMERON, ASTRON, ARCANON, HEXON and ESPERON have it.

To give it to a new machine, copy `src/how.inc`, `tools/how.py` and `tests/test_how.py` from [esperon-2600](https://github.com/retroverse-studios/esperon-2600) unchanged, and write its words in `words/how.txt`. It needs:

- a slice of its own, and a room, `ROOM_HOW`
- `HOW_BACK`, the room that shows the title. If the title's own slice does not start it, use the room that does
- `tools/qr.py`, with the machine's address in `SITE`, and a manual at `manual.html` there
- a title that says DOWN: HOW IT WORKS
