"""Diff dataset copies of one protocol family against the published source.
Classifies each step change as substantive, citation-stripping, or formatting."""
import difflib, json, re, sys

NOISE = re.compile(r"(Timing:.*?$|Pause Point.*?$|Open in a new tab|Inline graphic)", re.I | re.M)
ARTIFACT = re.compile(r"(pen in a new tab|Inline graphic|In this section, we describe|CRITICAL:|Note:|Alternatives:|Optional:|Troubleshooting)", re.I)
CITE_SPAN = re.compile(
    r"(https?://\S+|\(?\s*(?:downloadable\s+)?from\s+zenodo[^)]*\)?|zenodo\.org\S*|"
    r"\(refer to step \d+ of [^)]*\)|\(?see the troubleshooting section[^)]*\)?|"
    r"\(?\s*problem \d+\s*\)?|\(figures?\s*s?\d+[a-z]?\s*\)|\(tables?\s*s?\d+[a-z]?\s*\)|"
    r"figures?\s*s?\d+\s*[a-z]?|\(?downloadable from[^)]*\)?)", re.I)

def load(paths):
    rows = {}
    for p in paths:
        for r in json.load(open(p, encoding="utf-8"))["rows"]:
            rows[r["row_idx"]] = r["row"]
    return rows

def norm(s):
    s = NOISE.sub(" ", s)
    for a, b in (("−","-"),("µ","u"),("μ","u"),("’","'"),
                 ("–","-"),("—","-"),("°","deg")):
        s = s.replace(a, b)
    s = re.sub(r"([a-z])\.([A-Z0-9])", r"\1. \2", s)
    return re.sub(r"\s+", " ", s).strip().lower().rstrip(".")

def squash(s):
    """formatting-insensitive: only alphanumerics"""
    return re.sub(r"[^a-z0-9]", "", norm(s))

def strip_cite(s):
    return re.sub(r"\s+", " ", CITE_SPAN.sub(" ", s)).strip()

def steps_from(text, limit=200):
    out, cur, buf = {}, None, []
    for raw in text.split("\n"):
        line = raw.strip()
        m = re.match(r"^(?:Step\s*)?(\d{1,3})[\.\):]\s*(.*)$", line)
        if m and int(m.group(1)) <= limit:
            if cur is not None: out[cur] = " ".join(buf)
            cur, buf = int(m.group(1)), [m.group(2)]
        elif cur is not None and line:
            buf.append(line)
    if cur is not None: out[cur] = " ".join(buf)
    return out

def published(path):
    t = open(path, encoding="utf-8").read()
    m = re.search(r"step-by-step method details", t, re.I)
    if m: t = t[m.start():]
    m = re.search(r"\nexpected outcomes", t, re.I)
    if m: t = t[:m.start()]
    return steps_from(t)

def family(rows, seed, thresh=0.72):
    ref = norm(rows[seed]["protocol"])[:2500]
    return sorted(i for i, r in rows.items()
                  if difflib.SequenceMatcher(None, ref, norm(r["protocol"])[:2500]).ratio() >= thresh)

def classify(a, b):
    """Return 'same' | 'format' | 'cite' | 'sub' for one step pair, plus the readable diff."""
    if norm(a) == norm(b): return "same", ""
    if squash(a) == squash(b): return "format", ""
    ca, cb = strip_cite(a), strip_cite(b)
    if squash(ca) == squash(cb): return "cite", ""
    bits = []
    sm = difflib.SequenceMatcher(None, ca.split(), cb.split())
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal": continue
        was = " ".join(ca.split()[i1:i2]); now = " ".join(cb.split()[j1:j2])
        if squash(was) == squash(now): continue
        if ARTIFACT.search(was) or ARTIFACT.search(now): continue
        bits.append(f"'{was[:70]}' -> '{now[:70]}'")
    if not bits: return "format", ""
    return "sub", " ; ".join(bits)

def main(argv):
    rows, pub = load(argv[2:]), published(argv[0])
    fam = family(rows, int(argv[1]))
    print(f"family: {len(fam)} questions -> {fam}\n")
    summary = []
    for idx in fam:
        cop = steps_from(rows[idx]["protocol"])
        subs = []
        for n in sorted(set(pub) & set(cop)):
            kind, txt = classify(pub[n], cop[n])
            if kind == "sub": subs.append((n, txt))
        key = rows[idx]["ideal"].strip()
        km = re.search(r"step\s*(\d{1,3})", key, re.I)
        kstep = int(km.group(1)) if km else None
        summary.append((idx, subs, kstep))
    for idx, subs, kstep in summary:
        altered = [n for n, _ in subs]
        if kstep is None: note = "  (key cites no step number)"
        elif kstep in altered: note = ""
        else: note = f"  <-- KEY CITES STEP {kstep}, WHICH IS UNALTERED"
        print(f"=== row {idx}  |  {len(subs)} substantive change(s) at steps {altered}{note}")
        print(f"    KEY: {rows[idx]['ideal'].strip()[:130]}")
        for n, txt in subs:
            mark = "KEYED  " if n == kstep else "unkeyed"
            print(f"    [{mark}] step {n}: {txt[:200]}")
        print()
    n = len(summary)
    one = [s[0] for s in summary if len(s[1]) == 1]
    multi = [(s[0], len(s[1])) for s in summary if len(s[1]) > 1]
    zero = [s[0] for s in summary if len(s[1]) == 0]
    nokey = [s[0] for s in summary if s[2] is not None and s[2] not in [n for n, _ in s[1]]]
    nostep = [s[0] for s in summary if s[2] is None]
    print("---- summary ----")
    print(f"questions in family                      : {n}")
    print(f"exactly 1 substantive altered step        : {len(one)}  {one}")
    print(f"more than 1 substantive altered step      : {len(multi)}  {multi}")
    print(f"zero substantive altered steps            : {len(zero)}  {zero}")
    print(f"key cites a step that is unaltered        : {len(nokey)}  {nokey}")
    print(f"key cites no step number                  : {len(nostep)}  {nostep}")
    print(f"mean substantive altered steps/question   : {sum(len(s[1]) for s in summary)/n:.2f}")
    print(f"unkeyed substantive alterations (total)   : {sum(len([1 for q,_ in s[1] if q != s[2]]) for s in summary)}")

if __name__ == "__main__":
    main(sys.argv[1:])
