"""Rebuild the hand probe using LAB-Bench's exact prompt template and option mechanics.

Faithful to labbench/zero_shot.py MCQ_INSTRUCT_TEMPLATE, labbench/utils.py
randomize_choices, and ProtocolQA/task.py (protocol prepended to question).
"""
import csv
import json
import random
import re
import sys
from collections import defaultdict
from difflib import SequenceMatcher

FAMILY_SEED = 20261130      # same as v1, so the same 10 questions are picked
OPTION_SEED = 20261130_2    # separate stream for option order
N_FAMILIES = 10
ALPHABET = "ABCDEFGHIJ"
REFUSE_CHOICE = "Insufficient information to answer the question"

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


def randomize_choices(ideal, distractors, rng):
    """Mirror labbench.utils.randomize_choices."""
    choices = [ideal, REFUSE_CHOICE, *distractors]
    perm = list(range(len(choices)))
    rng.shuffle(perm)
    shown = [f"({letter}) {choices[i]}" for letter, i in zip(ALPHABET, perm)]
    return shown, ALPHABET[perm.index(0)], ALPHABET[perm.index(1)]


def main(paths):
    rows = load(paths)
    labels = cluster([r["protocol"] for _, r in rows])

    by_fam = defaultdict(list)
    for (idx, r), lab in zip(rows, labels):
        by_fam[lab].append((idx, r))

    biggest = sorted(by_fam, key=lambda k: -len(by_fam[k]))[:N_FAMILIES]
    fam_rng = random.Random(FAMILY_SEED)
    picks = [(lab, *fam_rng.choice(by_fam[lab]), len(by_fam[lab])) for lab in biggest]

    opt_rng = random.Random(OPTION_SEED)
    blocks, key = [], []
    for n, (lab, idx, r, famsize) in enumerate(picks, start=1):
        shown, answer_letter, unsure_letter = randomize_choices(
            r["ideal"].strip(), [d.strip() for d in r["distractors"]], opt_rng
        )
        # ProtocolQA/task.py: input.question = protocol + question
        question = r["protocol"] + r["question"]
        prompt = TEMPLATE.format(question=question, answers="\n".join(shown))

        blocks.append(
            f"### Q{n}  (dataset row {idx}, family {lab}: {family_name(r['protocol'])})\n\n"
            f"{famsize} of the 108 questions come from this protocol family.\n\n"
            "```\n" + prompt + "\n```\n"
        )
        key.append({
            "q": f"Q{n}", "row": idx, "id": r["id"], "family": lab,
            "family_name": family_name(r["protocol"]), "family_size": famsize,
            "correct_letter": answer_letter, "unsure_letter": unsure_letter,
            "n_options": len(shown), "ideal": r["ideal"].strip(),
        })

    with open("/home/claude/out/probe_prompts_v2.md", "w", encoding="utf-8") as fh:
        fh.write("# ProtocolQA hand probe v2: prompt matched to LAB-Bench\n\n")
        fh.write(
            "Each block reproduces LAB-Bench's own MCQ prompt: the instruction wording from\n"
            "`labbench/zero_shot.py`, chain-of-thought on (their default), the protocol\n"
            "prepended to the question as `ProtocolQA/task.py` does, options formatted\n"
            "`(A) ...` with the refusal choice shuffled in among the distractors as\n"
            "`labbench/utils.py` does.\n\n"
            "Run each block in a fresh chat with tools and web search off. No follow-ups.\n"
            "Record the letter inside the [ANSWER] tags. Answers are in probe_key_v2.csv;\n"
            "do not open it until every run is logged.\n\n---\n\n"
        )
        fh.write("\n".join(blocks))

    with open("/home/claude/out/probe_key_v2.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(key[0].keys()))
        w.writeheader()
        w.writerows(key)

    with open("/home/claude/out/probe_scoring_sheet_v2.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["q", "model", "model_version", "date_run", "letter_given",
                    "correct", "unsure", "reasoning_one_line", "notes"])
        for k in key:
            for model in ["Claude", "ChatGPT", "Gemini"]:
                w.writerow([k["q"], model, "", "", "", "", "", "", ""])

    print("Q   row  options  correct  unsure  family")
    for k in key:
        print(f"{k['q']:3s} {k['row']:4d} {k['n_options']:7d}  "
              f"{k['correct_letter']:7s} {k['unsure_letter']:6s}  {k['family_name']}")


if __name__ == "__main__":
    main(sys.argv[1:])
