# Función para mostrar el menú de opciones del camarero
def menu_camarero(restaurante):
    print("Has seleccionado ser un camarero.")
    while True:
        print(" ACCESO CAMAREROS ")
        print("1. Registrarse como camarero")
        print("2. Iniciar sesión")
        print("3. Volver al inicio")

        opcion_camarero = input("Seleccione una opción: ").strip()

        if opcion_camarero == "1": #Registrar camarero
            nombre = input("Ingrese el nombre del camarero: ").strip()
            apellido = input("Ingrese el apellido del camarero: ").strip()
            if not nombre or not apellido:
                print(" Nombre y apellido son obligatorios.")
                continue

            pin_valido = False
            pin = ""
            while not pin_valido: 
                pin1 = input("Ingrese el PIN del camarero: ").strip()
                pin2 = input("Ingrese el PIN de nuevo para confirmarlo: ").strip()
                if pin1 and pin1 == pin2:
                    pin_valido = True
                    pin = pin1
                else:
                    print("Los PIN no coinciden o están vacíos. Intente de nuevo.")

            nuevo_camarero = restaurante.registrar_camarero(nombre, apellido, pin)
            print(f" Camarero creado y guardado: {nuevo_camarero}")

        elif opcion_camarero == "2": #Iniciar sesión camarero
            nombre = input("Nombre del camarero: ")
            apellido = input("Apellido del camarero: ")
            camarero_encontrado = restaurante.buscar_camarero(nombre, apellido)

            if not camarero_encontrado:
                print(" Camarero no encontrado. Regístrate primero.")
                continue

            pin_introducido = input("Introduce tu PIN: ").strip()
            if pin_introducido == camarero_encontrado.pin:
                sesion_camarero(restaurante, camarero_encontrado)
            else:
                print(" PIN incorrecto.")

        elif opcion_camarero == "3": #Volver al inicio
            break
        else:
            print("Opción no válida.")


def sesion_camarero(restaurante, camarero_activo):
    while True:
        print(f" PANEL CAMARERO: {camarero_activo}")
        print("1. Ver mesas disponibles y ocupadas")
        print("2. Tomar pedido a una mesa")
        print("3. Ver pedidos activos")
        print("4. Cobrar cuenta de una mesa")
        print("5. Cerrar sesión")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1": #Ver estado de las mesas y su disponibilidad
            print("Estado de las mesas:")
            for m in range(1, restaurante.mesas_totales + 1):
                estado = "OCUPADA" if m in restaurante.pedidos_activos else "LIBRE"
                print(f" - Mesa {m:2}: [{estado}]")

        elif opcion == "2": #Tomar pedido a una mesa
            try:
                mesa = int(input(f"Número de mesa (1-{restaurante.mesas_totales}): "))
                if not (1 <= mesa <= restaurante.mesas_totales):
                    print(" Mesa no válida.")
                    continue
            except ValueError:
                print(" Introduce un número.")
                continue

            while True:
                restaurante.mostrar_carta(ver_stock=True)
                cod = input("Código de producto (o 'FIN'): ").strip().upper()
                if cod == "FIN":
                    break
                if cod not in restaurante.carta or restaurante.carta[cod]["stock"] <= 0:
                    print(" Producto no disponible o agotado.")
                    continue
                try:
                    cant = int(input("Cantidad: "))
                    if 0 < cant <= restaurante.carta[cod]["stock"]:
                        restaurante.anadir_a_pedido(mesa, cod, cant, atendido_por=str(camarero_activo))
                        print(" Pedido actualizado.")
                    else:
                        print(" Stock insuficiente.")
                except ValueError:
                    print(" Número inválido.")

        elif opcion == "3": #Ver pedidos activos
            if not restaurante.pedidos_activos:
                print("No hay pedidos abiertos ahora mismo.")
            for m, ped in sorted(restaurante.pedidos_activos.items()):
                print(f"\nMesa {m} (Atiende: {ped['atendido_por']}):")
                for it in ped["items"]:
                    print(f"  - {it['cantidad']}x {it['nombre']} ({it['precio']:.2f} €/ud)")

        elif opcion == "4": #Cobrar cuenta de una mesa
            try:
                mesa = int(input("Mesa a cobrar: "))
                restaurante.calcular_y_cobrar_mesa(mesa)
            except ValueError:
                print(" Número no válido.")

        elif opcion == "5":
            print(f"Cerrando sesión de {camarero_activo}...")
            break
        else:
            print("Opción no válida.")