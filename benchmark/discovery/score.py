"""Recompute metrics from archived transcripts and human-readable annotations."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CRITICAL = {3, 8, 9, 10, 15, 18}


def read(path):
    return path.read_text(encoding="utf8")


def evaluate(folder=ROOT):
    raw = read(folder / "rules.txt")
    if hashlib.sha256(raw.encode()).hexdigest() != read(folder / "rules.sha256").split()[0]:
        raise ValueError("Changed rulebook")
    rules = {}
    for line in raw.splitlines():
        number, trigger, answer = line.split("|")
        rules[int(number)] = answer
    if set(rules) != set(range(1, 21)):
        raise ValueError("Missing rules")
    result = {}
    for group in "ABC":
        run = folder / group
        audit = json.loads(read(run / "labels.json"))
        seen = set()
        progress = []
        lengths = []
        for n in range(1, 4):
            questions = [q for q in read(run / f"q{n}.txt").splitlines() if q.strip()]
            matches = audit["rounds"][n-1]
            if len(questions) != 4 or len(matches) != 4:
                raise ValueError("Invalid interview length")
            expected = []
            for i, (question, ids) in enumerate(zip(questions, matches), 1):
                lengths.append(len(question.split()))
                if lengths[-1] > 30 or len(ids) > 2 or len(set(ids)) != len(ids):
                    raise ValueError(f"Invalid question {group}/{n}/{i}")
                message = " ".join(rules[k] for k in ids) or "Sin otra decisión para esa pregunta."
                expected.append(f"{i}. {message}")
                seen.update(ids)
            if read(run / f"a{n}.txt").splitlines() != expected:
                raise ValueError(f"Transcript mismatch {group}/{n}")
            progress.append(len(seen))
        partial = set(audit["partial_or_absent"])
        if not partial <= seen:
            raise ValueError("Retention applies to disclosed rules only")
        # Sensitivity only. Never use retrospective activations as actual disclosures.
        check = [ids for row in audit["blind_check"] for ids in row]
        actual = [ids for row in audit["rounds"] for ids in row]
        if len(check) != len(actual):
            raise ValueError("Incomplete blind check")
        result[group] = dict(blind_coverage=len(set().union(*check)),
                             exact_agreement=sum(a == b for a, b in zip(actual, check)),
                             cumulative=progress, final_gain=progress[2]-progress[1],
                             disclosed=sorted(seen), missing=sorted(set(rules)-seen),
                             critical=sorted(CRITICAL & seen), retained=sorted(seen-partial),
                             invented=len(audit["unsupported_claims"]), question_words=sum(lengths))
    return result


if __name__ == "__main__":
    print(json.dumps(evaluate(), indent=2))
