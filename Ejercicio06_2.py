import numpy as np

def normalizar_np(lista, modo):
    if modo not in ("minmax", "zscore", "unit"):
        print("Modo inválido. Use: 'minmax', 'zscore' o 'unit'.")
        return 

    x = np.array(lista, dtype=float)

    if modo == "minmax":
        minimo = np.min(x)
        maximo = np.max(x)
        rango = maximo - minimo

        if rango == 0:
            print("No se puede realizar porque se produce una division sobre 0")
            return

        return (x - minimo) / rango

    elif modo == "zscore":
        media = np.mean(x)
        desv = np.std(x)

        if desv == 0:
            print("No se puede calcular zscode ya que la desviacion es 0.")
            return

        return (x - media) / desv

    elif modo == "unit":
        norma = np.linalg.norm(x)

        if norma == 0:
            print("No se puede realizar unit ya que la norma es 0.")
            return 

        return x / norma

lista = [10,20,30]
print("Original:", lista)
while True:
    modoSeleccionado = input("Ingrese un modo (minmax, zscore, unit, salir) : ")
    if (modoSeleccionado.lower() == "salir"):
        print("Gracias por usar este programa.")
        break
    lista = [10,20,30]
    print(normalizar_np(lista,modoSeleccionado))

