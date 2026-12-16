# Función para mostrar el menú de opciones del camarero
from Cuentas_alejandro import charge_table

def menu_camarero(restaurant):
    print("Has seleccionado ser un camarero.")

    # Bucle principal del menú de acceso para camareros
    while True:
        print(" ACCESO CAMAREROS ")
        print("1. Registrarse como camarero")
        print("2. Iniciar sesión")
        print("3. Volver al inicio")

        opcion_camarero = input("Seleccione una opción: ").strip()

        # Registro de camarero
        if opcion_camarero == "1":
            nombre = input("Ingrese el nombre del camarero: ").strip()
            apellido = input("Ingrese el apellido del camarero: ").strip()
            
            # Validamos que ambos campos tengan texto
            if not nombre or not apellido:
                print("Nombre y apellido son obligatorios.")
                continue

            pin_valido = False
            pin = ""

            # Bucle hasta que el camarero introduzca y confirme un PIN no vacío
            while not pin_valido:
                pin1 = input("Ingrese el PIN del camarero: ").strip()
                pin2 = input("Ingrese el PIN de nuevo para confirmarlo: ").strip()

                if pin1 and pin1 == pin2:
                    pin_valido = True
                    pin = pin1
                else:
                    print("Los PIN no coinciden o están vacíos. Intente de nuevo.")
            
            # Guardamos el camarero en el restaurante (devuelve False si ya existía)
            nuevo_camarero = restaurant.register_waiter(nombre, apellido, pin)

            if nuevo_camarero:
                print(f"Camarero creado y guardado: {nombre} {apellido}")
            else:
                print("Este camarero ya está registrado.")
       
        # Iniciar sesión de camarero
        elif opcion_camarero == "2":
            nombre = input("Nombre del camarero: ").strip()
            apellido = input("Apellido del camarero: ").strip()

            # Buscamos si el camarero está registrado en el diccionario
            camarero_encontrado = restaurant.find_waiter(nombre, apellido)

            if not camarero_encontrado:
                print("Camarero no encontrado. Regístrate primero.")
                continue

            pin_introducido = input("Introduce tu PIN: ").strip()

            # Si el PIN coincide, abrimos su panel de trabajo
            if pin_introducido == camarero_encontrado["pin"]:
                sesion_camarero(restaurant, camarero_encontrado)
            else:
                print("PIN incorrecto.")

        # Volver al inicio
        elif opcion_camarero == "3":
            break

        else:
            print("Opción no válida.")


def sesion_camarero(restaurant, camarero_activo):

    nombre_completo = (
        camarero_activo["nombre"] + " " + camarero_activo["apellido"]
    )

    while True:
        print(f"PANEL CAMARERO: {nombre_completo}")
        print("1. Ver mesas disponibles y ocupadas")
        print("2. Tomar pedido a una mesa")
        print("3. Ver pedidos activos")
        print("4. Cobrar cuenta de una mesa")
        print("5. Cerrar sesión")

        opcion = input("Seleccione una opción: ").strip()

        # Ver estado de las mesas
        if opcion == "1":
            print("Estado de las mesas:")

            # Recorre todas las mesas (de 1 a 10) y comprueba si están en el set occupied_tables
            for mesa in range(1, restaurant.tables + 1):
                estado = "OCUPADA" if mesa in restaurant.occupied_tables else "LIBRE"
                print(f" - Mesa {mesa:2}: [{estado}]")

        # Tomar pedido a una mesa
        elif opcion == "2":
            try:
                mesa = int(input(f"Número de mesa (1-{restaurant.tables}): "))

                # Avisa si la mesa está libre (OJO: al no llevar 'continue', deja continuar)
                if mesa not in restaurant.occupied_tables:
                    print("Esta mesa está libre. Primero debe ser ocupada por un cliente.")

                # Comprueba que el número esté dentro del rango de mesas del local
                if not (1 <= mesa <= restaurant.tables):
                    print("Mesa no válida.")
                    continue

            except ValueError:
                print("Introduce un número.")
                continue

            # Bucle para añadir varios productos seguidos a la misma mesa
            while True:
                print("--- CARTA ---")
                restaurant.display_food_menu()
                restaurant.display_drink_menu()

                item = input(
                    "Nombre del producto (o 'FIN' para terminar): "
                ).strip()

                if item.upper() == "FIN":
                    break

                # Verifica que el producto exista en comida o bebida
                if item not in restaurant.food_menu and item not in restaurant.drink_menu:
                    print("Producto no disponible.")
                    continue

                try:
                    cantidad = int(input("Cantidad: "))

                    if cantidad <= 0:
                        print("La cantidad debe ser mayor que cero.")
                        continue

                    # Registra el producto en el pedido de la mesa asociando al camarero
                    pedido_correcto = restaurant.add_order(
                        mesa,
                        item,
                        cantidad,
                        waiter=nombre_completo
                    )

                    if pedido_correcto:
                        # Marca la mesa como ocupada automáticamente al tomarle pedido
                        restaurant.occupied_tables.add(mesa)
                        print("Pedido actualizado.")
                    else:
                        print("No se pudo añadir el producto al pedido.")

                except ValueError:
                    print("Número inválido.")

        # Ver pedidos activos
        elif opcion == "3":
            if not restaurant.orders:
                print("No hay pedidos abiertos ahora mismo.")
                continue

            # Muestra los pedidos ordenados por número de mesa
            for mesa, pedido in sorted(restaurant.orders.items()):
                print(f"\nMesa {mesa} (Atiende: {pedido['waiter']})")
                print(f"Estado: {pedido['status']}")

                # Busca el precio unitario en comida o bebida y lo imprime
                for item, cantidad in pedido["items"].items():
                    if item in restaurant.food_menu:
                        precio = restaurant.food_menu[item]["price"]
                    else:
                        precio = restaurant.drink_menu[item]["price"]

                    print(f"  - {cantidad}x {item} ({precio:.2f} €/ud)")

        # Cobrar cuenta de una mesa
        elif opcion == "4":
            try:
                mesa = int(input("¿De qué mesa desea cobrar?: "))

                if mesa not in restaurant.orders:
                    print("Esta mesa no tiene ningún pedido activo.")
                    continue

                charge_table(restaurant, mesa)
                
            except ValueError:
                print("Número no válido.")

        # Cerrar sesión
        elif opcion == "5":
            print(f"Cerrando sesión de {nombre_completo}...")
            break

        else:
            print("Opción no válida.")