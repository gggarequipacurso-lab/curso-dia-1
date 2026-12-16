"""Solución de referencia del laboratorio de la sesión 1."""


def tem_desde_tea(tea: float) -> float:
    """Convierte una tasa efectiva anual en mensual."""
    if not 0 <= tea < 5:
        raise ValueError(f"TEA fuera de rango: {tea}")
    return (1 + tea) ** (1 / 12) - 1


def calcular_cuota(monto: float, tea: float, plazo: int) -> float:
    """Cuota fija mensual (sistema francés)."""
    if monto <= 0 or plazo <= 0:
        raise ValueError("monto y plazo deben ser positivos")
    i = tem_desde_tea(tea)
    if i == 0:
        return round(monto / plazo, 2)
    cuota = monto * i / (1 - (1 + i) ** -plazo)
    return round(cuota, 2)


def cronograma(monto: float, tea: float, plazo: int) -> list[dict]:
    i = tem_desde_tea(tea)
    cuota = calcular_cuota(monto, tea, plazo)
    saldo, filas = monto, []
    for n in range(1, plazo + 1):
        interes = round(saldo * i, 2)
        amort = round(cuota - interes, 2)
        if n == plazo:                 # la última cuota ajusta el redondeo
            amort = round(saldo, 2)
        saldo = round(saldo - amort, 2)
        filas.append({"n": n, "cuota": round(interes + amort, 2), "interes": interes,
                      "amortizacion": amort, "saldo": saldo})
    return filas


def validar_cci(cci: str) -> bool:
    d = cci.replace("-", "").replace(" ", "")
    return d.isdigit() and len(d) == 20


def clasificar_operacion(op: dict) -> str:
    if op["monto"] >= 1000:
        return "revisar"
    if op["tipo"] == "retiro":
        return "normal"
    return "ok"
