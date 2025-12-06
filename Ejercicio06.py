def normalizar(lista, modo):
    if modo not in ("minmax", "zscore", "unit"):
        print("Modo inválido. Use: 'minmax', 'zscore' o 'unit'.")
        return 

    datos = list(lista)

    if modo == "minmax":
        minimo = min(datos)
        maximo = max(datos)
        rango = maximo - minimo

        if rango == 0:
            print("No se puede realizar porque se produce una division sobre 0")
            return 

        return [(x - minimo) / rango for x in datos]

    elif modo == "zscore":
        n = len(datos)
        media = sum(datos) / n
        var = sum((x - media) ** 2 for x in datos) / n
        desv = var ** 0.5

        if desv == 0:
            print("No se puede calcular zscode ya que la desviacion es 0.")
            return

        return [(x - media) / desv for x in datos]

    elif modo == "unit":
        norma = sum(x ** 2 for x in datos) ** 0.5

        if norma == 0:
            print("No se puede realizar unit ya que la norma es 0.")
            return

        return [x / norma for x in datos]

lista = [10,20,30]
print("Original:", lista)
while True:
    modoSeleccionado = input("Ingrese un modo (minmax, zscore, unit, salir) : ")
    if (modoSeleccionado.lower() == "salir"):
        print("Gracias por usar este programa.")
        break
    lista = [10,20,30]
    print(normalizar(lista,modoSeleccionado))
