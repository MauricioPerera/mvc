"""Print one isolated prompt to stdout. Never includes the key or saved predictions."""
import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
PROJECTS = ("tienda", "archivo", "taller")


def read(path):
    return path.read_text(encoding="utf8")


def prompt(stage, folder, project):
    def source(name):
        return read(ROOT / "inputs" / (name + ".txt"))

    if stage.startswith("write-"):
        group = stage[-1]
        common = [read(ROOT.parent / path) for path in ("docs/SPEC-v2.0.md", "templates/cmv.es.md")]
        if group == "C":
            common += [read(ROOT.parent / "prompts/gatekeeper-es.md"),
                       "Fases 1–3. Entrevista ya realizada. Política humana aprobada por el responsable.",
                       read(folder / "C/policy.txt")]
        else:
            common += ["Solo borradores para validación estructural. Sin aprobación real ni auditoría externa."]
        return "\n".join(common + [source("common")] + [source(k) for k in PROJECTS] + [
            "Redacta tres CMV v2.0 en español, uno por proyecto, preservando reglas e ID para "
            "implementar sin las notas. Sin inventar. Devuelve los tres Markdown identificados por proyecto."])
    if project not in PROJECTS:
        raise ValueError("Missing project")
    if stage == "review":
        return read(ROOT.parent / "prompts/goldfish-auditor-es.md") + "\n" + read(folder / "C" / (project + ".md"))
    group = stage[-1]
    materials = (source("common") + "\n" + source(project) if group == "A"
                 else read(folder / group / (project + ".md")))
    return materials + "\n" + source("delivery")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("stage", choices=["write-B", "write-C", "review", "deliver-A", "deliver-B", "deliver-C"])
    parser.add_argument("folder", type=Path)
    parser.add_argument("project", choices=PROJECTS, nargs="?")
    args = parser.parse_args()
    sys.stdout.buffer.write(prompt(args.stage, args.folder, args.project).encode("utf8"))
