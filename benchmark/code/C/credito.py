def solve(x):
    """Devuelve el saldo en céntimos o None si queda pendiente."""
    primeras = {}
    for dia, identificador, importe in x["events"]:
        if not 1 <= dia <= 30:
            continue
        anterior = primeras.get(identificador)
        if anterior is None or dia < anterior[0]:
            primeras[identificador] = (dia, importe)
        elif dia == anterior[0] and importe != anterior[1]:
            # Un día anterior aún podría desplazar este empate.
            primeras[identificador] = (dia, None)

    if not primeras:
        return 0

    plan = x["plan"]
    compras = primeras.values()
    if plan == "beta" or any(importe is None for _, importe in compras):
        return None

    if plan == "socio":
        norte = sum(importe * 3 // 100 for _, importe in compras)
        sur = sum(importe * 4 // 100 for _, importe in compras)
        return norte if norte == sur else None

    porcentaje, tope = (2, 900) if plan == "base" else (5, 1200)
    total = sum(
        (importe * porcentaje // 100) * (2 if dia >= 21 else 1)
        for dia, importe in compras
    )
    return min(total, tope)
