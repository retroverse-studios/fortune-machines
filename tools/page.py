"""Writes site/index.html from the list of machines below.

    python3 tools/page.py

To switch a machine on: give it `ready=True`, its page and its sentence, and run this.
"""
import html, os

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GH = "https://github.com/retroverse-studios/"
# name, what it is about, what you do, ready, sheet, the big one, what is real
M = [
    dict(id="numeron", about="Numbers", line="Drop a coin and enter a birthday or a name. A tin fortune teller adds you up, one digit at a time.", ready=True, big=True,
         real="The sums. You can check them on paper."),
    dict(id="astron", about="The sky", line="Enter a birth date, and see where the Sun, the Moon and eight planets were that day.", ready=True, big=True,
         real="The places of the Sun, the Moon and the planets, checked for every day of 200 years."),
    dict(id="arcanon", about="Tarot cards", line="Think of a question, hold the button while the cards shuffle, and turn some over.", ready=True, big=True,
         real="The shuffle. Every card is as likely as any other."),
    dict(id="hexon", about="The I Ching", line="Throw three coins, six times. Each throw makes a line, and six lines make one of 64 figures.", ready=True, big=True,
         real="The coins, which are fair."),
    dict(id="esperon", about="Lenormand cards", line="Shuffle thirty-six plain pictures and read the ones around yours, in pairs. They began as a board game with dice, and you can play that too.", ready=True, big=True,
         real="The shuffle and the dice, which are fair. So is the board game."),
    dict(id="runon", about="Runes", line="Ask it something, shake the bag and draw three stones: how it is, the snag, and something to try. There are three bags, one for each old row of runes.", ready=True, big=True,
         real="The letters. People wrote with them for over a thousand years."),
    dict(id="sablon", about="Geomancy", line="Ask it a yes or no question and tap marks in the sand, without counting. Odd and even do the rest.", ready=True, big=True,
         real="The sums, which are only odd and even."),
    dict(id="bioron", about="Biorhythms", line="Enter a birthday, and a very sure computer prints three waves for your body, your feelings and your mind.", ready=True, big=True,
         real="The sums. The idea has been tested many times, and it does not work."),
    dict(id="bestion", about="Chinese horoscope", line="Enter a birthday and turn a wheel of Chinese years. Twelve animals go by, and it stops at yours.", ready=True, big=True,
         real="The dates. Each New Year from 1900 to 2099 was worked out from the Sun and the Moon."),
]


def machine(m):
    n, up = m["id"], m["id"].upper()
    if m.get("ready"):
        pics = f'<img src="img/{n}.webp" width="520" height="1090" alt="">'
        act = f'<a class="go" href="https://{n}-2600.retroverse.studio/">Play {up}</a>'
        if m.get("big"):
            act += f'<a href="https://{n}.retroverse.studio/">The big web version</a>'
    else:
        pics = (f'<img class="under" src="img/{n}.webp" width="520" height="1090" alt="" loading="lazy">'
                f'<img class="sheet" src="img/sheet-{m["sheet"]}.webp" width="520" height="1090" alt="" loading="lazy">')
        act = f'<button type="button" aria-expanded="false" aria-controls="about-{n}">Lift the sheet</button>'
    about = f'<p>{html.escape(m["line"])}</p>'
    if not m.get("ready"):
        about = f'<div class="hidden" id="about-{n}" hidden>{about}<p><a href="https://{n}-2600.retroverse.studio/">{m.get("go", "See its page")}</a></p></div>'
        if m.get("big"):
            act += f'<a href="https://{n}.retroverse.studio/">The big web version</a>'
    return f'''      <li class="machine{' ready' if m.get('ready') else ''}" id="{n}">
        <div class="stand">{pics}</div>
        <h2>{up}</h2>
        <p class="about">{html.escape(m["about"])}</p>
        {about}
        <p class="act">{act}</p>
      </li>'''


ready = [m for m in M if m.get("ready")]
COUNT = "no one two three four five six seven eight nine".split()
off = len(M) - len(ready)
SHEETED = (", and that is all of them" if not off else ", and one more is under its sheet, still being made" if off == 1
           else ", and the others are still under their sheets")
PAGE = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The Fortune Machines: an arcade for the Atari 2600</title>
<meta name="description" content="Fortune tellers for the Atari 2600: numbers, stars, tarot cards, coins, runes, marks in the sand and a Chinese horoscope. Play them in your browser. For fun: none of them predicts anything.">
<meta property="og:title" content="The Fortune Machines">
<meta property="og:description" content="A penny arcade of fortune tellers for the Atari 2600. Play them in your browser.">
<meta property="og:type" content="website">
<meta property="og:url" content="https://fortune.retroverse.studio/">
<meta property="og:image" content="https://fortune.retroverse.studio/img/card.jpg">
<link rel="icon" href="icon.svg" type="image/svg+xml">
<link rel="stylesheet" href="style.css">
<link rel="stylesheet" href="trailer/player.css">
<script src="trailer/player.js" defer></script>
<script src="https://2600.retroverse.studio/bar.js" defer></script>
</head>
<body>
<header data-trailer-stage>
  <h1>The Fortune Machines</h1>
  <div>
    <p>An arcade of fortune tellers for the Atari 2600, and you can play them here in your browser. {COUNT[len(ready)].capitalize()} are switched on{SHEETED}.</p>
    <p class="act"><button class="go" type="button" id="coin">Drop a coin and let it choose</button>
<!-- trailer --><a class="go plain" data-poster="trailer/fortune-machines.jpg" data-trailer data-captions="trailer/fortune-machines.vtt" href="trailer/fortune-machines.mp4" aria-label="Watch the Fortune Machines trailer, 54 seconds">Watch the trailer <span class="rv-time">0:54</span></a><!-- /trailer --></p>
    <p id="chose" role="status"></p>
  </div>
</header>
<main>
  <div class="aisle" id="aisle" tabindex="0" role="group" aria-label="The machines">
    <ul>
{chr(10).join(machine(m) for m in M)}
    </ul>
  </div>
  <section class="real">
    <h2>What is real in each</h2>
    <p>They are for fun. There is no scientific evidence that any of this tells you anything, and none of the machines predicts the future. Something in each of them is real, though.</p>
    <dl>
{chr(10).join(f'      <div><dt>{m["id"].upper()}</dt><dd>{html.escape(m["real"])}</dd></div>' for m in M)}
    </dl>
  </section>
  <section class="how">
    <div>
      <h2>Take it home</h2>
      <p>Each machine is a cartridge for a console from 1977. The files are free: play them here, in the Stella emulator, or from a flash cartridge on a real Atari. Each has a manual, and a box and a label to print.</p>
      <p>When a reading ends, the Atari draws a code for your phone to read. The page it opens can print the reading, or keep it in your own browser. Nothing is sent to us.</p>
    </div>
    <div>
      <h2>Who made them</h2>
      <p>The Fortune Machines are Michael Borck’s idea, made with the help of generative AI models, the paintings here included. <a href="{GH}fortune-machines/blob/main/AI-USE.md">How it was made</a> says which parts. The people who worked out how to program the Atari 2600 are the experts, and every machine stands on what they found.</p>
      <p>Everything is free and <a href="{GH}">the code is open</a>. More games are at <a href="https://2600.retroverse.studio/">RetroVerse 2600</a>, from <a href="https://retroverse.studio/">RetroVerse Studios</a>. They are not made or endorsed by Atari. Mistakes may remain. If you find one, please <a href="{GH}fortune-machines/issues">tell us</a>.</p>
    </div>
  </section>
</main>
<script src="arcade.js"></script>
</body>
</html>
'''
if __name__ == "__main__":
    open(os.path.join(HERE, "site", "index.html"), "w").write(PAGE)
    print(len(ready), "on,", len(M) - len(ready), "under sheets")
