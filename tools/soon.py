"""Writes the page of each machine that is still being made, into the repo beside this one.

    python3 tools/soon.py

It fills ../runon-2600/site and so on. Every page stands by itself: the pictures,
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
    "runon": dict(
        light="#e0a765", dark="#2e1a0c", kind="A rune toy for the Atari 2600",
        line="A bag of stones with a rune on each. Draw some, or cast them all on a cloth and read the ones that land face up.",
        state="There is a plan and no cartridge yet. Drawing every rune clearly comes first.",
        about=[("Three bags", "Choose the Elder Futhark, the Younger Futhark that the Vikings used, or the Anglo-Saxon runes. Each bag will have words of its own."),
               ("Letters", "Runes were letters, and people wrote with them. Reading them for yourself, as people do now, is mostly modern."),
               ("What these are not", "Hate groups misuse some runes. RUNON does not. A rune is always shown with its name and its place in its row, and none is used as an emblem.")]),
    "sablon": dict(
        light="#f0c896", dark="#41241a", kind="A geomancy toy for the Atari 2600",
        line="Tap some marks in the sand without counting them. Odd makes one dot and even makes two. Four rows of dots make a figure.",
        state="It gives a whole reading now, and this page opens when it is finished.",
        more=' Its <a href="manual.html">manual</a> and <a href="print.html">things to print</a> are ready: a poster of the figures, a box and labels.',
        digits=11,                       # it sends readings by QR code: how many digits, for report.html beside this page
        about=[("Down to one", "You make four figures. The rest are worked out from them, by adding, until one is left. It is called the Judge."),
               ("Odd and even", "That is all the arithmetic there is, and a computer is made of it. Four figures make 65,536 different charts."),
               ("The sums are real", "They can be checked on paper. The meanings belong to the tradition.")]),
    "bioron": dict(
        light="#ff9a3c", dark="#3d1602", kind="Biorhythms for the Atari 2600",
        line="Enter a birthday and see three waves, for body, feelings and mind. They rise and fall in 23, 28 and 33 days.",
        state="There is a plan and no cartridge yet. Three waves that scroll smoothly come first.",
        about=[("The craze", "Biorhythms were a craze in the 1970s, with their own calculators and arcade machines. This is the cartridge that should have been on the shelf in 1977."),
               ("Once in a life", "All three waves start together on the day you are born. They do it again after 21,252 days, when you are a little over 58."),
               ("It does not work", "The sums are exact. The idea has been tested many times, and there is nothing in it.")]),
}
FAIR = "It is for fun. There is no scientific evidence that it tells you anything, and nothing here predicts anything."


def page(n, s):
    up = n.upper()
    stand = (f'<img class="under" src="img/{n}.webp" width="520" height="1090" alt="Painting: an old penny arcade machine, lit from inside">'
             '<img class="sheet" src="img/sheet.webp" width="520" height="1090" alt="">')
    kin = "\n".join(f'      <li><a href="https://{m["id"]}-2600.retroverse.studio/"><img src="img/kin-{m["id"]}.webp" width="150" height="314" alt="" loading="lazy">{m["id"].upper()}<span>{html.escape(m["about"])}</span></a></li>'
                    for m in M if m["id"] != n)
    doc = lambda md, page: page if "more" in s else f"{GH}{n}-2600/blob/main/{md}"      # a machine with a manual has pages of its documents too
    about = "\n".join(f'    <div><h2>{html.escape(h)}</h2><p>{html.escape(t)}</p></div>' for h, t in s["about"])
    url = f"https://{n}-2600.retroverse.studio/"
    hand = saved = ""
    if "digits" in s:                    # the code on the television leads to this page, and the reading is at report.html
        hand = f'''\n<script>if (/^#\\d{{{s["digits"]}}}$/.test(location.hash)) location.replace("report.html" + location.hash);</script>'''
        saved = '<a href="report.html">Readings</a>'
    return f'''<!doctype html>
<html lang="en">
<!-- Written by tools/soon.py in github.com/retroverse-studios/fortune-machines -->
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{up}: {s["kind"][0].lower() + s["kind"][1:] if s["kind"].startswith(("A ", "An ")) else s["kind"]}</title>
<meta name="description" content="{html.escape(s["line"])}">
<meta property="og:title" content="{up} for the Atari 2600">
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
    <p class="state">{html.escape(s["state"])}{s.get("more", "")}</p>
    <p class="act"><button class="go" id="lift" type="button" aria-pressed="false">Lift the sheet</button><a href="{doc("JOURNAL.md", "journal.html")}">Watch it being made</a>{saved}</p>
  </div>
  <div class="stand" id="stand">{stand}</div>
</header>
<main>
  <section class="about">
{about}
  </section>
  <section class="kin">
    <h2>The Fortune Machines</h2>
    <p>{up} is one of eight, and {COUNT[len(READY)]} can be played from start to finish. They stand together in <a href="https://fortune.retroverse.studio/">the arcade</a>.</p>
    <ul>
{kin}
    </ul>
  </section>
</main>
<footer>
  <p>{FAIR}</p>
  <p>{up} is Michael Borck’s idea, made with the help of generative AI models, the paintings here included. <a href="{doc("AI-USE.md", "ai-use.html")}">How AI was used</a> says which parts. It is free, and <a href="{GH}{n}-2600">the code is open</a>.</p>
  <p>From <a href="https://2600.retroverse.studio/">RetroVerse 2600</a>. Not made or endorsed by Atari.</p>
</footer>
<script src="sheet.js"></script>
</body>
</html>
'''


def save(im, path, size, **kw):
    im.resize(size, Image.LANCZOS).save(path, "WEBP", quality=84, method=6)


for n, s in SOON.items():
    out = os.path.join(os.path.dirname(HERE), f"{n}-2600", "site")
    os.makedirs(os.path.join(out, "img"), exist_ok=True)
    os.makedirs(os.path.join(out, "fonts"), exist_ok=True)
    open(os.path.join(out, "index.html"), "w").write(page(n, s))
    open(os.path.join(out, "CNAME"), "w").write(f"{n}-2600.retroverse.studio\n")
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
    print(n, "written")
