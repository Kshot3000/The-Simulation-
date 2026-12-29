"""How much the evidence shifts the balance between a creator and many worlds.
Inputs are judgements, not data. Also reports checks made after seeing the test results."""
import json, math, pathlib, re
HERE = pathlib.Path(__file__).resolve().parent
moons = json.loads((HERE / "data.js").read_text().split("=", 1)[1].rstrip(";"))["moons"]
Q_ECLIPSE, Q_DARK = .0252, .0698                    # tests 2 and 3
def share(start, would, looked, law, against, qd=Q_DARK):
    """start: odds of creator to many worlds before looking. would: chance a creator would arrange each feature.
    looked: how many equally striking coincidences would have been noticed. law: chance an unknown law sets dark energy.
    against: how many times better many worlds explains the waste and suffering in the universe."""
    qe = 1 - (1 - Q_ECLIPSE) ** looked
    we = would + (1 - would) * qe                   # it can also happen by luck in a created world
    wd = law + (1 - law) * (would + (1 - would) * qd)
    odds = start / against * (we / qe) * (wd / (law + (1 - law) * qd))
    return odds / (1 + odds)
R = dict(cases={k: round(100 * share(*v), 1) for k, v in dict(
    generous=(1, .9, 1, 0, 1), middle=(1, .5, 10, .25, 3), doubtful=(.1, .05, 30, .5, 10), generous_low_start=(.01, .9, 1, 0, 1),
    generous_published_dark=(1, .9, 1, 0, 1, .005)).items()},
    after={"moons within a factor of %s" % w: [m[0] for m in moons if abs(math.log(m[2])) < math.log(w)] for w in (1.05, 1.1, 1.2, 1.5)})
(HERE / "weigh.json").write_text(json.dumps(R, indent=1)); print(json.dumps(R, indent=1))
