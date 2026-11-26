def formatear_minutos(minutos: int) -> str:
    if minutos < 0:
        raise ValueError("Los minutos deben ser mayores o iguales a cero.")
    horas, restantes = divmod(minutos, 60)
    return f"{horas} h {restantes} min"


if __name__ == "__main__":
    casos = {
        0: "0 h 0 min",
        59: "0 h 59 min",
        60: "1 h 0 min",
        125: "2 h 5 min",
    }
    for minutos, esperado in casos.items():
        resultado = formatear_minutos(minutos)
        assert resultado == esperado, f"{minutos}: se esperaba {esperado!r}, llegó {resultado!r}"
        print(f"{minutos:>3} minutos → {resultado}")

    try:
        formatear_minutos(-1)
    except ValueError:
        print(" -1 minuto  → ValueError")
    else:
        raise AssertionError("Se esperaba ValueError para -1 minuto.")
