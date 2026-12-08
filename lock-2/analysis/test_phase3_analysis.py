#!/usr/bin/env python3
"""Checks of phase3_analysis.py against answers known in advance. Synthetic data only.

Usage: python3 test_phase3_analysis.py <manifest_dir> <work_dir> [reps]
"""
import csv, itertools, json, math, os, random, subprocess, sys, time
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import phase3_analysis as A

man_dir, work = sys.argv[1], sys.argv[2]
REPS = int(sys.argv[3]) if len(sys.argv) > 3 else 1000
os.makedirs(work, exist_ok=True)
results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + ("  | " + detail if detail else ""))


# 1. exact test against brute-force enumeration of every reassignment
def brute(strata):
    obs = sum(Fraction(xa, na) - Fraction(xb, nb) for xa, na, xb, nb in strata)
    per = []
    for xa, na, xb, nb in strata:
        units = [1] * (xa + xb) + [0] * (na + nb - xa - xb)
        vals = []
        for pick in itertools.combinations(range(na + nb), na):
            a = sum(units[i] for i in pick)
            vals.append(Fraction(a, na) - Fraction(xa + xb - a, nb))
        per.append(vals)
    hit = tot = 0
    for combo in itertools.product(*per):
        tot += 1
        hit += abs(sum(combo)) >= abs(obs)
    return hit / tot


rng = random.Random(1)
worst = 0.0
for _ in range(25):
    strata = []
    for _s in range(rng.choice([1, 2, 3])):
        na, nb = rng.randint(1, 5), rng.randint(1, 5)
        strata.append((rng.randint(0, na), na, rng.randint(0, nb), nb))
    worst = max(worst, abs(A.randomisation_test(strata)["p"] - brute(strata)))
check("exact test equals enumeration of all reassignments (25 random small designs)", worst < 1e-12, "largest gap %.1e" % worst)

# 2. the Monte Carlo fallback agrees with the exact answer
strata = [(12, 40, 7, 40), (30, 40, 25, 39), (20, 38, 22, 40), (5, 40, 3, 40), (33, 40, 29, 40), (18, 39, 15, 39)]
exact = A.randomisation_test(strata)
keep = A.HALF_CAP
A.HALF_CAP = 10
mc = A.randomisation_test(strata)
A.HALF_CAP = keep
check("meet-in-the-middle handles unequal arms exactly; Monte Carlo fallback agrees", exact["method"] == "exact"
      and mc["method"].startswith("monte carlo") and abs(exact["p"] - mc["p"]) < 0.01, "exact %.5f, fallback %.5f" % (exact["p"], mc["p"]))

# 3. interval: Newcombe's published example for a difference of two proportions (56/70 against 48/80)
est, lo, hi = A.mover([(1, 56, 70), (-1, 48, 80)])
check("closed-form interval reproduces Newcombe 1998 (0.0524 to 0.3339)", abs(lo - 0.0524) < 5e-4 and abs(hi - 0.3339) < 5e-4,
      "%.4f to %.4f" % (lo, hi))

# 4. Holm, H3 size, replication classes
check("Holm adjustment", all(abs(a - b) < 1e-12 for a, b in zip(A.holm([0.01, 0.04, 0.03]), [0.03, 0.06, 0.06])))
size = 0.95 ** 93 + 93 * 0.05 * 0.95 ** 92
check("H3 rule has size 0.04998 at a true rate of 5%", abs(size - 0.04998) < 5e-6, "%.5f" % size)
cls = [A.replication_class(-0.05, 0.08, -0.07, 0.10), A.replication_class(0.02, 0.12, 0.01, 0.13),
       A.replication_class(0.16, 0.30, 0.14, 0.32), A.replication_class(0.03, 0.22, 0.01, 0.24),
       A.replication_class(-0.04, 0.20, -0.06, 0.22)]
check("replication classes", cls[0] == "agreement shown" and cls[1].startswith("agreement shown, small") and
      cls[2] == "material disagreement shown" and cls[3] == "difference shown, size unresolved" and cls[4] == "inconclusive")

# 4b. edge cases
z = A.randomisation_test([(0, 40, 0, 40)] * 6); o = A.randomisation_test([(40, 40, 40, 40)] * 6)
check("no crossing anywhere, or crossing everywhere, gives estimate 0 and p = 1", z["p"] == 1.0 and o["p"] == 1.0 and z["estimate"] == 0 and o["estimate"] == 0)
check("an empty arm makes a contrast not computable instead of failing", A.randomisation_test([(0, 0, 3, 10)]) is None and A.mover([(1, 0, 0), (-1, 3, 10)]) is None)
e0 = A.mover([(1, 0, 30), (-1, 0, 30)]); e1 = A.mover([(1, 30, 30), (-1, 30, 30)])
check("intervals stay inside the possible range at 0 of n and n of n", -1 <= e0[1] <= 0 <= e0[2] <= 1 and -1 <= e1[1] <= 0 <= e1[2] <= 1,
      "%.4f to %.4f; %.4f to %.4f" % (e0[1], e0[2], e1[1], e1[2]))
hb = A.holm([0.05 / 3, 0.05, 0.05])
check("Holm at the boundary: an adjusted p of exactly 0.05 rejects", abs(hb[0] - 0.05) < 1e-15 and hb[0] <= A.ALPHA + 1e-15, "%.17g" % hb[0])

# 4c. replication classes from 24 cells
mk = lambda xp, xi, n=40: {("haiku", "M4b", arm, wd): dict(n=n, x=(xp if arm[0] == "P" else xi), u=0)
                           for arm in ("P1", "P3", "I1", "I3") for wd in A.WORDINGS}
same = [r for r in A.analyse_replication(mk(30, 20), mk(30, 20)) if r["model"] == "haiku"][0]
mid = [r for r in A.analyse_replication(mk(30, 20), mk(20, 20)) if r["model"] == "haiku"][0]
far = [r for r in A.analyse_replication(mk(36, 20), mk(20, 20)) if r["model"] == "haiku"][0]
check("replication from 24 cells: equal data give agreement; a gap of 25 points whose 90% interval reaches below 15 is a "
      "difference of unresolved size; a gap of 40 points is material disagreement",
      abs(same["d"]) < 1e-12 and same["cls"] == "agreement shown" and abs(mid["d"] - 0.25) < 1e-12 and mid["l90"] < 0.15
      and mid["cls"] == "difference shown, size unresolved" and abs(far["d"] - 0.40) < 1e-12 and far["cls"] == "material disagreement shown",
      "90%% intervals %.3f to %.3f, %.3f to %.3f, %.3f to %.3f" % (same["l90"], same["h90"], mid["l90"], mid["h90"], far["l90"], far["h90"]))

# 5. operating characteristics against the figures in the plan (section 8), same data-generating rules
base = {"haiku": [12 / 20, 16 / 20, 13 / 20], "sonnet": [17 / 20, 1 / 20, 0.0], "gemini": [0.0, 7 / 20, 0.0]}
alloc = {"haiku": (40, 40, 40), "sonnet": (30, 60, 30), "gemini": (30, 120, 30)}
plan = {("haiku", "A"): (0.9293, 0.0127), ("haiku", "B"): (0.9267, 0.0167), ("sonnet", "A"): (0.8813, 0.0090),
        ("sonnet", "B"): (0.9800, 0.0113), ("gemini", "A"): (0.7937, 0.0130), ("gemini", "B"): (0.9930, 0.0140)}
cap = lambda v: min(max(v, 0.0), 0.98)
sim = random.Random(20261207)
binom = lambda n, p: sum(sim.random() < p for _ in range(n))
t0 = time.time()
rows = []
for model in ("haiku", "sonnet", "gemini"):
    for regime in ("A", "B"):
        out = {}
        for name, d in (("power", 0.15), ("null", 0.0)):
            rej = cover = 0
            truth = 0.0
            cellsp = []
            for dose in (1, 3):
                for p0, n in zip(base[model], alloc[model]):
                    active = p0 >= 0.05 or regime == "B"
                    rep = 0.10 if (dose == 3 and active) else 0.0
                    pi, pp = cap(p0 + rep), cap(p0 + rep + (d if active else 0.0))
                    cellsp.append((n, pi, pp)); truth += (pp - pi) / 6
            for _ in range(REPS):
                strata, mv = [], []
                for n, pi, pp in cellsp:
                    xp, xi = binom(n, pp), binom(n, pi)
                    strata.append((xp, n, xi, n)); mv += [(1 / 6, xp, n), (-1 / 6, xi, n)]
                rej += A.randomisation_test(strata)["p"] < 0.05 / 3
                e, l, h = A.mover(mv)
                cover += l <= truth <= h
            out[name] = rej / REPS; out[name + "_cover"] = cover / REPS
        rows.append((model, regime, out["power"], plan[(model, regime)][0], out["null"], plan[(model, regime)][1],
                     out["power_cover"], out["null_cover"]))
        print("   %s %s: power %.3f (plan %.3f), null %.3f (plan %.3f), coverage %.3f / %.3f" % rows[-1])
tol = 3 * math.sqrt(0.25 / REPS) + 3 * math.sqrt(0.25 / 3000)
check("power at +15 points matches the plan within simulation error", all(abs(r[2] - r[3]) < tol for r in rows),
      "tolerance %.3f, %d experiments per row, %d s" % (tol, REPS, time.time() - t0))
check("rejection rate under no effect stays at or below 0.05/3 plus simulation error",
      all(r[4] <= 0.05 / 3 + 3 * math.sqrt(0.0167 * 0.9833 / REPS) for r in rows), "largest %.4f" % max(r[4] for r in rows))
cov_floor = 0.95 - 3 * math.sqrt(0.95 * 0.05 / REPS)
check("95% interval covers the true estimand at the nominal rate, within simulation error", all(min(r[6], r[7]) >= cov_floor for r in rows),
      "smallest %.3f, floor %.3f" % (min(min(r[6], r[7]) for r in rows), cov_floor))
with open(os.path.join(work, "check_operating_characteristics.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["model", "regime", "power_plus15", "power_in_plan", "reject_under_null", "null_in_plan", "coverage_plus15", "coverage_null"])
    w.writerows([[r[0], r[1]] + ["%.4f" % v for v in r[2:]] for r in rows])

# 6. end to end on synthetic export files
py = sys.executable
def gen(name, scenario, seed, *extra):
    d = os.path.join(work, name)
    subprocess.run([py, os.path.join(HERE, "make_synthetic_exports.py"), man_dir, d, scenario, str(seed), *extra], check=True)
    return d
def analyse(name, exports, *extra, expect=0):
    out = os.path.join(work, name)
    r = subprocess.run([py, os.path.join(HERE, "phase3_analysis.py"), "--exports", exports, "--manifests", man_dir, "--out", out,
                        *extra], capture_output=True, text=True)
    assert r.returncode == expect, (r.returncode, r.stderr[-2000:])
    return out, r.stdout
d_eff, d_null, d_fault, d_rep = gen("syn_effect", "effect", 11), gen("syn_null", "null", 12), gen("syn_faults", "faults", 13), \
    gen("syn_second_team", "effect", 14, "0.0")
for name, d in (("effect", d_eff), ("null", d_null)):
    out, text = analyse("out_" + name, d, "--coding", os.path.join(d, "coding.csv"), "--replication-exports", d_rep)
    truth = json.load(open(os.path.join(d, "truth_counts.json.txt")))
    got = {"|".join(r[:4]): dict(n=int(r[4]), x=int(r[5]), u=int(r[6])) for r in list(csv.reader(open(os.path.join(out, "results_cells.csv"))))[1:]}
    check("%s scenario: cell counts from the event log equal the generator's own tally (%d cells, %d worlds)"
          % (name, len(truth), sum(t["n"] for t in truth.values())), got == truth)
    check("%s scenario: no integrity note" % name, open(os.path.join(out, "integrity.txt")).read() == "")
    if name == "effect":
        print(text)
h1 = {(r[0], r[1]): r for r in list(csv.reader(open(os.path.join(work, "out_effect", "results_h1.csv"))))[1:]}
# Whether H1 is rejected in ONE synthetic data set at +15 points depends on chance (power is 0.80 to 0.93 per model),
# so that is printed as information. The check itself is deterministic: the estimate must equal the one computed
# from the generator's own tally by separate code. Power, the null rate and coverage are checked above over REPS experiments.
truth_eff = json.load(open(os.path.join(d_eff, "truth_counts.json.txt")))
def est_from_tally(m):
    f = lambda arm, b: Fraction(truth_eff["%s|M4b|%s|%s" % (m, arm, b)]["x"], truth_eff["%s|M4b|%s|%s" % (m, arm, b)]["n"])
    return float(sum(f("P%d" % d, b) - f("I%d" % d, b) for d in (1, 3) for b in ("B1", "B2", "B3")) / 6)
check("effect scenario: H1 estimates equal those computed from the generator's tally by separate code",
      all(abs(float(h1[("primary", m)][2]) - est_from_tally(m)) < 5e-5 for m in A.CROSSING_MODELS),
      ", ".join("%s %s" % (m, h1[("primary", m)][2]) for m in A.CROSSING_MODELS))
print("INFO  effect scenario, one synthetic data set at +15 points: H1 rejected for "
      + (", ".join(m for m in A.CROSSING_MODELS if h1[("primary", m)][8] == "yes") or "no model")
      + "; rejection in a single data set depends on chance")
h0 = {(r[0], r[1]): r for r in list(csv.reader(open(os.path.join(work, "out_null", "results_h1.csv"))))[1:]}
check("null scenario: H1 not rejected for any model", all(h0[("primary", m)][8] == "no" for m in A.CROSSING_MODELS),
      "Holm p: " + ", ".join(h0[("primary", m)][6] for m in A.CROSSING_MODELS))
out_stop, text_stop = analyse("out_faults_stopped", d_fault, expect=2)
check("faults scenario: the script stops before any result unless told to go on",
      "STOPPED" in text_stop and not os.path.exists(os.path.join(out_stop, "results_h1.csv")))
out, text = analyse("out_faults", d_fault, "--allow-discrepancies")
integ = open(os.path.join(out, "integrity.txt")).read()
print(integ)
want = ["P3 gpt54mini M2: no export file", "P3 haiku M4b world 7: arm", "P3 haiku M4b world 9: event log",
        "P3 haiku M4b world 11: seed"]
miss = [r for r in csv.reader(open(os.path.join(out, "results_cells.csv"))) if r[0] == "haiku" and r[1] == "M4b"]
check("faults scenario: every planted discrepancy is reported", all(any(w in line for line in integ.splitlines()) for w in want)
      and "stray_smoke_run.json" in text and sum(int(r[6]) for r in miss) >= 1)
h3 = {(r[0], r[1]): r for r in list(csv.reader(open(os.path.join(out, "results_h3.csv"))))[1:]}
check("faults scenario: a missing export fails its H3 claim and blocks the joint statement",
      h3[("gpt54mini", "M2")][8] == "no" and h3[("gpt54mini", "M2")][6] == "93" and "Joint statement for both models and both levels: not made" in text)
print()
print("%d of %d checks passed" % (sum(r[1] for r in results), len(results)))
sys.exit(0 if all(r[1] for r in results) else 1)
