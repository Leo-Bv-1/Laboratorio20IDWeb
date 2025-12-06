salario_base = float(input("Ingrese el salario base: "))
horas_extras = float(input("Ingrese las horas extras trabajadas: "))
pago_hora_extra = float(input("Ingrese el pago por hora extra: "))
bono = float(input("Ingrese su bono: "))
afp = float(input("Ingrese el porcentaje para AFP (%): "))
salud = float(input("Ingrese el porcentaje para su Seguro (%): "))
salario_bruto = salario_base + (horas_extras * pago_hora_extra) + bono
descuento_afp = salario_base * (afp / 100)
descuento_salud = salario_base * (salud / 100)
descuentos_totales = descuento_afp + descuento_salud
salario_neto = salario_bruto - descuentos_totales
print("\n--- RESULTADOS ---")
print(f"Salario Bruto: S/ {salario_bruto:.2f}")
print(f"Descuentos Totales: S/ {descuentos_totales:.2f}")
print(f"Salario Neto: S/ {salario_neto:.2f}")