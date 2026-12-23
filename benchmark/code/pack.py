"""Emit a standalone UTF-8 prompt for a fresh, tool-free session."""
import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]


def read(path):
    return path.read_text(encoding="utf8")


def pack(stage, group, project, run):
    inputs = ROOT / "inputs"
    if stage == "write":
        if group == "A":
            raise ValueError("Group A uses raw sources")
        parts = [read(REPO / "docs/SPEC-v2.0.md"), read(REPO / "templates/cmv.es.md")]
        if group == "C":
            parts.extend([read(REPO / "prompts/gatekeeper-es.md"),
                          "Ejecuta solo fases 1–3. Entrevista escrita y política humana adjuntas."])
        else:
            parts.append("Solo fase de CMV y validación de estructura.")
        parts.extend(read(inputs / f"{name}.txt") for name in ("api", "common", "credito", "turnos", "portes"))
        parts.append("Redacta tres borradores CMV en español con estado propuesto, suficientes "
                     "para programar sin ver notas, preservando reglas y excepciones.")
    elif stage == "review":
        if group != "C":
            raise ValueError("Only C gets a review")
        parts = [read(REPO / "prompts/goldfish-auditor-es.md"), read(run / "C" / f"{project}.md")]
    else:
        parts = [read(inputs / "api.txt")]
        if group == "A":
            parts.extend([read(inputs / "common.txt"), read(inputs / f"{project}.txt")])
        else:
            parts.append(read(run / group / f"{project}.md"))
        parts.append(f"Implementa la demo de {project}. Puedes probar con tus propios ejemplos. "
                     "Devuelve solo el código del módulo.")
    return "\n".join(parts)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("stage", choices=["write", "review", "code"])
    parser.add_argument("group", choices=list("ABC"))
    parser.add_argument("project", nargs="?", choices=["credito", "turnos", "portes"])
    parser.add_argument("--run", type=Path, default=ROOT)
    args = parser.parse_args()
    if args.stage != "write" and not args.project:
        parser.error("Specify a project")
    sys.stdout.buffer.write(pack(args.stage, args.group, args.project, args.run).encode("utf8"))
