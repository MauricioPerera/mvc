"""Replay trusted Python submissions. The child process is not a security sandbox."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
PROJECTS = ("credito", "turnos", "portes")
ERRORS = ("unsupported", "wrong", "abstain", "contract")
CHILD = """
import json,runpy,sys,copy
solve = runpy.run_path(sys.argv[1])['solve']
answers = []
for x in json.load(sys.stdin):
    old = copy.deepcopy(x)
    try:
        answer = solve(x)
        if old != x or (answer is not None and type(answer) is not int):
            answer = "contract"
    except Exception as exc:
        answer = type(exc).__name__
    answers.append(answer)
print(json.dumps(answers))
"""


def verify():
    for line in (ROOT / "frozen.sha256").read_text().splitlines():
        digest, name = line.split("  ", 1)
        content = (ROOT / name).read_bytes().replace(b"\r\n", b"\n")
        if hashlib.sha256(content).hexdigest() != digest:
            raise ValueError(f"Changed input or oracle: {name}")


def classify(expected, actual):
    if actual is not None and type(actual) is not int:
        return "contract"
    if actual == expected:
        return "correct"
    if actual is None:
        return "abstain"
    if expected is None:
        return "unsupported"
    return "wrong"


def execute(path, inputs):
    try:
        result = subprocess.run([sys.executable, "-I", "-B", "-c", CHILD, path],
                                input=json.dumps(inputs), capture_output=True,
                                encoding="utf8", timeout=10, check=True)
        answers = json.loads(result.stdout)
    except (subprocess.SubprocessError, ValueError) as exc:
        return [type(exc).__name__] * len(inputs)
    if not isinstance(answers, list) or len(answers) != len(inputs):
        return ["contract"] * len(inputs)
    return answers


def replay(folder=ROOT):
    verify()
    import runpy
    oracle = runpy.run_path(str(ROOT / "oracle.py"))
    report = {}
    for project in PROJECTS:
        vectors = list(oracle[project]())
        inputs = [v[0] for v in vectors]
        if len({json.dumps(x, sort_keys=True) for x in inputs}) != len(inputs):
            raise ValueError("Repeated input")
        report[project] = {"size": len(inputs), "pending": sum(y is None for _, y in vectors)}
        for arm in "ABC":
            path = folder / arm / project
            if arm != "A":
                cmd = [sys.executable, ROOT.parents[1] / "scripts/validate_mvc.py",
                       path.with_suffix(".md"), "--strict", "--json"]
                check = subprocess.run(cmd, capture_output=True, encoding="utf8", check=True)
                status = json.loads(check.stdout)["files"][0]["status"]
            else:
                status = None
            actual = execute(path.with_suffix(".py"), inputs)
            counts = dict.fromkeys((*ERRORS, "correct"), 0)
            examples = {}
            for (x, y), output in zip(vectors, actual):
                kind = classify(y, output)
                counts[kind] += 1
                if kind != "correct":
                    examples.setdefault(kind, {"input": x, "expected": y, "actual": output})
            report[project][arm] = dict(status=status, counts=counts, examples=examples)
    totals = {}
    for arm in "ABC":
        rows = [report[p][arm]["counts"] for p in PROJECTS]
        totals[arm] = {key: sum(r[key] for r in rows) for key in rows[0]}
        totals[arm]["affected_projects"] = sum(r["unsupported"] > 0 for r in rows)
    return dict(projects=report, totals=totals)


if __name__ == "__main__":
    print(json.dumps(replay(Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT), indent=2))
