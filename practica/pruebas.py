"""Pruebas de la práctica de la sesión 1 (solución de referencia).

Práctica (25 min): tem_desde_tea y calcular_cuota con sus pruebas.
Reto opcional: cronograma. validar_cci y clasificar_operacion son extras de finanzas.py.
"""
from finanzas import calcular_cuota, cronograma, tem_desde_tea, validar_cci, clasificar_operacion

# --- Práctica: las pruebas de la diapositiva «Probar con assert»
assert round(tem_desde_tea(0.25), 6) == 0.018769
assert calcular_cuota(15000, 0.25, 24) == 782.05
assert calcular_cuota(1200, 0, 12) == 100.0
for malo in [(-100, 0.25, 12), (1000, 0.25, 0)]:
    try:
        calcular_cuota(*malo)
        raise AssertionError(f"debía fallar: {malo}")
    except ValueError:
        pass
try:
    tem_desde_tea(25)
    raise AssertionError("TEA 25 debía fallar")
except ValueError:
    pass
print("Práctica OK")

# --- Reto: cronograma (la última cuota se ajusta para dejar el saldo en 0)
t = cronograma(15000, 0.25, 24)
assert len(t) == 24 and t[-1]["saldo"] == 0
assert set(t[0]) == {"n", "cuota", "interes", "amortizacion", "saldo"}
assert round(sum(f["amortizacion"] for f in t), 2) == 15000
print("Reto OK · primera fila:", t[0])

# --- Extras de finanzas.py
assert validar_cci("002-123-004567890123-45") and not validar_cci("12345")
assert clasificar_operacion({"tipo": "retiro", "monto": 1200}) == "revisar"
print("S1 lab OK")
