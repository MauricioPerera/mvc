"""Secondary classification of the actual questions, keeping interview history fixed."""
import random
from field import AUTHORS, CASES, ROOT, aggregate, answers, batch, casebook, load, save


def packets(write=False):
    rng = random.Random(2027)
    groups = {k:[] for k in CASES}
    topics = {}
    for n in (1, 2, 3):
        for k, rows in batch(n).items():
            groups[k].extend((n, *r) for r in rows)
    for k in CASES:
        rng.shuffle(groups[k])
        topics[k] = list(range(1,17))
        rng.shuffle(topics[k])
    for pair in AUTHORS:
        packet = {}
        for k in pair:
            packet[k] = {"temas":[casebook()[k]["rules"][i-1][0] for i in topics[k]],
                         "preguntas":[r[-1] for r in groups[k]]}
        path = ROOT / "check" / f"{pair}.json"
        if write:
            save(path,packet)
        elif load(path)!=packet:
            raise ValueError(path)
    return groups, topics


def sensitivity():
    groups, topics = packets()
    rows = [answers(n) for n in (1,2,3)]
    same = 0
    for pair in AUTHORS:
        labels = load(ROOT / "check" / f"{pair}.labels.json")
        for k in pair:
            if len(labels[k]) != len(groups[k]):
                raise ValueError(k)
            for (n,stream,_,i,_),id_ in zip(groups[k],labels[k]):
                if type(id_) is not int or not 0<=id_<=16:
                    raise ValueError(id_)
                new = topics[k][id_-1] if id_ else 0
                same += rows[n-1][stream][k][i] == new
                rows[n-1][stream][k][i] = new
    return {"agreement":same, "rescored":aggregate(rows)}


if __name__ == "__main__":
    import json
    print(json.dumps(sensitivity(), indent=2))
