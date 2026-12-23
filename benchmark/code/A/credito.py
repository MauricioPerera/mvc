def solve(x: dict) -> int | None:
    """Calcula el saldo en céntimos o devuelve None si sigue pendiente."""
    primeras = {}
    conflictos = set()
    for dia, identificador, importe in x["events"]:
        if not 1 <= dia <= 30:
            continue
        anterior = primeras.get(identificador)
        if anterior is None or dia < anterior[0]:
            primeras[identificador] = (dia, importe)
            conflictos.discard(identificador)
        elif dia == anterior[0] and importe != anterior[1]:
            conflictos.add(identificador)

    if not primeras:
        return 0
    plan = x["plan"]
    if conflictos or plan == "beta":
        return None

    compras = primeras.values()
    if plan == "socio":
        norte = sum(importe * 3 // 100 for _, importe in compras)
        sur = sum(importe * 4 // 100 for _, importe in compras)
        return norte if norte == sur else None

    porcentaje, tope = (2, 900) if plan == "base" else (5, 1200)
    saldo = sum(
        (importe * porcentaje // 100) * (2 if dia >= 21 else 1)
        for dia, importe in compras
    )
    return min(saldo, tope)
