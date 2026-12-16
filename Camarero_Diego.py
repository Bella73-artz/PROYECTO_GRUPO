# Función para mostrar el menú de opciones del camarero
from Cuentas_alejandro import charge_table
from rich import print 
from rich.panel import Panel

def menu_camarero(restaurant):
    print("Has seleccionado ser un camarero.")

    while True:

        print(Panel.fit(
            "1. Registrarse como camarero"
            "2. Iniciar sesión"
            "3. Volver al inicio",
            title="🤵 ACCESO CAMAREROS", border_style="magenta"))

        opcion_camarero = input("Seleccione una opción: ").strip()

        if opcion_camarero == "1":
            nombre = input("Ingrese el nombre del camarero: ").strip()
            apellido = input("Ingrese el apellido del camarero: ").strip()

            if not nombre or not apellido:
                print("Nombre y apellido son obligatorios.")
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

            nuevo_camarero = restaurant.register_waiter(nombre, apellido, pin)

            if nuevo_camarero:
                print(f"Camarero creado y guardado: {nombre} {apellido}")
            else:
                print("Este camarero ya está registrado.")

        elif opcion_camarero == "2":
            nombre = input("Nombre del camarero: ").strip()
            apellido = input("Apellido del camarero: ").strip()

            camarero_encontrado = restaurant.find_waiter(nombre, apellido)

            if not camarero_encontrado:
                print("Camarero no encontrado. Regístrate primero.")
                continue

            pin_introducido = input("Introduce tu PIN: ").strip()

            if pin_introducido == camarero_encontrado["pin"]:
                sesion_camarero(restaurant, camarero_encontrado)
            else:
                print("PIN incorrecto.")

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

        print(Panel.fit(
            "1. Ver mesas disponibles y ocupadas"
            "2. Tomar pedido a una mesa"
            "3. Ver pedidos activos"
            "4. Cobrar cuenta de una mesa"
            "5. Cerrar sesión"
            title="🤵 PANEL CAMARERO", border_style="magenta"))

        opcion = input("Seleccione una opción: ").strip()

        # Ver estado de las mesas
        if opcion == "1":
            print("Estado de las mesas:")

            for mesa in range(1, restaurant.tables + 1):
                estado = "[red]OCUPADA[/red]" if mesa in restaurant.occupied_tables else "[green]LIBRE[/green]"
                print(f" - Mesa {mesa:2}: [{estado}]")

        # Tomar pedido a una mesa
        elif opcion == "2":
            try:
                mesa = int(input(f"Número de mesa (1-{restaurant.tables}): "))

                if mesa not in restaurant.occupied_tables:
                    print("Esta mesa está libre. Primero debe ser ocupada por un cliente.")
                    continue

                if not (1 <= mesa <= restaurant.tables):
                    print("Mesa no válida.")
                    continue

            except ValueError:
                print("Introduce un número.")
                continue

            while True:
                print("--- CARTA ---")
                restaurant.display_food_menu()
                restaurant.display_drink_menu()

                item = input(
                    "Nombre del producto (o 'FIN' para terminar): "
                ).strip()

                if item.upper() == "FIN":
                    break

                if item not in restaurant.food_menu and item not in restaurant.drink_menu:
                    print("Producto no disponible.")
                    continue

                try:
                    cantidad = int(input("Cantidad: "))

                    if cantidad <= 0:
                        print("La cantidad debe ser mayor que cero.")
                        continue

                    pedido_correcto = restaurant.add_order(
                        mesa,
                        item,
                        cantidad,
                        waiter=nombre_completo
                    )

                    if pedido_correcto:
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

            for mesa, pedido in sorted(restaurant.orders.items()):
                print(f"Mesa {mesa} (Atiende: {pedido['waiter']})")
                print(f"Estado: {pedido['status']}")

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