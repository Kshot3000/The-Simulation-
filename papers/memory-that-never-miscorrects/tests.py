"""Tests for "Memory That Never Miscorrects". Rules: rules.md (committed before the runs they judge).

python3 tests.py          # checks every code, reruns the quick exhaustive searches (about a minute)
python3 tests.py --long   # also reruns the proof that 7 check bits allow at most 20 bits in all (several minutes)

Needs gcc and Python 3. Writes results.json and data.js (for the figures)."""
import itertools, json, os, pathlib, subprocess, sys, tempfile, time
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import verify  # noqa: E402  (independent checker, shares no code with the searches)

LONG = "--long" in sys.argv
TMP = pathlib.Path(tempfile.mkdtemp())
for prog in ("search", "simple"):
    subprocess.run(["gcc", "-O2", "-o", str(TMP / prog), str(HERE / f"{prog}.c")], check=True)


def run(prog, *args):
    out = subprocess.run([str(TMP / prog), *map(str, args)], capture_output=True, text=True, check=True).stdout
    line = next(l for l in out.splitlines() if l.startswith("mode="))
    found = "FOUND" in line
    nodes = int(line.split("nodes=")[1])
    cols = [int(h, 16) for h in out.splitlines()[-1].split()] if found else None
    return found, nodes, cols


def longest(prog, mode, r, start):
    """Increase n until the exhaustive search says no code exists. Returns (longest n, witness, nodes of the last run)."""
    n, wit = start, None
    while True:
        found, nodes, cols = run(prog, mode, r, n) if prog == "simple" else run(prog, mode, r, n, 3, 0, 1, 1, 0, 0)
        if not found:
            return n - 1, wit, nodes
        wit, n = cols, n + 1


def triples(cols):
    """Share of 3-bit errors that are miscorrected, all and side by side."""
    n = len(cols); corr = set(cols) | {cols[i] ^ cols[i + 1] for i in range(n - 1)}
    tot = bad = adj_tot = adj_bad = und = 0
    for a, b, c in itertools.combinations(range(n), 3):
        s = cols[a] ^ cols[b] ^ cols[c]; tot += 1; m = s in corr; bad += m; und += s == 0
        if b == a + 1 and c == b + 1: adj_tot += 1; adj_bad += m
    return dict(all=round(100 * bad / tot, 1), adjacent=round(100 * adj_bad / adj_tot, 1), undetected=und)


def miscorrected_doubles(cols):
    n = len(cols); corr = set(cols) | {cols[i] ^ cols[i + 1] for i in range(n - 1)}
    pairs = [(i, j) for i, j in itertools.combinations(range(n), 2) if j != i + 1]
    return sum((cols[i] ^ cols[j]) in corr for i, j in pairs), len(pairs)


t0 = time.time(); R = {"tests": {}}
data = json.loads((HERE / "codes.json").read_text())

# Every code: independent check plus simulation
R["codes"] = []
for c in data["codes"]:
    cols = [int(h, 16) for h in c["columns"]]; r = c["check_bits"]
    rk, clash, bad = verify.check(cols, r); k, sim = verify.simulate(cols, r, trials=6000)
    ok = rk == r and not clash and not bad and sim["wrong"] == 0 and k == c["data_bits"]
    R["codes"].append(dict(name=c["name"], check_bits=r, data_bits=k, passed=ok, ones=c["ones"], triples=triples(cols)))
    print(f"{c['name']:40s} {r} check bits, {k} data bits: {'PASS' if ok else 'FAIL'}")
R["tests"]["1 32 data bits with 9 check bits"] = next(x["passed"] for x in R["codes"] if x["name"] == "32 data bits")

# Exhaustive searches: longest code for each number of check bits, by two independent programs
R["longest"] = {}
for mode, rs in ((1, range(4, 7)), (0, range(4, 8))):
    for r in rs:
        a, wa, na = longest("search", mode, r, 3)
        b, wb, nb = longest("simple", mode, r, 3)
        for w in (wa, wb):
            _, clash, bad = verify.check(w, r); assert not clash and not bad
        R["longest"][f"{'any' if mode else 'odd'} weight, {r} check bits"] = dict(search=a, simple=b, agree=a == b, nodes_search=na, nodes_simple=nb)
        print(f"longest, {'any' if mode else 'odd'} weight, r={r}: search {a}, simple {b}")
brute = {}
for mode in (1, 0):
    import brute as B
    brute[f"{'any' if mode else 'odd'} weight, 4 check bits"] = B.best(4, mode)
R["brute"] = brute
agree = all(v["agree"] for v in R["longest"].values()) and all(R["longest"][k]["search"] == v for k, v in brute.items())
R["tests"]["7 agreement"] = agree
R["tests"]["2 8 data bits need 7 check bits"] = R["longest"]["any weight, 6 check bits"]["search"] < 14 and agree

if LONG:
    f20, n20, w20 = run("search", 1, 7, 20, 3, 0, 1, 1, 0, 0)
    f21, n21, _ = run("search", 1, 7, 21, 3, 0, 1, 1, 0, 0)
    R["seven"] = dict(n20_found=f20, n21_found=f21, nodes21=n21)
    R["tests"]["3 16 data bits need 8 check bits"] = f20 and not f21
    print("7 check bits: 20 found", f20, "| 21 found", f21, "| nodes", n21)
elif (HERE / "results.json").exists():  # keep the last --long result, marked as carried over
    old = json.loads((HERE / "results.json").read_text())
    if "seven" in old:
        R["seven"] = dict(old["seven"], carried_over=True)
        R["tests"]["3 16 data bits need 8 check bits"] = old["tests"]["3 16 data bits need 8 check bits"]

# Comparison with the usual way of building these codes
cmpd = {}
for key, c in data["comparison"].items():
    cols = [int(h, 16) for h in c["columns"]]; b, t = miscorrected_doubles(cols)
    cmpd[key] = dict(name=c["name"], miscorrected=b, nonadjacent_doubles=t, share=round(100 * b / t, 1), triples=triples(cols))
R["comparison"] = cmpd
print("usual code miscorrects", cmpd["usual"]["share"], "% of non-adjacent double errors")
R["seconds"] = round(time.time() - t0)
(HERE / "results.json").write_text(json.dumps(R, indent=1))

# Data for the figures
fig = dict(ours=next(c for c in data["codes"] if c["name"] == "32 data bits")["columns"],
           usual=data["comparison"]["usual"]["columns"], usualShare=cmpd["usual"]["share"])
(HERE / "data.js").write_text("window.MEMDATA = " + json.dumps(fig) + ";\n")
print("tests:", R["tests"]); print("done in", R["seconds"], "s")
