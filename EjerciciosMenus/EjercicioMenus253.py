menu = True
while menu:
    print("--MENU--")
    print("1. Pago tarjeta de crédito")
    print("2. Simulación de compras")
    print("3. Salir")

    op = int(input("Ingrese su opción: "))

    if op == 1 :
        print("Pago Tarjeta de crédito")
    elif op == 2:
        print("Comprando...")
    elif op == 3:
        print("Saliendo...")
        menu = False
    else:
        print("Opción no válida")
                    