from CLASSES_BELLA import Client

def menu_cliente(restaurante):
    print("Has seleccionado ser un cliente.")

    cliente = Client(restaurante)
    cliente.in_restaurant = False
    cliente.table = None

    while cliente.in_restaurant == True:
        print("--- MENÚ CLIENTE ---")
        print("1. Ver la carta")
        print("2. Pedir comida para mi mesa")
        print("3. Pedir la cuenta y pagar")
        print("4. Preguntar alguna duda (Bot)")
        print("5. Ir al baño")
        print("6. Volver al inicio")

        opcion_cliente = input("Seleccione una opción: ").strip()

        if opcion_cliente == "1":
            restaurante.display_food_menu()
            restaurante.display_drink_menu()

        elif opcion_cliente == "2":
            if not cliente.in_restaurant:
                print("Primero debes entrar en el restaurante.")
                continue
            if cliente.table is None:
                print("Primero debes sentarte en una mesa.")
                continue
            while True:
                restaurante.display_food_menu()
                restaurante.display_drink_menu()
                item = input("Nombre del producto (o 'FIN' para terminar): ").strip()
                if item.upper() == "FIN":
                    break
                if item not in restaurante.food_menu and item not in restaurante.drink_menu:
                    print(" Ese producto no está en la carta.")
                    continue
                try:
                    cant = int(input("¿Cuántas unidades quieres?: "))
                    if cant <= 0:
                        print("Cantidad no válida.")
                        continue
                    restaurante.add_order(
                        cliente.table, item, cant, waiter="Cliente (Mesa)"
                    )
                    print(f" Añadido a la mesa {cliente.table}.")
                except ValueError:
                    print(" Introduce un número entero.")

        elif opcion_cliente == "3":
            if cliente.table not in restaurante.orders:
                print("No tienes ningún pedido activo.")
            else:
                print("La función de cobro debe conectarse con el módulo de cuentas.")

        elif opcion_cliente == "4":
            bot_preguntas_frecuentes(restaurante)

        elif opcion_cliente == "5":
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

            if opcion_bano == "1":
                cliente.bathroom_ticket = True
                print(" Ticket concedido.")
            elif opcion_bano == "2":
                if cliente.bathroom_ticket:
                    print(" Acceso concedido, no te olvides de dejarlo limpio.")
                    cliente.bathroom_ticket = False
                else:
                    print(" No tienes un ticket. Solicítalo primero.")

        elif opcion_cliente == "6":
            if cliente.in_restaurant:
                print("Primero debes salir del restaurante.")
                continue
            break

        else:
            print("No te entiendo.")


def bot_preguntas_frecuentes(restaurante):
    while True:
        print("--- ASISTENTE VIRTUAL DEL RESTAURANTE ---")
        print("1. ¿Cuál es el horario del restaurante?")
        print("2. ¿Tenéis opciones sin gluten o sin lácteos?")
        print("3. ¿Cómo consigo el ticket del baño?")
        print("4. ¿Cuál es la clave del WiFi?")
        print("5. Volver atrás")
        duda = input("Elige una pregunta (1-5): ").strip()

        if duda == "1":
            print(" BOT: Abrimos todos los días de 13:00 a 16:30 y de 20:00 a 00:00.")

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