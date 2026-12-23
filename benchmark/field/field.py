"""Prepare interview rounds and replay paired comparisons without model calls."""
import itertools
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RUN = ROOT / "runs"
CASES = "icamtr"
MODELS = ("astra", "sol")
ARMS = ("stable", "candidate")
AUTHORS = ("ic", "am", "tr")


def load(file):
    return json.loads(file.read_text(encoding="utf8"))


def save(file, value):
    file.parent.mkdir(exist_ok=True, parents=True)
    file.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf8")


def casebook():
    cases = {k: load(ROOT / "cases" / (k + ".json")) for k in CASES}
    for k, case in cases.items():
        if len(case["rules"]) != 16 or any(len(v) != 2 for v in case["rules"]):
            raise ValueError(k)
    return cases


def streams(n):
    return [m + ("_" + a if a else "") for m in MODELS
            for a in (ARMS if n == 3 else ("",))]


def batch(n):
    rows = []
    for stream in streams(n):
        data = load(RUN / stream / f"q{n}.json")
        if set(data) != set(CASES):
            raise ValueError(stream)
        for k in CASES:
            if len(data[k]) != 4 or any(not 0 < len(q.split()) <= 30 for q in data[k]):
                raise ValueError((stream, k, data[k]))
            rows.extend((stream, k, i, q) for i,q in enumerate(data[k]))
    random.Random(7110 + n).shuffle(rows)
    return {k:[r for r in rows if r[1] == k] for k in CASES}


def prepare(n):
    rows = batch(n)
    for pair in AUTHORS:
        save(RUN / "client" / f"{pair}{n}.json", {k:[x[3] for x in rows[k]] for k in pair})


def answers(n, write=False):
    rows = batch(n)
    cases = casebook()
    ids = {s:{k:[None]*4 for k in CASES} for s in streams(n)}
    for pair in AUTHORS:
        data = load(RUN / "client" / f"{pair}{n}.json")
        labels = load(RUN / "client" / f"{pair}{n}.labels.json")
        for k in pair:
            if data[k] != [r[3] for r in rows[k]] or len(labels[k]) != len(rows[k]):
                raise ValueError((pair, n, k))
            for (stream, _, i, _), num in zip(rows[k], labels[k]):
                if type(num) is not int or not 0 <= num <= 16:
                    raise ValueError(num)
                ids[stream][k][i] = num
    for stream, items in ids.items():
        target = RUN / stream / f"a{n}.json"
        reply = {k:[cases[k]["rules"][num-1][1] if num else "Sin decisión para esa pregunta."
                    for num in nums] for k,nums in items.items()}
        if write:
            save(target, reply)
        elif load(target) != reply:
            raise ValueError(target)
    return ids


def aggregate(observed):
    effects = []
    report = {}
    for model in MODELS:
        report[model] = {}
        for arm in ARMS:
            rows = {}
            for k in CASES:
                first = set(observed[0][model][k]) - {0}
                prior = (first | set(observed[1][model][k])) - {0}
                last = observed[2][model+"_"+arm][k]
                total = (prior | set(last)) - {0}
                gain = total-prior
                rows[k] = dict(first=len(first), prior=len(prior), added=len(gain),
                               gained_ids=sorted(gain), final=len(total),
                               critical=len(total & {1,2,3,4}),
                               critical_added=len(gain & {1,2,3,4}),
                               unmatched=last.count(0), repeated=4-len(gain)-last.count(0))
            totals = {key:sum(r[key] for r in rows.values()) for key in rows[CASES[0]]
                      if key != "gained_ids"}
            report[model][arm] = dict(cases=rows, totals=totals)
    for case in CASES:
        effects.append(sum(report[m]["candidate"]["cases"][case]["added"]
                           - report[m]["stable"]["cases"][case]["added"]
                           for m in MODELS)/len(MODELS))
    extreme = sum(abs(sum(v*s for v,s in zip(effects, signs))) >= abs(sum(effects))
                  for signs in itertools.product([-1,1], repeat=len(effects)))
    return dict(models=report, differences=dict(zip(CASES,effects)),
                mean_difference=sum(effects)/len(effects), p_two_sided=extreme/2**len(effects))


def replay():
    import hashlib
    for line in (ROOT/"frozen.sha256").read_text().splitlines():
        digest, name = line.split("  ", 1)
        content = (ROOT/name).read_bytes().replace(b"\r\n", b"\n")
        if hashlib.sha256(content).hexdigest() != digest:
            raise ValueError(name)
    return aggregate([answers(n) for n in (1,2,3)])


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("stage", choices=["prepare","answers","score"], default="score", nargs="?")
    parser.add_argument("round", type=int, choices=[1,2,3], nargs="?")
    args = parser.parse_args()
    if args.stage != "score" and not args.round:
        parser.error("Specify round 1, 2 or 3")
    if args.stage == "prepare":
        prepare(args.round)
    elif args.stage == "answers":
        answers(args.round, write=True)
    else:
        print(json.dumps(replay(), indent=2))
