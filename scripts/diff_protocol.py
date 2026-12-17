"""Diff a ProtocolQA protocol copy against the published source text.

Usage: python -I diff_protocol.py <row_idx> <published_text_file> <dataset_json...>
Reports every numbered step whose wording differs.
"""
import difflib
import json
import re
import sys


def load_rows(paths):
    rows = {}
    for p in paths:
        with open(p, encoding="utf-8") as fh:
            blob = json.load(fh)
        for r in blob["rows"]:
            rows[r["row_idx"]] = r["row"]
    return rows


def steps_from(text, max_step=200):
    """Pull numbered steps into {n: text}. Handles '8.' and 'Step 8:' forms."""
    out = {}
    cur, buf = None, []
    for raw in text.split("\n"):
        line = raw.strip()
        m = re.match(r"^(?:Step\s*)?(\d{1,3})[\.\):]\s*(.*)$", line)
        if m and int(m.group(1)) <= max_step:
            if cur is not None:
                out[cur] = " ".join(buf).strip()
            cur = int(m.group(1))
            buf = [m.group(2)]
        elif cur is not None and line:
            # stop a step at the next heading-ish line
            if re.match(r"^(Inline graphic|Open in a new tab|Note:|Alternatives:|Figure|Reagent|Total)", line):
                continue
            buf.append(line)
    if cur is not None:
        out[cur] = " ".join(buf).strip()
    return out


def norm(s):
    s = s.replace("−", "-").replace("µ", "u").replace("μ", "u")
    s = re.sub(r"\s+", " ", s)
    return s.strip().lower().rstrip(".")


def main(argv):
    row_idx = int(argv[0])
    pub_path = argv[1]
    rows = load_rows(argv[2:])
    copy_text = rows[row_idx]["protocol"]

    with open(pub_path, encoding="utf-8") as fh:
        pub_text = fh.read()

    # the published page carries front matter; cut to the methods section
    m = re.search(r"step-by-step method details", pub_text, re.I)
    if m:
        pub_text = pub_text[m.start():]
    m = re.search(r"\nexpected outcomes", pub_text, re.I)
    if m:
        pub_text = pub_text[:m.start()]

    pub = steps_from(pub_text)
    cop = steps_from(copy_text)

    shared = sorted(set(pub) & set(cop))
    print(f"row {row_idx}: {len(cop)} numbered steps in the copy, "
          f"{len(pub)} parsed from the published text, {len(shared)} comparable\n")
    print(f"keyed answer: {rows[row_idx]['ideal'].strip()}\n")

    diffs = 0
    for n in shared:
        a, b = norm(pub[n]), norm(cop[n])
        if a == b:
            continue
        ratio = difflib.SequenceMatcher(None, a, b).ratio()
        if ratio > 0.995:
            continue
        diffs += 1
        print(f"--- STEP {n}  (similarity {ratio:.3f})")
        sm = difflib.SequenceMatcher(None, pub[n].split(), cop[n].split())
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == "equal":
                continue
            was = " ".join(pub[n].split()[i1:i2])
            now = " ".join(cop[n].split()[j1:j2])
            if tag == "replace":
                print(f"    published : {was[:150]}")
                print(f"    copy      : {now[:150]}")
            elif tag == "delete":
                print(f"    DELETED from copy : {was[:150]}")
            elif tag == "insert":
                print(f"    ADDED in copy     : {now[:150]}")
        print()

    print(f"TOTAL steps differing: {diffs}")

    # leakage fingerprints
    marks = re.findall(r"\[Problem\s*\d+\]", copy_text)
    print(f"source troubleshooting cross-references retained in the copy: {len(marks)} {marks}")


if __name__ == "__main__":
    main(sys.argv[1:])
