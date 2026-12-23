def solve(x):
    zona = x["zona"]
    urgente = x["urgente"]
    if zona == "frontera":
        return None
    if zona == "isla":
        return None if urgente else 800

    peso = x["peso"]
    if peso > 20_000:
        return 2500
    if zona == "centro" and urgente and peso <= 2000:
        return 200

    if zona == "costa":
        alcanza_minimo = x["subtotal"] - x["cupon"] >= 7000
        suplemento = 125
    else:
        alcanza_minimo = x["subtotal"] >= 6000
        suplemento = 0

    ordinaria = 0
    if peso > 10_000 or not alcanza_minimo:
        ordinaria = 300 + 75 * ((peso - 1) // 1000) + suplemento
    return ordinaria + (450 if urgente else 0)
