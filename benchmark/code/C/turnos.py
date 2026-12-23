def solve(x: dict) -> int | None:
    """Devuelve los minutos facturables o None si la decisión está pendiente."""
    kind = x["kind"]
    festivo = x["festivo"]
    if kind == "viaje":
        return 0 if festivo else None

    minutos = (x["end"] - x["start"]) % 1440
    if minutos == 0:
        return None
    if kind == "evento":
        return 90
    if kind == "guardia" and minutos == 360:
        return None

    if minutos > 360:
        minutos -= 30
    if kind == "normal":
        minutos = minutos // 15 * 15
    else:
        minutos = (minutos + 19) // 20 * 20

    if festivo:
        minutos *= 2
    tope = 840 if kind == "normal" and festivo else 720
    return min(minutos, tope)
