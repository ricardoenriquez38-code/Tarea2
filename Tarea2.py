def ingresar_numeros():
    j = int(input("¿Cuántos números vas a ingresar?: "))
    numeros = []

    for k in range(j):
        num = int(input(f"Ingresa el número {k + 1}: "))
        numeros.append(num)

    print("\nLos números ingresados son:")
    for num in numeros:
        print(num)

    return numeros


def busqueda_lineal():
    numeros = ingresar_numeros()
    b = int(input("Ingresa el número que quieres buscar: "))

    comparaciones = 0
    encontrado = False

    for num in numeros:
        comparaciones += 1
        if num == b:
            encontrado = True
            break  

    if encontrado:
        print(f"\nNúmero encontrado en {comparaciones} comparaciones.")
    else:
        print(f"\nNúmero NO encontrado tras {comparaciones} comparaciones.")


busqueda_lineal()
