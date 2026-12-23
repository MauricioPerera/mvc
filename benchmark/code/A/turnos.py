def solve(x):
    """Devuelve los minutos facturables o None si falta un acuerdo."""
    kind = x["kind"]
    festivo = x["festivo"]
    if kind == "viaje":
        return 0 if festivo else None

    bruto = (x["end"] - x["start"]) % 1440
    if bruto == 0:
        return None
    if kind == "evento":
        return 90

    # A las seis horas, los dos acuerdos de guardia dan 340 y 360
    # minutos. Ni la duplicación ni el tope eliminan la diferencia.
    if kind == "guardia" and bruto == 360:
        return None

    neto = bruto - 30 if bruto > 360 else bruto
    if kind == "guardia":
        minutos = ((neto + 19) // 20) * 20
    else:
        minutos = (neto // 15) * 15

    tope = 840 if festivo and kind == "normal" else 720
    return min(tope, minutos * (2 if festivo else 1))
