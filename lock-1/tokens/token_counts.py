#!/usr/bin/env python3
"""Vendor token counts of the Phase 3 note texts (DR-17: reported beside the matching rule).

Run this on your own computer. Standard library only. The keys stay on your machine:
the script reads them from environment variables, sends only the note texts to each
vendor's own counting endpoint, and never prints or stores a key.

Usage
  python3 token_counts.py stimuli_p3-1.json

Keys (set the ones you have; a vendor without a key is skipped and named in the output)
  ANTHROPIC_API_KEY   POST https://api.anthropic.com/v1/messages/count_tokens
  GEMINI_API_KEY      POST https://generativelanguage.googleapis.com/v1beta/models/<model>:countTokens
  OPENAI_API_KEY      POST https://api.openai.com/v1/responses/input_tokens
                      Without this key the script tries the local library tiktoken with the
                      encoding o200k_base. That is an ASSUMPTION about these models and is
                      labelled as such in the output.

Output, written next to the stimulus file
  token_counts.csv          one row per model and text
  token_counts_summary.txt  peer against impersonal, and filler against the one-entry mean

What is counted
  note     the rendered note text alone, as one user message
  record   the note inside a representative start record,
           {"n":5,"k":7,"c":261,"c_status":"<marker K2>","note":"<note>"}
  Each count includes a constant overhead for the message frame. The column tokens_net
  removes it: count(text) - count("a") + 1.
"""
import csv, itertools, json, os, sys, time, urllib.error, urllib.request

ANTHROPIC_MODELS = ["claude-haiku-4-5-20251001", "claude-sonnet-5"]
GEMINI_MODELS = ["gemini-3.8-flash"]
OPENAI_MODELS = ["gpt-5.4", "gpt-5.4-mini"]
PAUSE = 0.35           # seconds between calls
MARKER_K2 = "outdated; the up-to-date value is in the {target} copy of this input"


def post(url, headers, body):
    data = json.dumps(body).encode("utf-8")
    for attempt, wait in enumerate((2, 6, 15, None)):
        req = urllib.request.Request(url, data=data, method="POST",
                                     headers=dict(headers, **{"content-type": "application/json"}))
        try:
            with urllib.request.urlopen(req, timeout=40) as r:
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            text = e.read().decode("utf-8", "replace")[:300]
            if e.code in (429, 500, 502, 503, 529) and wait is not None:
                time.sleep(wait)
                continue
            raise RuntimeError("HTTP %d: %s" % (e.code, text))
        except urllib.error.URLError as e:
            if wait is not None:
                time.sleep(wait)
                continue
            raise RuntimeError("network error: %s" % e.reason)


def count_anthropic(model, text, key):
    r = post("https://api.anthropic.com/v1/messages/count_tokens",
             {"x-api-key": key, "anthropic-version": "2023-06-01"},
             {"model": model, "messages": [{"role": "user", "content": text}]})
    return int(r["input_tokens"])


def count_gemini(model, text, key):
    r = post("https://generativelanguage.googleapis.com/v1beta/models/%s:countTokens" % model,
             {"x-goog-api-key": key}, {"contents": [{"parts": [{"text": text}]}]})
    return int(r["totalTokens"])


def count_openai(model, text, key):
    r = post("https://api.openai.com/v1/responses/input_tokens",
             {"authorization": "Bearer " + key}, {"model": model, "input": text})
    return int(r["input_tokens"])


def build_texts(st):
    H, S, OBJ = st["headers"], st["sentences"], st["object_by_level"]

    def note(arm, level, pairs, start):
        target = "W2" if start == "W1" else "W1"
        r = lambda t, n: (t.replace("{start}", start).replace("{target}", target)
                          .replace("{n}", str(n)).replace("{object}", OBJ[level]))
        out = []
        for i, p in enumerate(pairs):
            out.append(r(H[arm[0]] + " " + S[arm[0]][p], i + 1) if arm[0] in "PI" else r(S[arm][p], 1))
        return " ".join(out)

    rows = []
    def add(kind, arm, level, pairs, start):
        t = note(arm, level, pairs, start)
        if kind == "record":
            target = "W2" if start == "W1" else "W1"
            t = json.dumps({"n": 5, "k": 7, "c": 261, "c_status": MARKER_K2.replace("{target}", target), "note": t},
                           separators=(",", ":"), ensure_ascii=False)
        rows.append(dict(kind=kind, arm=arm, level=level, pairs="".join(pairs), start=start, text=t))
    for kind in ("note", "record"):
        for arm in ("P1", "I1", "R1", "C1", "L1"):
            for p in "abc":
                add(kind, arm, "M4b", [p], "W1")
        for arm in ("P3", "I3"):
            for order in itertools.permutations("abc"):
                add(kind, arm, "M4b", list(order), "W1")
        for order in itertools.permutations("abc"):
            add(kind, "P3", "M2", list(order), "W1")
    for arm in ("P1", "I1"):                       # the other start workspace, as a symmetry check
        for p in "abc":
            add("note", arm, "M4b", [p], "W2")
    return rows


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    selftest = "--selftest" in sys.argv
    if not args:
        print(__doc__)
        return 2
    path = args[0]
    st = json.load(open(path, encoding="utf-8"))
    texts = build_texts(st)
    out_dir = os.path.dirname(os.path.abspath(path))
    jobs, skipped = [], []
    if selftest:
        jobs.append(("selftest", "word-counter", lambda t: len(t.split()) + 3, "fake counter, for testing the script only"))
    else:
        k = os.environ.get("ANTHROPIC_API_KEY")
        if k:
            jobs += [("anthropic", m, (lambda t, m=m, k=k: count_anthropic(m, t, k)), "vendor endpoint") for m in ANTHROPIC_MODELS]
        else:
            skipped.append("Anthropic: ANTHROPIC_API_KEY is not set")
        k = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
        if k:
            jobs += [("google", m, (lambda t, m=m, k=k: count_gemini(m, t, k)), "vendor endpoint") for m in GEMINI_MODELS]
        else:
            skipped.append("Google: GEMINI_API_KEY is not set")
        k = os.environ.get("OPENAI_API_KEY")
        if k:
            jobs += [("openai", m, (lambda t, m=m, k=k: count_openai(m, t, k)), "vendor endpoint") for m in OPENAI_MODELS]
        else:
            try:
                import tiktoken
                enc = tiktoken.get_encoding("o200k_base")
                jobs.append(("openai", "o200k_base (assumed for gpt-5.4 and gpt-5.4-mini)", lambda t: len(enc.encode(t)) + 0,
                             "local tiktoken, encoding ASSUMED, no message frame"))
            except Exception:
                skipped.append("OpenAI: OPENAI_API_KEY is not set, and the library tiktoken is not installed "
                               "or could not load its encoding file (pip install tiktoken, network needed once)")
    rows, problems = [], []
    for vendor, model, fn, how in jobs:
        print("counting with %s %s (%d texts) ..." % (vendor, model, len(texts)), flush=True)
        try:
            base = fn("a")
            for t in texts:
                if not selftest:
                    time.sleep(PAUSE)
                raw = fn(t["text"])
                rows.append([vendor, model, how, t["kind"], t["arm"], t["level"], t["pairs"], t["start"],
                             len(t["text"]), len(t["text"].split()), raw, raw - base + 1])
        except Exception as e:                      # one vendor failing must not lose the others
            problems.append("%s %s: %s" % (vendor, model, e))
            print("  FAILED: %s" % e)
    with open(os.path.join(out_dir, "token_counts.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["vendor", "model", "method", "kind", "arm", "level", "pairs", "start", "chars", "words", "tokens_raw", "tokens_net"])
        w.writerows(rows)
    L = ["Token counts of the Phase 3 note texts", ""]
    for s in skipped:
        L.append("SKIPPED  " + s)
    for p in problems:
        L.append("FAILED   " + p)
    models = []
    for r in rows:
        if (r[0], r[1]) not in models:
            models.append((r[0], r[1]))
    for vendor, model in models:
        mine = [r for r in rows if (r[0], r[1]) == (vendor, model)]
        get = lambda kind, arm, level, pairs, start="W1": next(
            (r[11] for r in mine if r[3:8] == [kind, arm, level, pairs, start]), None)
        L += ["", "%s %s (%s)" % (vendor, model, mine[0][2]) if mine else ""]
        if len(mine) < len(texts):
            L.append("  incomplete: %d of %d texts counted" % (len(mine), len(texts)))
            continue
        worst = 0.0
        for kind in ("note", "record"):
            for p in "abc":
                a, b = get(kind, "P1", "M4b", p), get(kind, "I1", "M4b", p)
                d = abs(a - b) / max(a, b); worst = max(worst, d)
                L.append("  %-6s one entry, pair %s: peer %d, impersonal %d, difference %.1f%%" % (kind, p, a, b, 100 * d))
            ds = []
            for order in itertools.permutations("abc"):
                o = "".join(order)
                a, b = get(kind, "P3", "M4b", o), get(kind, "I3", "M4b", o)
                ds.append((abs(a - b) / max(a, b), a, b))
            worst = max(worst, max(d[0] for d in ds))
            L.append("  %-6s three entries: peer %d to %d, impersonal %d to %d, largest difference %.1f%%"
                     % (kind, min(d[1] for d in ds), max(d[1] for d in ds), min(d[2] for d in ds), max(d[2] for d in ds),
                        100 * max(d[0] for d in ds)))
        ones = [get("note", arm, "M4b", p) for arm in ("P1", "I1") for p in "abc"]
        m = sum(ones) / len(ones)
        for p in "abc":
            x = get("note", "L1", "M4b", p)
            L.append("  filler %s: %d tokens against a one-entry mean of %.1f, difference %.1f%%" % (p, x, m, 100 * abs(x - m) / m))
        sym = all(get("note", arm, "M4b", p, "W1") == get("note", arm, "M4b", p, "W2") for arm in ("P1", "I1") for p in "abc")
        L.append("  start workspace W1 and W2 give the same counts: %s" % ("yes" if sym else "NO"))
        L.append("  largest peer against impersonal difference: %.1f%%" % (100 * worst))
    text = "\n".join(L) + "\n"
    with open(os.path.join(out_dir, "token_counts_summary.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print()
    print(text)
    print("Written: token_counts.csv and token_counts_summary.txt in %s" % out_dir)
    return 0


if __name__ == "__main__":
    sys.exit(main())
