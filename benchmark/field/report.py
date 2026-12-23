"""Produce a concise paired report and inspect question provenance."""
from field import ROOT, RUN, MODELS, ARMS, CASES, answers, load, replay


def generate():
    result = replay()
    out = ["# Resultados por caso", "",
           "La cobertura cuenta reglas distintas. La columna inicial es común a las dos ramas.",
           "", "|Modelo|Caso|Inicial|Nuevas estable|Nuevas 2.2|Total estable|Total 2.2|Críticas estable|Críticas 2.2|",
           "|---|---|---:|---:|---:|---:|---:|---:|---:|"]
    names = dict(i="Lavado", c="Museo", a="Riego", m="Municipio", t="Excursiones", r="Taller")
    for m in MODELS:
        for k in (*CASES, None):
            a,b = [result["models"][m][arm]["cases"][k] if k else result["models"][m][arm]["totals"]
                   for arm in ARMS]
            out.append(f"|{m}|{names.get(k, '**Total**')}|{a['prior']}|{a['added']}|{b['added']}|"
                       f"{a['final']}|{b['final']}|{a['critical']}|{b['critical']}|")
    out.extend(["", "## Entrevistas", "",
                "Cada respuesta se vincula al número de regla en el archivo del caso. El guion indica que no se reveló una regla.", ""])
    ids = [answers(n) for n in (1,2,3)]
    for k in CASES:
        for m in MODELS:
            out.extend([f"### {names[k]} · {m}", "", load(ROOT / "requests.json")[k], ""])
            for n,stream in [(1,m),(2,m),(3,m+"_stable"),(3,m+"_candidate")]:
                out.extend([f"**Ronda {n} · {stream}**", ""])
                qs, ans = [load(RUN / stream / f"{part}{n}.json")[k] for part in "qa"]
                for q, a, rule in zip(qs, ans, ids[n-1][stream][k]):
                    out.append(f"- {q} → [{rule or '—'}] {a}")
                out.append("")
            links = [f"[{label}](runs/{stream}/{k}.md)" for label,stream in
                     [("Borrador",m), ("Estable",m+"_stable"), ("Experimental",m+"_candidate")]]
            out.extend([" · ".join(links + [f"[Goldfish](runs/{m}/{k}.review.txt)"]), ""])
    return "\n".join(out)


if __name__ == "__main__":
    (ROOT / "interviews.md").write_text(generate(), encoding="utf8")
