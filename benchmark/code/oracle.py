"""Frozen acceptance vectors. Generate deterministic JSON-compatible inputs."""
from itertools import product


def credito():
    # Independent ledger: amount per id on earliest eligible day.
    samples = [[], [[31, "x", 200]], [[1,"x",1]], [[30,"x",100]],
               [[20,"x",99],[21,"y",99]], [[21,"y",99],[20,"y",99]],
               [[31,"a",17],[1,"a",111],[1,"a",111]],
               [[9,"a",999],[9,"a",123],[8,"a",271]],
               [[1,"a",999],[1,"a",123],[8,"a",271]],
               [[1,"b",100000],[10,"a",30],[10,"a",31]],
               [[31,"x",100],[31,"x",200],[30,"x",201]],
               [[1,"a",34],[2,"b",34],[3,"c",34]]]
    for d, amount in product([1,20,21,30,31,60], [3,19,25,26,33,34,49,50,100,49999,100000]):
        samples.append([[d,"a",amount],[d,"a",amount],[21,"b",13]])
    for plan, events in product(["base","pro","socio","beta"], samples):
        x = dict(plan=plan, events=events)
        eligible = [e for e in events if e[0] <= 30]
        first = {k:min(d for d,i,_ in eligible if i==k) for _,k,_ in eligible}
        purchases = {(d,k,v) for d,k,v in eligible if first[k]==d}
        if not eligible:
            yield x, 0
        elif len(purchases)!=len(first) or plan=="beta":
            yield x, None
        elif plan=="socio":
            outcomes = {sum(v*r//100 for _,_,v in purchases) for r in [3,4]}
            yield x, outcomes.pop() if len(outcomes)==1 else None
        else:
            rate, cap = (2,900) if plan=="base" else (5,1200)
            yield x, min(cap,sum((1+(d>=21))*(v*rate//100) for d,_,v in purchases))


def turnos():
    for kind, holiday, start, duration in product(
            ["normal","guardia","viaje","evento"], [False,True], [0,1317],
            [0,1,14,15,16,19,20,21,359,360,361,375,390,391,450,479,720,900,1439]):
        x = dict(kind=kind, festivo=holiday, start=start, end=(start+duration)%1440)
        if kind=="viaje":
            result = 0 if holiday else None
        elif duration==0:
            result = None
        elif kind=="evento":
            result = 90
        elif kind=="guardia" and duration==360:
            result = None
        else:
            net = duration - (30 if duration>360 else 0)
            rounded = net-net%15 if kind=="normal" else net+(-net)%20
            result = min(840 if holiday and kind=="normal" else 720, rounded*(1+holiday))
        yield x, result


def portes():
    for zone, rush, weight, (gross,discount) in product(
            ["centro","costa","isla","frontera"], [False,True],
            [1,1000,1001,2000,2001,10000,10001,20000,20001,30000],
            [(0,0),(5999,0),(6000,1),(6999,0),(7000,0),(7000,1),(8000,1000),(50000,50000)]):
        x = dict(zona=zone, urgente=rush, peso=weight, subtotal=gross, cupon=discount)
        if zone=="frontera" or (zone=="isla" and rush):
            result = None
        elif zone=="isla":
            result = 800
        elif weight>20000:
            result = 2500
        elif zone=="centro" and rush and weight<=2000:
            result = 200
        else:
            free = gross>=6000 if zone=="centro" else gross-discount>=7000
            base = 300 + 75*((weight-1)//1000) + 125*(zone=="costa")
            result = 450*rush + (0 if weight<=10000 and free else base)
        yield x, result
