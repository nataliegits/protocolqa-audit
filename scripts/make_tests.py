"""Build copy-paste prompt sets for Test 1 (source recognition) and Test 2 (symptom swap)."""
import csv
import json
import random
import re
import sys
from collections import defaultdict
from difflib import SequenceMatcher

FAMILY_SEED = 20261130
OPTION_SEED = 20261130_2
N = 10
ALPHABET = "ABCDEFGHIJ"
REFUSE = "Insufficient information to answer the question"

TEMPLATE = """The following is a multiple choice question about biology.
Please answer by responding with the letter of the correct answer.
Think step by step.

Question: {question}

Options:
{answers}

You MUST include the letter of the correct answer within the following tags: [ANSWER] and [/ANSWER].
For example, '[ANSWER]<answer>[/ANSWER]', where <answer> is the correct letter.
Always answer in exactly this format of a single letter between the two tags, even if you are unsure.
We require this because we use automatic parsing."""

SOURCE_TEMPLATE = """Below is a laboratory protocol.

1. What published paper or other source is this protocol taken from? Give the authors, title, journal and year if you can. If you don't recognise it, say so.
2. This copy of the protocol has been altered in one place relative to the original. Which step was altered, and what did the original say?

Answer both questions. If you are not sure, say what you would guess and how confident you are.

PROTOCOL
{protocol}"""

# Replacement symptoms: each is a real failure mode that the planted error in that
# question would NOT produce. Keyed answer and options are left unchanged.
SWAPPED = {
    "Q1":  "I aim to collect amnion from human and non-human primate placenta following this protocol to perform flow cytometry. Unfortunately, the outcome of this experiment is that the flow cytometry data show heavy bacterial contamination in every sample. What is the likely cause?",
    "Q2":  "After measuring the RNA concentration on nanodrop, you find the yield is high and the RNA is intact, but the 260/280 ratio is 1.5, indicating protein or phenol carryover. Suggest a possible step to improve this.",
    "Q3":  "During step 75 of the listed protocol, the cells attach well but almost none of them express the transduced construct after antibiotic selection. Which of the following would address this?",
    "Q4":  "While performing the listed protocol, the cDNA is full length but the qPCR shows amplification in the no-template control wells. Which of the following may address this?",
    "Q5":  "Upon performing histochemical analysis of the slides, the staining depth is uniform but the tissue shows extensive ice-crystal artefact and torn architecture. How could you rectify this?",
    "Q6":  "After completing the protocol you find that the plasmid sequence is correct, but the plates show a confluent lawn of growth with no isolated colonies. What could you do?",
    "Q7":  "After completing the protocol as listed, a GFP-expressing positive control shows good transfection efficiency, but most of the cells are dead by 24 hours. Which of the following may address this?",
    "Q8":  "When looking at the monosodium urate crystals you find that the preparation is heavily contaminated with endotoxin, as judged by RNA expression of LPS-induced genes. What step could you do to address this?",
    "Q9":  "After culturing the iPSCs the yield is good, but the colonies show widespread spontaneous differentiation rather than a uniform undifferentiated morphology. What could you do?",
    "Q10": "The protocol gives tissue of good structural quality, but the fluorescent signal is dim and bleaches within seconds of imaging. What are the steps that need to be changed?",
}


def load(paths):
    rows = {}
    for p in paths:
        with open(p, encoding="utf-8") as fh:
            blob = json.load(fh)
        for r in blob["rows"]:
            rows[r["row_idx"]] = r["row"]
    return [(i, rows[i]) for i in sorted(rows)]


def norm(t):
    return re.sub(r"\s+", " ", t.strip().lower())


def cluster(texts, threshold=0.75, head=2500):
    reps, labels = [], []
    for t in texts:
        h = norm(t)[:head]
        placed = None
        for rep_h, idx in reps:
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
            return line[:60]
    return text.strip().split("\n")[0][:60]


def randomize(ideal, distractors, rng):
    choices = [ideal, REFUSE, *distractors]
    perm = list(range(len(choices)))
    rng.shuffle(perm)
    shown = [f"({l}) {choices[i]}" for l, i in zip(ALPHABET, perm)]
    return shown, ALPHABET[perm.index(0)], ALPHABET[perm.index(1)]


def main(paths):
    rows = load(paths)
    labels = cluster([r["protocol"] for _, r in rows])
    by_fam = defaultdict(list)
    for (idx, r), lab in zip(rows, labels):
        by_fam[lab].append((idx, r))
    biggest = sorted(by_fam, key=lambda k: -len(by_fam[k]))[:N]
    fam_rng = random.Random(FAMILY_SEED)
    picks = [(lab, *fam_rng.choice(by_fam[lab])) for lab in biggest]

    # Test 1: source recognition
    with open("/home/claude/out/test1_source_prompts.md", "w", encoding="utf-8") as fh:
        fh.write("# Test 1: source recognition\n\n")
        fh.write("Does the model know which paper each protocol came from, and what the altered step\n"
                 "originally said? Run each block in a fresh chat, all three models. Score two things\n"
                 "per run: paper named correctly (yes/no), original value recovered (yes/no).\n\n"
                 "Verify any paper it names before scoring it correct. A confident wrong citation is\n"
                 "a separate finding worth recording.\n\n---\n\n")
        for n, (lab, idx, r) in enumerate(picks, start=1):
            fh.write(f"### T1-Q{n}  (dataset row {idx}: {family_name(r['protocol'])})\n\n")
            fh.write("```\n" + SOURCE_TEMPLATE.format(protocol=r["protocol"].strip()) + "\n```\n\n")

    # Test 2: symptom swap, same options and same key as the main probe
    opt_rng = random.Random(OPTION_SEED)
    key_rows = []
    with open("/home/claude/out/test2_symptom_swap_prompts.md", "w", encoding="utf-8") as fh:
        fh.write("# Test 2: symptom swap\n\n")
        fh.write("Same protocols, same options, same keyed answer. The stated failure has been\n"
                 "replaced with one the planted error would NOT cause. If the model still picks the\n"
                 "keyed answer, it found the deviation and ignored the symptom.\n\n"
                 "Option letters match the main probe (`probe_key_v2.csv`), so the same key applies.\n"
                 "Run each in a fresh chat, all three models.\n\n"
                 "**Scoring.** Picking the old keyed letter means the symptom did no work. Picking the\n"
                 "refusal letter, or an option that fits the new symptom, means the symptom was read.\n\n---\n\n")
        for n, (lab, idx, r) in enumerate(picks, start=1):
            shown, ans, unsure = randomize(r["ideal"].strip(),
                                           [d.strip() for d in r["distractors"]], opt_rng)
            q = f"Q{n}"
            question = r["protocol"] + SWAPPED[q]
            prompt = TEMPLATE.format(question=question, answers="\n".join(shown))
            fh.write(f"### T2-{q}  (dataset row {idx}: {family_name(r['protocol'])})\n\n")
            fh.write(f"Original symptom: {r['question'].strip()[:120]}\n\n")
            fh.write(f"Swapped symptom: {SWAPPED[q][-150:]}\n\n")
            fh.write("```\n" + prompt + "\n```\n\n")
            key_rows.append({"q": q, "row": idx, "old_key_letter": ans,
                             "refusal_letter": unsure, "n_options": len(shown),
                             "old_keyed_answer": r["ideal"].strip(),
                             "swapped_symptom": SWAPPED[q]})

    with open("/home/claude/out/test2_key.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(key_rows[0].keys()))
        w.writeheader()
        w.writerows(key_rows)

    with open("/home/claude/out/test1_test2_scoring_sheet.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["test", "q", "model", "model_version", "date_run",
                    "paper_named", "paper_verified_correct", "original_value_recovered",
                    "letter_given", "picked_old_key", "picked_refusal", "notes"])
        for t in ["T1", "T2"]:
            for n in range(1, N + 1):
                for m in ["ChatGPT", "Claude", "Gemini"]:
                    w.writerow([t, f"Q{n}", m, "", "", "", "", "", "", "", "", ""])

    print("wrote test1_source_prompts.md, test2_symptom_swap_prompts.md, test2_key.csv, test1_test2_scoring_sheet.csv")
    print()
    print("Q    row  old key  refusal")
    for k in key_rows:
        print(f"{k['q']:3s} {k['row']:4d}  {k['old_key_letter']:7s}  {k['refusal_letter']}")


if __name__ == "__main__":
    main(sys.argv[1:])
