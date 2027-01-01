"""Writes the page of each machine that is still being made, into the repo beside this one.

    python3 tools/soon.py

It fills ../bestion-2600/site and so on, and for a machine whose bigger version has a folder too, that one's site/
with a page under the same sheet. Every page stands by itself: the pictures,
fonts and styles are copied in. When a machine gets a page of its own making,
take it out of SOON, so that this does not write over it. Needs Pillow.
"""
import html, os, shutil
from PIL import Image
import cut
from page import M, GH, HERE, COUNT

SITE = os.path.join(HERE, "site")
READY = {m["id"] for m in M if m.get("ready")}
SOON = {
    "bestion": dict(
        light="#ffb347", dark="#4a0d0a", kind="Your Chinese horoscope, for the Atari 2600",
        line="Every Chinese year has an animal. Enter a birthday and turn a wheel of years. Twelve animals go by, slower and slower, and it stops at yours.",
        state="Coming soon, and the unfinished cartridge can be played now. It reads one person or two, and sends the reading to a phone. Its box and label are still to be made.",
        more=' There is <a href="manual.html">a manual</a>.',
        play="https://switchbox.retroverse.studio/#games", digits=17, saved="Horoscopes",
        about=[("Twelve animals", "Rat, Ox, Tiger, Rabbit, Dragon, Snake, Horse, Goat, Monkey, Rooster, Dog and Pig. Each year has one, and an element too: wood, fire, earth, metal or water."),
               ("Many lists get it wrong", "A Chinese year begins at the New Year, between 21 January and 20 February. Somebody born on 5 February 1985 is a Rat, and a list that goes by 1985 alone says Ox."),
               ("200 years of New Years", "The cartridge knows the day of each one from 1900 to 2099. They were worked out from the Sun and the Moon.")],
        big=dict(
            kind="Your Chinese horoscope, for the web",
            line="Twelve animals, one for each Chinese year, and a wheel that stops at yours. This is the bigger version, for the browser.",
            state="Coming soon. The Atari 2600 version comes first, and it can be played already.",
            about=[("Small one first", "The Atari cartridge has 64 kilobytes for everything, so its words are short and its pictures are plain. This version starts from them."),
                   ("Where you were born", "The calendar goes by Chinese time. Near a New Year it can already be the next year in Beijing, and the plan is to show both dates."),
                   ("More than one of you", "The plan has several people on one wheel, and who gets on with whom by tradition.")])),
}
FAIR = "It is for fun. There is no scientific evidence that it tells you anything, and nothing here predicts anything."


def page(n, s, big=False):
    up = n.upper()
    stand = (f'<img class="under" src="img/{n}.webp" width="520" height="1090" alt="Painting: an old penny arcade machine, lit from inside">'
             '<img class="sheet" src="img/sheet.webp" width="520" height="1090" alt="">')
    kin = "\n".join(f'      <li><a href="https://{m["id"]}-2600.retroverse.studio/"><img src="img/kin-{m["id"]}.webp" width="150" height="314" alt="" loading="lazy">{m["id"].upper()}<span>{html.escape(m["about"])}</span></a></li>'
                    for m in M if m["id"] != n)
    repo = n if big else f"{n}-2600"
    doc = lambda md, page: page if "more" in s and not big else f"{GH}{repo}/blob/main/{md}"      # a machine with a manual has pages of its documents too
    about = "\n".join(f'    <div><h2>{html.escape(h)}</h2><p>{html.escape(t)}</p></div>' for h, t in s["about"])
    url = f"https://{repo}.retroverse.studio/"
    other = ""
    if big:
        other = f'<a href="https://{n}-2600.retroverse.studio/">The Atari 2600 version</a>'
    elif "big" in s:
        other = f'<a href="https://{n}.retroverse.studio/">The bigger version</a>'
    if "play" in s and not big:          # where the unfinished cartridge can be played
        other = f'<a href="{s["play"]}">Play it on the Switchbox</a>' + other
    hand = saved = ""
    if "digits" in s and not big:                    # the code on the television leads to this page, and the reading is at report.html
        hand = f'''\n<script>if (/^#\\d{{{s["digits"]}}}$/.test(location.hash)) location.replace("report.html" + location.hash);</script>'''
        saved = f'<a href="report.html">{s.get("saved", "Readings")}</a>'
    return f'''<!doctype html>
<html lang="en">
<!-- Written by tools/soon.py in github.com/retroverse-studios/fortune-machines -->
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{up}: {s["kind"][0].lower() + s["kind"][1:] if s["kind"].startswith(("A ", "An ")) else s["kind"]}</title>
<meta name="description" content="{html.escape(s["line"])}">
<meta property="og:title" content="{up}{"" if big else " for the Atari 2600"}">
<meta property="og:description" content="{html.escape(s["line"])}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{url}img/card.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#000000">
<link rel="icon" href="icon.svg" type="image/svg+xml">
<link rel="stylesheet" href="style.css">{hand}
</head>
<body style="--light: {s["light"]}; --dark: {s["dark"]}">
<header>
  <div class="words">
    <p class="kind">{s["kind"]}</p>
    <h1>{up}</h1>
    <p class="line">{html.escape(s["line"])}</p>
    <p class="state">{html.escape(s["state"])}{"" if big else s.get("more", "")}</p>
    <p class="act"><button class="go" id="lift" type="button" aria-pressed="false">Lift the sheet</button><a href="{doc("JOURNAL.md", "journal.html")}">Watch it being made</a>{other}{saved}</p>
  </div>
  <div class="stand" id="stand">{stand}</div>
</header>
<main>
  <section class="about">
{about}
  </section>
  <section class="kin">
    <h2>The Fortune Machines</h2>
    <p>{up} is one of {COUNT[len(M)]}, and {COUNT[len(READY)]} can be played from start to finish. They stand together in <a href="https://fortune.retroverse.studio/">the arcade</a>.</p>
    <ul>
{kin}
    </ul>
  </section>
</main>
<footer>
  <p>{FAIR} Mistakes may remain. If you find one, please <a href="{GH}{repo}/issues">tell us</a>.</p>
  <p>{up} is Michael Borck’s idea, made with the help of generative AI models, the paintings here included. <a href="{doc("AI-USE.md", "ai-use.html")}">How AI was used</a> says which parts. It is free, and <a href="{GH}{repo}">the code is open</a>.</p>
  <p>From <a href="https://2600.retroverse.studio/">RetroVerse 2600</a>. Not made or endorsed by Atari.</p>
</footer>
<script src="sheet.js"></script>
</body>
</html>
'''


def save(im, path, size, **kw):
    im.resize(size, Image.LANCZOS).save(path, "WEBP", quality=84, method=6)


ALL = [(n, s, False) for n, s in SOON.items()] + [(n, s["big"], True) for n, s in SOON.items() if "big" in s]
for n, s, big in ALL:
    repo = n if big else f"{n}-2600"
    s = {**SOON[n], **s}
    out = os.path.join(os.path.dirname(HERE), repo, "site")
    os.makedirs(os.path.join(out, "img"), exist_ok=True)
    os.makedirs(os.path.join(out, "fonts"), exist_ok=True)
    open(os.path.join(out, "index.html"), "w").write(page(n, s, big))
    open(os.path.join(out, "CNAME"), "w").write(f"{repo}.retroverse.studio\n")
    for f in os.listdir(os.path.join(SITE, "fonts")):
        if not f.startswith("._"):
            shutil.copyfile(os.path.join(SITE, "fonts", f), os.path.join(out, "fonts", f))
    shutil.copyfile(os.path.join(SITE, "icon.svg"), os.path.join(out, "icon.svg"))
    shutil.copyfile(os.path.join(HERE, "soon", "style.css"), os.path.join(out, "style.css"))
    shutil.copyfile(os.path.join(HERE, "soon", "sheet.js"), os.path.join(out, "sheet.js"))
    shutil.copyfile(os.path.join(SITE, "img", f"{n}.webp"), os.path.join(out, "img", f"{n}.webp"))
    sh = next(m["sheet"] for m in M if m["id"] == n)
    shutil.copyfile(os.path.join(SITE, "img", f"sheet-{sh}.webp"), os.path.join(out, "img", "sheet.webp"))
    for m in M:                          # the neighbours: lit if they work, under a sheet if not
        if m["id"] != n:
            pic = m["id"] if m["id"] in READY else f'sheet-{m["sheet"]}'
            save(Image.open(os.path.join(SITE, "img", f"{pic}.webp")), os.path.join(out, "img", f'kin-{m["id"]}.webp'), (300, 628))
    # the picture shown when somebody shares a link: the window, close to
    cut.machine(n).crop((0, 190, 520, 462)).resize((1200, 628), Image.LANCZOS).save(os.path.join(out, "img", "card.jpg"), quality=86)
    print(repo, "written")
