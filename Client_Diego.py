# Importamos la clase Client y la función de cobro del módulo de cuentas
from CLASSES_BELLA import Client
from Cuentas_alejandro import charge_table
from rich import print
from rich.panel import Panel

def menu_cliente(restaurante):
    print("Has seleccionado ser un cliente.")

    # Instanciamos un objeto cliente asociado al restaurante actual
    if restaurante.client is None:
        restaurante.client = Client(restaurante)
    cliente = restaurante.client
    # Bucle principal del menú del cliente
    while True:
        print(Panel.fit(
            "1. Ver la carta\n"
            "2. Entrar en el restaurante y elegir mesa\n"
            "3. Pedir comida para mi mesa\n"
            "4. Pedir la cuenta y pagar\n"
            "5. Preguntar alguna duda (Bot)\n"
            "6. Ir al baño\n"
            "7. Salir del restaurante\n"
            "8. Volver al inicio\n",
            title="🙋 MENÚ CLIENTE", border_style="cyan"))

        opcion_cliente = input("Seleccione una opción: ").strip()

        # Mostrar la carta de comida y bebida
        if opcion_cliente == "1":
            restaurante.display_food_menu()
            restaurante.display_drink_menu()

        # Entrar en el restaurante y elegir mesa
        elif opcion_cliente == "2":
            # Verifica si el cliente ya está dentro del restaurante
            if cliente.in_restaurant:
                print("Ya estás dentro del restaurante.")
                continue

            print("Mesas disponibles:")

            # Mostramos el estado (LIBRE/OCUPADA) de todas las mesas del local
            for mesa in range(1, restaurante.tables + 1):
                estado = "[red]OCUPADA[/red]" if mesa in restaurante.occupied_tables else "[green]LIBRE[/green]"
                print(f" - Mesa {mesa}: [{estado}]")

            try:
                mesa = int(input(f"Elige una mesa (1-{restaurante.tables}): "))

                # Validamos que el número de mesa esté dentro del rango permitido
                if not (1 <= mesa <= restaurante.tables):
                    print("Mesa no válida.")
                    continue

                # Verifica si la mesa está ocupada
                if mesa in restaurante.occupied_tables:
                    print("Esta mesa ya está ocupada.")
                    continue

                # Si todo es correcto, asignamos la mesa al cliente y marcamos que está dentro del restaurante
                cliente.table = mesa
                cliente.in_restaurant = True
                restaurante.occupied_tables.add(mesa)

                print(f"Bienvenido. Te has sentado en la mesa {mesa}.")

            except ValueError:
                print("Introduce un número válido.")

        # Pedir comida para la mesa
        elif opcion_cliente == "3":

            # Verifica si el cliente está dentro del restaurante y tiene una mesa asignada
            if not cliente.in_restaurant:
                print("Primero debes entrar en el restaurante.")
                continue

            if cliente.table is None:
                print("Primero debes sentarte en una mesa.")
                continue

            # Bucle para añadir varios productos al pedido de la mesa
            while True:
                restaurante.display_food_menu()
                restaurante.display_drink_menu()

                item = input(
                    "Nombre del producto (o 'FIN' para terminar): "
                ).strip()

                if item.upper() == "FIN":
                    break

                # Verifica que el producto exista en la carta de comida o bebida
                if item not in restaurante.food_menu and item not in restaurante.drink_menu:
                    print("Ese producto no está en la carta.")
                    continue

                try:
                    cantidad = int(input("¿Cuántas unidades quieres?: "))

                    if cantidad <= 0:
                        print("Cantidad no válida.")
                        continue

                    # Registra el producto en el pedido de la mesa asociando al cliente como camarero
                    pedido_correcto = restaurante.add_order(
                        cliente.table,
                        item,
                        cantidad,
                        waiter="Cliente (Mesa)"
                    )

                    if pedido_correcto: 
                        restaurante.occupied_tables.add(cliente.table)
                        print(f"Añadido a la mesa {cliente.table}.")
                    else:
                        print("No se pudo añadir el producto al pedido.")

                except ValueError:
                    print("Introduce un número entero.")
        # pedir la cuenta y pagar
        elif opcion_cliente == "4":
            if not cliente.in_restaurant or cliente.table is None:
                print("Primero debes entrar en el restaurante.")
                continue

            if cliente.table not in restaurante.orders:
                print("No tienes ningún pedido activo.")
            else:
                # Conectado con la función de cobro del módulo de cuentas
                charge_table(restaurante, cliente.table)

        # Preguntar alguna duda (Bot)
        elif opcion_cliente == "5":
            bot_preguntas_frecuentes(restaurante)

        # Ir al baño
        elif opcion_cliente == "6":
            if not cliente.in_restaurant:
                print("Primero debes entrar en el restaurante.")
                continue

            if cliente.table is None:
                print("Primero debes sentarte en una mesa.")
                continue

            print("El baño está al fondo a la derecha.")
            print("1. Solicitar ticket")
            print("2. Utilizar ticket")

            opcion_bano = input("Seleccione una opción: ").strip()

            # Concede un ticket de uso único al cliente
            if opcion_bano == "1":
                cliente.bathroom_ticket = True
                print("Ticket concedido.")

            # Consume el ticket si lo tiene; si no, deniega el paso
            elif opcion_bano == "2":
                if cliente.bathroom_ticket:
                    print("Acceso concedido, no te olvides de dejarlo limpio.")
                    cliente.bathroom_ticket = False
                else:
                    print("No tienes un ticket. Solicítalo primero.")

            else:
                print("Opción no válida.")
        # Salir del restaurante
        elif opcion_cliente == "7":
            if not cliente.in_restaurant:
                print("No estás dentro del restaurante.")
                continue

            # Verifica si el cliente tiene un pedido activo en su mesa antes de permitir salir
            if cliente.table in restaurante.orders:
                print("Primero debes pagar tu cuenta antes de salir.")
                continue

            # Libera la mesa en el restaurante y reinicia el estado del cliente
            restaurante.occupied_tables.discard(cliente.table)
            print(f"Gracias por tu visita. ¡Hasta pronto!")

            cliente.table = None
            cliente.in_restaurant = False
            cliente.bathroom_ticket = False

        # Volver al inicio
        elif opcion_cliente == "8":
            break

        else:
            print("Opción no válida.")


def bot_preguntas_frecuentes(restaurante):
    while True:
        print(Panel.fit(
                    "1. ¿Cuál es el horario del restaurante?\n"
                    "2. ¿Tenéis opciones sin gluten o sin lácteos?\n"
                    "3. ¿Cómo consigo el ticket del baño?\n"
                    "4. ¿Cuál es la clave del WiFi?\n"
                    "5. Volver atrás\n",
                    title="ASISTENTE VIRTUAL DEL RESTAURANTE", border_style="blue"))

        duda = input("Elige una pregunta (1-5): ").strip()

        if duda == "1":
            print("BOT: Abrimos todos los días de 13:00 a 16:30 y de 20:00 a 00:00.")

        elif duda == "2":
            print(" BOT: Puedes consultar nuestra carta para conocer los productos disponibles.")
            restaurante.display_food_menu()
            restaurante.display_drink_menu()

        elif duda == "3":
            print(" BOT: Solicita un ticket desde la opción de ir al baño del menú cliente.")

        elif duda == "4":
            print(" BOT: Red: Restaurante_Clientes | Contraseña: comerbien2026")

        elif duda == "5":
            break

        else:
            print(" BOT: No he entendido esa pregunta, elige del 1 al 5.")