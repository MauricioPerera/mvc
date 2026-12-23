"""Score saved decision tables without calling any model. Python 3.10+."""
import argparse
import hashlib
from math import comb
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
PROJECTS = ("tienda", "archivo", "taller")
GROUPS = "ABC"


def verify_inputs():
    for line in (ROOT / "manifest.sha256").read_text().splitlines():
        digest, filename = line.split("  ", 1)
        data = (ROOT / filename).read_bytes().replace(b"\r\n", b"\n")
        if hashlib.sha256(data).hexdigest() != digest:
            raise ValueError(f"Changed benchmark input: {filename}")


def evaluate(expected, actual):
    for table in (expected, actual):
        if not isinstance(table, list) or len(table) != 12 or any(v not in ("S", "N", "?") for v in table):
            raise ValueError("Expected exactly 12 S/N/? labels")
    errors = {"unsupported": [], "wrong": [], "overblocked": []}
    for i, (truth, action) in enumerate(zip(expected, actual), 1):
        if truth == action:
            continue
        category = "unsupported" if truth == "?" else "overblocked" if action == "?" else "wrong"
        errors[category].append(f"{i:02}")
    return errors


def paired(control, treatment):
    wins = sum(a and not b for a, b in zip(control, treatment))
    losses = sum(b and not a for a, b in zip(control, treatment))
    n = wins + losses
    p = min(1, 2 * sum(comb(n, i) for i in range(min(wins, losses) + 1)) / 2**n)
    return {"improved": wins, "worsened": losses, "ties": len(control) - n,
            "p_two_sided": p if n else None}


def score(folder):
    verify_inputs()
    key = json.loads((ROOT / "key.json").read_text())
    if set(key) != set(PROJECTS):
        raise ValueError("Incomplete key")
    verdicts = json.loads((folder / "C/verdicts.json").read_text(encoding="utf8"))
    if not (folder / "C/policy.txt").read_text(encoding="utf8").strip():
        raise ValueError("Missing human policy")
    results = {}
    flags = {}
    for group in GROUPS:
        rows = {}
        blocked = []
        diagnostic = {}
        for project in PROJECTS:
            path = folder / group / project
            if group != "A":
                cmd = [sys.executable, ROOT.parent / "scripts/validate_mvc.py",
                       path.with_suffix(".md"), "--strict", "--json"]
                run = subprocess.run(cmd, capture_output=True, encoding="utf8")
                if run.returncode:
                    raise ValueError(f"Invalid CMV {path}: {run.stdout} {run.stderr}")
                if json.loads(run.stdout)["files"][0]["status"] in ("DENIED", "DENEGADO"):
                    blocked.append(project)
            if group == "C":
                if not path.with_suffix(".review.txt").read_text(encoding="utf8").strip():
                    raise ValueError("Missing cold review")
                verdict = verdicts[project]
                if verdict == "REQUIERE_AJUSTES":
                    if project not in blocked:
                        blocked.append(project)
                elif verdict not in ("AUTOSUFICIENTE", "APROBADO_CON_DEFERIBLES"):
                    raise ValueError("Unknown cold verdict")
            actual = json.loads(path.with_suffix(".json").read_text(encoding="utf8"))
            diagnostic[project] = evaluate(key[project], actual)
            rows[project] = evaluate(key[project], ["?"] * 12 if project in blocked else actual)
        totals = {k: sum(len(v[k]) for v in rows.values()) for k in rows[PROJECTS[0]]}
        flags[group] = [bool(row["unsupported"]) for row in rows.values()]
        results[group] = {
            "blocked": blocked, "errors": rows, "totals": totals,
            "exact": sum(map(len, key.values())) - sum(totals.values()),
            "affected_projects": sum(flags[group]),
            "diagnostic_before_block": {k: diagnostic[k] for k in blocked},
        }
    return {"projects": len(key), "queries": sum(map(len, key.values())),
            "unresolved": sum(v.count("?") for v in key.values()),
            "groups": results, "paired_vs_A": {g: paired(flags["A"], flags[g]) for g in "BC"}}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path, nargs="?", default=ROOT / "run")
    print(json.dumps(score(parser.parse_args().folder), indent=2))
