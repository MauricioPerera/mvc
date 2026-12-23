"""Replay the paired interview and prepare anonymized batches for annotation."""
import hashlib
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CASES = ("becas", "devoluciones", "reparto")
ARMS = ("actual", "experimental")


def verify(root):
    manifests = ("frozen.sha256", "shared.sha256", "questions.sha256")
    for line in (line for name in manifests for line in (root / name).read_text().splitlines()):
        digest, filename = line.split("  ", 1)
        content = (root / filename).read_bytes().replace(b"\r\n", b"\n")
        if hashlib.sha256(content).hexdigest() != digest:
            raise ValueError(f"Input changed: {filename}")


def batch(root, rules):
    rng = random.Random(803)
    questions = []
    topics = {}
    for case in CASES:
        ids = list(range(10))
        rng.shuffle(ids)
        topics[case] = ids
        for arm in ARMS:
            lines = (root / case / f"{arm}.txt").read_text(encoding="utf8").splitlines()
            if len(lines) != 5 or any(not 1 <= len(q.split()) <= 25 for q in lines):
                raise ValueError(f"Invalid questions in {case}/{arm}")
            questions.extend((case, arm, i, line) for i, line in enumerate(lines))
    rng.shuffle(questions)
    text = []
    for case in CASES:
        text.append(case)
        text.extend(f"{j+1}. {rules[case][i][0]}" for j, i in enumerate(topics[case]))
    text.extend(f"Q{j+1} {case} {q}" for j, (case, _, _, q) in enumerate(questions))
    return questions, topics, "\n".join(text)


def load_rules(text):
    rules = {k: [] for k in CASES}
    for line in text.splitlines():
        case, topic, response = line.split("|")
        rules[case].append((topic, response))
    if any(len(rows) != 10 for rows in rules.values()):
        raise ValueError("Incomplete rulebook")
    return rules


def replay(root=ROOT):
    verify(root)
    rules = load_rules((root / "rules.txt").read_text(encoding="utf8"))
    questions, topics, _ = batch(root, rules)
    labels = json.loads((root / "ratings.json").read_text())
    results = {}
    for judge in ("primary", "secondary"):
        ids = labels[judge]
        if len(ids) != len(questions) or any(type(n) is not int or not 0 <= n <= 10 for n in ids):
            raise ValueError("Expected one rating 0..10 per question")
        rows = {}
        for (case, arm, i, _), n in zip(questions, ids):
            rule = topics[case][n-1]+1 if n else 0
            rows.setdefault((case, arm), [0]*5)[i] = rule
        results[judge] = {}
        for arm in ARMS:
            entries = {}
            for case in CASES:
                matched = rows[case, arm]
                found = set(matched) - {0}
                entries[case] = dict(ids=matched, coverage=len(found), critical=len(found & {1,2,3,4}),
                                     unmatched=matched.count(0))
            totals = {k: sum(v[k] for v in entries.values()) for k in ("coverage","critical","unmatched")}
            results[judge][arm] = dict(cases=entries, totals=totals)
    results["agreement"] = sum(a == b for a,b in zip(labels["primary"], labels["secondary"]))
    return results


def transcript():
    data = replay()
    rules = load_rules((ROOT / "rules.txt").read_text(encoding="utf8"))
    output = ["# Respuestas del cliente simulado", ""]
    for case in CASES:
        for arm in ARMS:
            output.extend([f"## {case.capitalize()} · {arm}", ""])
            questions = (ROOT / case / f"{arm}.txt").read_text(encoding="utf8").splitlines()
            ids = data["primary"][arm]["cases"][case]["ids"]
            for question, n in zip(questions, ids):
                reply = rules[case][n-1][1] if n else "Sin una regla específica en el catálogo."
                output.extend([f"**{question}**", "", reply, ""])
    return "\n".join(output)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--show", choices=["ratings", "interview", "results"], default="results")
    args = parser.parse_args()
    if args.show == "ratings":
        print((ROOT / "rubric.txt").read_text(encoding="utf8").strip())
        print(batch(ROOT, load_rules((ROOT / "rules.txt").read_text(encoding="utf8")))[2])
    elif args.show == "interview":
        print(transcript(), end="")
    else:
        print(json.dumps(replay(), indent=2))
