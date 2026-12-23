def solve(x: dict) -> int | None:
    """Devuelve los minutos facturables o None si falta una decisión."""
    kind = x["kind"]
    festivo = x["festivo"]
    if kind == "viaje":
        return 0 if festivo else None

    duracion = (x["end"] - x["start"]) % 1440
    if duracion == 0:
        return None
    if kind == "evento":
        return 90
    if kind == "guardia" and duracion == 360:
        return None

    neto = duracion - 30 if duracion > 360 else duracion
    if kind == "normal":
        minutos = neto // 15 * 15
    else:
        minutos = (neto + 19) // 20 * 20

    tope = 840 if kind == "normal" and festivo else 720
    return min(minutos * 2 if festivo else minutos, tope)
