while True:
    N = input("Ingrese un número mayor o igual a 3: ")
    if not N.lstrip("+-").isdigit():
        print("Ingrese número no texto.")
        continue
    N = int(N) 
    if N < 3:
        print("Ingrese número mayor o igual a 3.")
        continue
    matriz =[[0 for _ in range(N)] for _ in range(N)]
    top = 0
    bottom = N - 1
    left = 0
    right = N - 1
    num = 1
    while num <= N * N:
        for col in range(left, right + 1):
            matriz[top][col] = num
            num += 1
        top += 1

        for row in range(top, bottom + 1):
            matriz[row][right] = num
            num += 1
        right -= 1

        if top <= bottom:
            for col in range(right, left - 1, -1):
                matriz[bottom][col] = num
                num += 1
            bottom -= 1

        if left <= right:
            for row in range(bottom, top - 1, -1):
                matriz[row][left] = num
                num += 1
            left += 1
    print("\nMatriz en espiral:")
    for fila in matriz:
        print(" ".join(f"{x:3d}" for x in fila))
    opcion = input("¿Desea usar otra vez la calculadora? si/no \n")
    if opcion == "no":
        break