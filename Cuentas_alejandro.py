import json
from datetime import datetime
from rich import print
from rich.table import Table
from rich.panel import Panel

# Archivo donde se guardan los pedidos ya cobrados
HISTORY_FILE = "DATOS/historial.json"
# Estado que tiene que tener un pedido para poder cobrarlo
READY_STATUS = "Ready"


def get_price(restaurant, item):
    # Devuelve el precio de un producto. Lo busca primero en la comida y,
    # si no está, en las bebidas.
    if item in restaurant.food_menu:
        return restaurant.food_menu[item]["price"]
    return restaurant.drink_menu[item]["price"]


def calculate_subtotals(restaurant, table):
    # Calcula el subtotal de cada producto del pedido de una mesa.
    # Devuelve un diccionario {producto: (cantidad, precio, subtotal)}.
    order = restaurant.orders[table]
    subtotals = {}
    for item, quantity in order["items"].items():
        price = get_price(restaurant, item)
        subtotals[item] = (quantity, price, round(quantity * price, 2))
    return subtotals


def calculate_total(restaurant, table):
    # Suma todos los subtotales para sacar el total de la cuenta
    subtotals = calculate_subtotals(restaurant, table)
    return round(sum(sub for _, _, sub in subtotals.values()), 2)


def print_bill(restaurant, table):
    # Enseña la cuenta por pantalla: una línea por producto y el total al final
    total = calculate_total(restaurant, table)
    bill = Table(title=f"🧾 CUENTA MESA {table}", caption=restaurant.restaurant_name, show_footer=True)
    bill.add_column("Cant.", justify="right")
    bill.add_column("Producto", style="cyan", footer="TOTAL")
    bill.add_column("Precio", justify="right")
    bill.add_column("Subtotal", justify="right", style="green", footer=f"{total:.2f} $")

    for item, (qty, price, sub) in calculate_subtotals(restaurant, table).items():
        bill.add_row(str(qty), item, f"{price:.2f} $", f"{sub:.2f} $")

    print(bill)


def load_history():
    # Lee el historial del json. Si el archivo no existe o está vacío o mal
    # escrito, devuelve una lista vacía para que el programa no se rompa.
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_history(history):
    # Guarda la lista del historial en el json
    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4, ensure_ascii=False)


def charge_table(restaurant, table):
    # Cobra la cuenta de una mesa. Devuelve True si se ha cobrado y False si no.

    # 1. Comprobamos que la mesa tiene un pedido activo
    if table not in restaurant.orders:
        print("Esta mesa no tiene ningún pedido activo.")
        return False

    order = restaurant.orders[table]

    # 2. Solo se puede cobrar si el cocinero ya lo ha dejado listo
    if order["status"] != READY_STATUS:
        print(f"El pedido aún no está listo (estado: {order['status']}). "
              "No se puede cobrar todavía.")
        return False

    # 3. Enseñamos la cuenta y pedimos confirmación antes de cobrar
    print_bill(restaurant, table)
    total = calculate_total(restaurant, table)

    confirm = input("¿Confirmar el cobro? (s/n): ").strip().lower()
    if confirm != "s":
        print("Cobro cancelado.")
        return False

    # 4. Sumamos el total al dinero del restaurante
    restaurant.money += total

    # 5. Guardamos el pedido en el historial con fecha, mesa, camarero,
    # productos y total
    history = load_history()
    history.append({
        "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "mesa": table,
        "camarero": order["waiter"],
        "items": dict(order["items"]),
        "total": total,
    })
    save_history(history)

    # 6. Borramos el pedido de los activos y liberamos la mesa
    del restaurant.orders[table]

    # discard() no da error si la mesa ya no está en occupied_tables
    # (remove() sí daría un KeyError si no estuviera)
    restaurant.occupied_tables.discard(table)

    print(f"Cobrado {total:.2f} $. ¡Gracias por su visita!")
    return True