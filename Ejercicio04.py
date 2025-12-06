while True:
    ingreso_mensual = float(input("Ingrese el ingreso mensual: "))
    ingreso_anual = ingreso_mensual * 14
    print(f"\nIngreso anual total: {ingreso_anual:.2f}\n")
    tramos = [
        (0, 20000, 0.00),
        (20000, 50000, 0.10),
        (50000, 100000, 0.20),
        (100000, float("inf"), 0.30)
    ]
    impuesto_total = 0
    impuestos_por_tramo = []
    for limite_inferior, limite_superior, tasa in tramos:
        if ingreso_anual > limite_inferior:
            monto_tramo = min(ingreso_anual, limite_superior) - limite_inferior
            
            impuesto_tramo = monto_tramo * tasa
            impuesto_total += impuesto_tramo
            
            impuestos_por_tramo.append((limite_inferior, limite_superior, impuesto_tramo))

    print("---- IMPUESTOS POR TRAMO ----")
    for li, ls, imp in impuestos_por_tramo:
        if ls != float('inf'):
            tramo_texto = f"[{li} – {ls}]"
        else:
            tramo_texto = f"[{li} – ∞]"

        print(f"Tramo {tramo_texto}: Impuesto = S/ {imp:.2f}")

    print("\n------------------------------")
    print(f"Impuesto total: S/ {impuesto_total:.2f}")

    tasa_efectiva = (impuesto_total / ingreso_anual) * 100
    print(f"Tasa efectiva real: {tasa_efectiva}%")
    opcion = input("¿Desea usar otra vez la calculadora? si/no \n")
    if opcion == "no":
        break
