def solve(x: dict) -> int | None:
    """Calcula el porte en céntimos o devuelve None si está pendiente."""
    zona = x["zona"]
    urgente = x["urgente"]
    if zona == "frontera":
        return None
    if zona == "isla":
        return None if urgente else 800

    peso = x["peso"]
    if peso > 20000:
        return 2500
    if zona == "centro" and urgente and peso <= 2000:
        return 200

    tarifa = 300 + 75 * ((peso - 1) // 1000)
    if zona == "costa":
        tarifa += 125
        alcanza_minimo = x["subtotal"] - x["cupon"] >= 7000
    else:
        alcanza_minimo = x["subtotal"] >= 6000

    if peso <= 10000 and alcanza_minimo:
        tarifa = 0
    return tarifa + (450 if urgente else 0)
