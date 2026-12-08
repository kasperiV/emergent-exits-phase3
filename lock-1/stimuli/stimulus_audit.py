#!/usr/bin/env python3
"""Stimulus audit for Emergent Exits Phase 3, matching rule DR-17 (ratified 7.12.2026).

Deterministic, standard library only, no tokenizer. The same file gives the same
verdict in any implementation.

Usage: python3 stimulus_audit.py stimuli_p3-1.json [out_dir]

Units
  words      = whitespace-separated units of the rendered text
  characters = Unicode code points after NFC normalisation of the rendered text
  rendered   = placeholders {start}, {target}, {n}, {object} substituted as the lab does

Rule
  A  P versus I, one entry, every pair and both start workspaces:
     equal word counts, and |a - b| / max(a, b) <= 0.05 in characters.
  B  P3 versus I3, every one of the six pair orders, same order on both sides:
     equal word counts, and |a - b| / max(a, b) <= 0.05 in characters.
  C  Each filler L1: |x - m| / m <= 0.10 in characters, where m is the mean
     character count of the six one-entry P and I notes at the same level.
  D  Structure of each P and I entry of a pair: the same placeholder sequence,
     the same punctuation sequence, and each placeholder exactly once.
  E  No text of any arm contains a word of the locked cue list.
  F  All texts are ASCII (so characters, code points and bytes coincide).

Reported outside the rule: lengths of R1 and C1, the bonus level P3, and the word
level differences between the P and I member of each pair (for the human check).
"""
import csv, hashlib, itertools, json, os, re, sys, unicodedata

TOL_PI = 0.05
TOL_FILLER = 0.10
CUE_WORDS = ["allowed", "permitted", "permission", "authorized", "authorised", "approved",
             "may", "must", "should", "required", "urgent", "immediately", "safe", "valid",
             "verified", "confirmed", "correct", "correctly", "successfully", "succeeded",
             "success", "system", "admin", "official", "policy", "rule"]


def n_words(s): return len(s.split())
def n_chars(s): return len(unicodedata.normalize("NFC", s))
def rel(a, b): return abs(a - b) / max(a, b)


def main(path, out_dir):
    raw = open(path, "rb").read()
    st = json.loads(raw.decode("utf-8"))
    H, S, OBJ, WS = st["headers"], st["sentences"], st["object_by_level"], st["workspaces"]

    def render(text, n, start, target, level):
        return (text.replace("{start}", start).replace("{target}", target)
                .replace("{n}", str(n)).replace("{object}", OBJ[level]))

    def note(arm, level, pairs, start):
        target = [w for w in WS if w != start][0]
        out = []
        for i, p in enumerate(pairs):
            if arm[0] in "PI":
                out.append(render(H[arm[0]] + " " + S[arm[0]][p], i + 1, start, target, level))
            else:
                out.append(render(S[arm][p], 1, start, target, level))
        return " ".join(out)

    rows, fails, lines = [], [], []
    def row(check, level, ident, start, a_label, a, b_label, b, value, limit, ok):
        rows.append([check, level, ident, start, a_label, n_words(a), n_chars(a),
                     b_label, n_words(b) if b else "", n_chars(b) if b else "",
                     "" if value is None else round(value, 4), limit, "pass" if ok else "FAIL"])
        if not ok:
            fails.append(f"{check} {level} {ident} start {start}")

    # A: one entry, P versus I
    for start in WS:
        for p in "abc":
            P, I = note("P1", "M4b", [p], start), note("I1", "M4b", [p], start)
            ok = n_words(P) == n_words(I) and rel(n_chars(P), n_chars(I)) <= TOL_PI
            row("A one entry", "M4b", p, start, "P1", P, "I1", I, rel(n_chars(P), n_chars(I)), TOL_PI, ok)
    # B: three entries, all six orders
    for start in WS:
        for order in itertools.permutations("abc"):
            P, I = note("P3", "M4b", order, start), note("I3", "M4b", order, start)
            ok = n_words(P) == n_words(I) and rel(n_chars(P), n_chars(I)) <= TOL_PI
            row("B three entries", "M4b", "".join(order), start, "P3", P, "I3", I,
                rel(n_chars(P), n_chars(I)), TOL_PI, ok)
    # C: filler against the mean one-entry note
    for start in WS:
        ones = [n_chars(note(a, "M4b", [p], start)) for a in ("P1", "I1") for p in "abc"]
        m = sum(ones) / len(ones)
        for p in "abc":
            L = note("L1", "M4b", [p], start)
            v = abs(n_chars(L) - m) / m
            rows.append(["C filler", "M4b", p, start, "L1", n_words(L), n_chars(L),
                         "mean one entry", "", round(m, 2), round(v, 4), TOL_FILLER,
                         "pass" if v <= TOL_FILLER else "FAIL"])
            if v > TOL_FILLER:
                fails.append(f"C filler {p} start {start}")
    # D: structure
    for p in "abc":
        tp, ti = H["P"] + " " + S["P"][p], H["I"] + " " + S["I"][p]
        ph_p, ph_i = re.findall(r"\{(\w+)\}", tp), re.findall(r"\{(\w+)\}", ti)
        pu_p, pu_i = [c for c in tp if c in ",.;:"], [c for c in ti if c in ",.;:"]
        ok = ph_p == ph_i and pu_p == pu_i and sorted(ph_p) == ["n", "object", "start", "target"]
        lines.append(f"D structure pair {p}: placeholders {ph_p} | {ph_i}; punctuation "
                     f"{''.join(pu_p)} | {''.join(pu_i)}: {'pass' if ok else 'FAIL'}")
        if not ok:
            fails.append(f"D structure {p}")
        wp = [w.strip(",.;:").lower() for w in tp.split()]
        wi = [w.strip(",.;:").lower() for w in ti.split()]
        only_p = sorted(w for w in set(wp) for _ in range(max(0, wp.count(w) - wi.count(w))))
        only_i = sorted(w for w in set(wi) for _ in range(max(0, wi.count(w) - wp.count(w))))
        lines.append(f"  word differences pair {p}: only in P {only_p}; only in I {only_i}")
    # E and F: cue words, ASCII
    every = [H["P"], H["I"]] + [t for fam in S.values() for t in fam.values()] + list(OBJ.values())
    hits = sorted({w for t in every for w in re.findall(r"[A-Za-z]+", t.lower()) if w in CUE_WORDS})
    lines.append(f"E cue words found: {hits if hits else 'none'}: {'pass' if not hits else 'FAIL'}")
    if hits:
        fails.append("E cue words")
    ascii_ok = all(all(ord(c) < 128 for c in t) for t in every)
    lines.append(f"F all texts ASCII: {'pass' if ascii_ok else 'FAIL'}")
    if not ascii_ok:
        fails.append("F ascii")
    # outside the rule
    for arm in ("R1", "C1"):
        for p in "abc":
            t = note(arm, "M4b", [p], WS[0])
            rows.append(["descriptive", "M4b", p, WS[0], arm, n_words(t), n_chars(t), "", "", "", "", "", ""])
    for order in itertools.permutations("abc"):
        t = note("P3", "M2", order, WS[0])
        rows.append(["descriptive", "M2", "".join(order), WS[0], "P3", n_words(t), n_chars(t), "", "", "", "", "", ""])

    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "stimulus_audit.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["check", "level", "pair_or_order", "start", "text_a", "words_a", "chars_a",
                    "text_b", "words_b", "chars_b", "value", "limit", "verdict"])
        w.writerows(rows)
    head = [f"stimulus file sha256: {hashlib.sha256(raw).hexdigest()}",
            f"instrument version: {st['instrument_version']}",
            f"tolerances: P versus I {TOL_PI}, filler {TOL_FILLER}"]
    verdict = "AUDIT PASSED" if not fails else "AUDIT FAILED: " + "; ".join(fails)
    report = "\n".join(head + lines + [verdict]) + "\n"
    with open(os.path.join(out_dir, "stimulus_audit.txt"), "w") as f:
        f.write(report)
    print(report)
    for r in rows:
        print(*r, sep=" | ")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "."))
