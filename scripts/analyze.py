import csv
import json
import re
import sys
from collections import Counter
from difflib import SequenceMatcher


def load(paths):
    rows = {}
    for p in paths:
        with open(p, encoding="utf-8") as fh:
            blob = json.load(fh)
        for r in blob["rows"]:
            rows[r["row_idx"]] = r["row"]
        total = blob.get("num_rows_total")
    return [rows[i] for i in sorted(rows)], total


def norm(text):
    return re.sub(r"\s+", " ", text.strip().lower())


def cluster(texts, threshold=0.75, head=2500):
    """Group protocol texts into families; mutation variants land together."""
    reps = []          # list of (representative_normalized_head, family_index)
    labels = []
    for t in texts:
        h = norm(t)[:head]
        placed = None
        for rep_h, idx in reps:
            if SequenceMatcher(None, rep_h, h).quick_ratio() < threshold:
                continue
            if SequenceMatcher(None, rep_h, h).ratio() >= threshold:
                placed = idx
                break
        if placed is None:
            placed = len(reps)
            reps.append((h, placed))
        labels.append(placed)
    return labels


def family_name(text):
    for line in text.strip().split("\n"):
        line = line.strip()
        if line and not re.match(r"^(step\s*\d|\d+\.|[a-z]\.)", line, re.I):
            return line[:70]
    return text.strip().split("\n")[0][:70]


def steps_in(answer):
    return sorted(set(int(m) for m in re.findall(r"step\s*#?\s*(\d{1,3})", answer, re.I)))


def ideal_phrase(ideal):
    """Strip the 'In Step N,' scaffolding to get the substantive fix."""
    s = re.sub(r"^\s*(in|after|between|before)\s+steps?\s*[\d\s,\+and]*[:,]?\s*", "", ideal, flags=re.I)
    return s.strip().rstrip(".").strip()


def main(paths):
    rows, total = load(paths)
    print(f"rows loaded: {len(rows)}   num_rows_total reported: {total}")
    print(f"subtasks: {Counter(r['subtask'] for r in rows)}")
    print()

    protocols = [r["protocol"] for r in rows]

    exact = len(set(norm(p) for p in protocols))
    print(f"distinct protocol TEXTS (each mutation = its own text): {exact}")

    labels = cluster(protocols)
    fams = Counter(labels)
    print(f"distinct protocol FAMILIES (variants grouped): {len(fams)}")
    print()

    names = {}
    for lab, p in zip(labels, protocols):
        names.setdefault(lab, family_name(p))

    print("questions per family:")
    for lab, n in fams.most_common():
        print(f"  {n:2d}  {names[lab]}")
    print()

    print(f"family size distribution: {dict(sorted(Counter(fams.values()).items()))}")
    print()

    opts = Counter(len(r["distractors"]) + 1 for r in rows)
    print(f"option counts (ideal + distractors): {dict(sorted(opts.items()))}")
    print()

    lens = sorted(len(p) for p in protocols)
    print(f"protocol length chars: min {lens[0]}  median {lens[len(lens)//2]}  max {lens[-1]}")
    print()

    # questions whose keyed fix already appears verbatim in the protocol
    suspect = []
    for r in rows:
        phrase = ideal_phrase(r["ideal"])
        if len(phrase) < 12:
            continue
        if norm(phrase) in norm(r["protocol"]):
            suspect.append((r["id"], r["ideal"][:80]))
    print(f"keyed fix already present verbatim in its protocol: {len(suspect)}")
    for sid, txt in suspect:
        print(f"  {sid[:8]}  {txt}")
    print()

    # questions whose keyed step number is absent from the protocol
    missing = []
    for r in rows:
        want = steps_in(r["ideal"])
        if not want:
            continue
        present = set(int(m) for m in re.findall(r"(?:^|\n)\s*(?:step\s*)?(\d{1,3})[\.\):\s]", r["protocol"], re.I))
        gone = [s for s in want if s not in present]
        if gone:
            missing.append((r["id"], gone, r["ideal"][:70]))
    print(f"keyed step number not found in protocol: {len(missing)}")
    for sid, gone, txt in missing[:15]:
        print(f"  {sid[:8]}  missing {gone}  {txt}")

    out = "/home/claude/out/protocolqa_108.csv"
    with open(out, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["row", "id", "family_id", "family_name", "question", "ideal",
                    "n_options", "steps_referenced", "fix_already_in_protocol",
                    "protocol_chars", "distractors"])
        for i, (r, lab) in enumerate(zip(rows, labels)):
            phrase = ideal_phrase(r["ideal"])
            already = len(phrase) >= 12 and norm(phrase) in norm(r["protocol"])
            w.writerow([i, r["id"], lab, names[lab], r["question"], r["ideal"],
                        len(r["distractors"]) + 1,
                        " ".join(str(s) for s in steps_in(r["ideal"])),
                        "YES" if already else "",
                        len(r["protocol"]),
                        " || ".join(r["distractors"])])
    print(f"\nwrote {out}")


if __name__ == "__main__":
    main(sys.argv[1:])
