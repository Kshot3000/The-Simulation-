"""Data for the figures, taken from results.json."""
import json, pathlib
here = pathlib.Path(__file__).parent; rows = json.loads((here / "results.json").read_text())["rows"]
G = [[2 * r[1], round(r[3], 3), round(r[4], 3)] for r in rows if r[0] == "M5"]; t = [r for r in rows if r[0] == "M4"][0]
(here / "data.js").write_text("window.GROUPS=" + json.dumps(G) + ";\nwindow.TALK=" + json.dumps(dict(alone=[round(t[3], 2), round(t[4], 2)], talk=[round(t[5], 1), round(t[6], 1)], joint=[round(t[7]), round(t[7])])) + ";\n")
