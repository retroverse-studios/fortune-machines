# How AI was used

The Fortune Machines' front page is made with the help of generative AI models. This page says what they did, what I did, and how the work is checked. Each machine has an `AI-USE.md` of its own.

## What generative AI models did

- **The page.** Suggested a dark arcade with the unfinished machines under dust sheets, and wrote the words, the HTML, the styles and the script.
- **The paintings.** An image model painted every machine and every sheet, from descriptions that a language model wrote. They are in `tools/paint.py`. The three waves on BIORON's screen are drawn by a program, because the image model never managed three. The twelve animals on BESTION's wheel are drawn by a program too, because it painted two tigers and a horse with no head.
- **The pages of the unfinished machines.** Wrote them too, with one program, `tools/soon.py`.
- **The trailer.** Wrote the script and the narration, and made the coin painting, the music and the voice. The gameplay in it is recorded from the cartridges, played by a program. It was made with [Trailerwright](https://trailerwright.retroverse.studio/making-trailers.html).
- **The tools and documents.** Wrote everything in `tools/`, the README, the journal and this page.

## What I did

I asked for the first three machines, chose what would follow them, and agreed to the names. I said when the sheets should come off HEXON, ESPERON, SABLON and BESTION. I asked for one place where the Atari 2600 ones can be found together, and said that everything is to be free. I asked for BESTION, chose its name, and asked for its two pages. I asked for the trailer, read its script before it was made, and watched it before it went on the page.

I have followed the Atari 2600 scene for years and I am not an expert on this machine. The people who worked out how to program it are.

## What AI did not make

The fonts are Limelight, by Eben Sorkin, and Alegreya Sans, by Juan Pablo del Peral. Penny arcades and their mechanical fortune tellers are more than a hundred years old. The cartridges stand on the work of many people in the 2600 scene, and each machine's own page names them.

## How the work is checked

- I play each of the machines in Stella, in the browser, and from a Harmony cartridge on a real Atari 2600, early in the build and again when it is finished. I plan to try them on an UnoCart and a Wi-Fi cartridge too.
- I check the work by using it. I do not review the code line by line; the automated checks below do that job.
- The page was opened by a program at the sizes of a phone, a tablet and two computer screens. It lifted every sheet, dropped a coin many times, followed every link, and looked for errors and for anything wider than the screen.

Mistakes may remain. If you find one, please [open an issue](https://github.com/retroverse-studios/fortune-machines/issues) or send a pull request.

## The project history

Commits that a model helped with carry a `Co-Authored-By` line. So far that is all of them.
