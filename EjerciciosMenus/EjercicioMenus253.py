menu = True
deuda = 100000
while menu:
    print("--MENU--")
    print("1. Pago tarjeta de crédito")
    print("2. Simulación de compras")
    print("3. Salir")

    op = int(input("Ingrese su opción: "))

    if op == 1 :
        print("Pago Tarjeta de crédito")
        pago = int(input("Ingrese monto de pago: "))
        if pago >= 0 :
            if pago <= deuda:
                deuda = deuda - pago
                print("Pago exitoso, su nueva deuda es: $",deuda)
            else:
                print("El pago excede la deuda")    
    
    
    elif op == 2:
        print("Comprando...")
    elif op == 3:
        print("Saliendo...")
        menu = False
    else:
        print("Opción no válida")
