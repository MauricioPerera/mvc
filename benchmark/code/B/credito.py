def solve(x: dict) -> int | None:
    """Devuelve el crédito en céntimos o None si queda pendiente."""
    primeras = {}
    for dia, clave, importe in x["events"]:
        if not 1 <= dia <= 30:
            continue
        anterior = primeras.get(clave)
        if anterior is None or dia < anterior[0]:
            primeras[clave] = (dia, importe)
        elif dia == anterior[0] and importe != anterior[1]:
            # Una compra anterior que llegue después puede resolver el empate.
            primeras[clave] = (dia, None)

    if not primeras:
        return 0
    plan = x["plan"]
    compras = primeras.values()
    if plan == "beta" or any(importe is None for _, importe in compras):
        return None

    if plan == "socio":
        saldo_3 = sum(importe * 3 // 100 for _, importe in compras)
        saldo_4 = sum(importe * 4 // 100 for _, importe in compras)
        return saldo_3 if saldo_3 == saldo_4 else None

    tasa, tope = (2, 900) if plan == "base" else (5, 1200)
    saldo = sum(
        (importe * tasa // 100) * (2 if dia >= 21 else 1)
        for dia, importe in compras
    )
    return min(saldo, tope)
