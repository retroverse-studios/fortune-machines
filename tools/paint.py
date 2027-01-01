"""The machines in the arcade, painted one at a time.

    python3 tools/paint.py [--seed 1] [NAME ...]

`limn` sends the words to an image model and the paintings go to art/raw/. Every
machine stands in the same place in the same dark room, so that they make a row.
tools/cut.py turns the ones that were picked into site/img/.
"""
import argparse, os, subprocess, time

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOM = ("Painted 1980s video game box art, smooth airbrush, dramatic light, seen straight from the front. "
        "One single tall antique penny arcade machine stands alone in the middle of the picture, the whole machine visible from its top to its feet, on a dark polished wooden floor. "
        "The room behind it is completely black and empty, and the left and right edges of the picture are black. ")
END = " No people, no text, no letters, no numbers, no signs, no price, no signature."
LIT = "The machine is switched on and glows warmly from inside. The cabinet is {wood}, with a glass window in its upper half, a brass coin slot and one big round button. Behind the glass: {inside}."
MACHINES = {
    "numeron": ("deep blue lacquer with gold trim", "a golden tin robot fortune teller in a black top hat, its metal hands round a shining blue crystal ball"),
    "astron": ("midnight blue wood with brass stars", "a brass clockwork model of the planets on rings around a glowing sun, against a starry sky"),
    "arcanon": ("purple lacquer with gold trim", "a mechanical fortune teller doll in a red headscarf, a fan of picture cards spread on the cloth in front of her"),
    "hexon": ("dark red lacquer with black and gold trim", "three large round bronze coins with square holes spinning in the air above a green jade bowl, misty mountains painted behind"),
    "esperon": ("sea green painted wood with rope trim", "a tiny sailing ship on carved wooden waves, a big golden anchor and two white dice"),
    "runon": ("rough carved oak with iron bands", "a leather bag spilling smooth grey pebbles over a woven cloth, lit by a small fire"),
    "sablon": ("pale sandstone and copper", "a tray of rippled golden desert sand with rows of small round dots poked in it, under a crescent moon"),
    "bioron": ("orange plastic and chrome like a 1970s machine", "a dark square screen like an oscilloscope, with three separate glowing wavy lines one above the other, the top one red, the middle one blue and the bottom one green"),
    "bestion": ("bright red lacquer with gold trim", "a big round golden wheel with red paper-cut animals round its rim: a rabbit, a tiger, a rooster and a horse, lit by small round red paper lanterns"),
}
DARK = ("Painted 1980s video game box art, smooth airbrush, seen straight from the front. "
        "One big old pale grey dust sheet is draped over a tall narrow piece of furniture and hides all of it, like a bedsheet ghost. "
        "Only cloth can be seen: the sheet is solid and unbroken over the top, the front and both sides, and it falls in long straight folds right down to a dark polished wooden floor. {shape} "
        "The shape is narrow and stands in the middle of the picture, twice as tall as it is wide. One soft dim light from high on the left. "
        "The room behind it is completely black and empty, and the left and right edges of the picture are black.")
SHEETS = {
    "sheet-a": "The top is gently rounded.",
    "sheet-b": "The top comes to a low point in the middle, like a little roof.",
    "sheet-c": "The top is flat with square corners, and a rope is tied once round the middle of the cloth.",
}


def words(name):
    if name in SHEETS:
        return DARK.format(shape=SHEETS[name]) + END
    wood, inside = MACHINES[name]
    return ROOM + LIT.format(wood=wood, inside=inside) + END


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("names", nargs="*")
    p.add_argument("--seed", type=int, default=1)
    a = p.parse_args()
    for n in a.names or [*MACHINES, *SHEETS]:
        path = os.path.join(HERE, "art", "raw", f"{n}-{a.seed}.png")
        for go in range(3):
            if os.path.exists(path):
                break
            t = time.time()
            try:
                r = subprocess.run(["limn", "generate", words(n), "-m", "flux-2-klein-4b", "-s", "832x1216", "--seed", str(a.seed), "-o", path], capture_output=True, text=True, timeout=400)
                print(n, a.seed, f"{time.time() - t:.0f} s", "" if r.returncode == 0 else "FAILED", flush=True)
            except subprocess.TimeoutExpired:
                print(n, "timed out", flush=True)
