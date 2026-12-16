import json
from datetime import datetime

HISTORY_FILE = "DATOS/historial.json"
READY_STATUS = "Ready"


def get_price(restaurant, item):
    if item in restaurant.food_menu:
        return restaurant.food_menu[item]["price"]
    return restaurant.drink_menu[item]["price"]


def calculate_subtotals(restaurant, table):
    order = restaurant.orders[table]
    subtotals = {}
    for item, quantity in order["items"].items():
        price = get_price(restaurant, item)
        subtotals[item] = (quantity, price, round(quantity * price, 2))
    return subtotals


def calculate_total(restaurant, table):
    subtotals = calculate_subtotals(restaurant, table)
    return round(sum(sub for _, _, sub in subtotals.values()), 2)


def print_bill(restaurant, table):
    print(f"===== CUENTA MESA {table} - {restaurant.restaurant_name} =====")
    for item, (qty, price, sub) in calculate_subtotals(restaurant, table).items():
        print(f"  {qty}x {item:<25} {price:>6.2f} $  =  {sub:>7.2f} $")
    print(f"  {'TOTAL':<34} {calculate_total(restaurant, table):>7.2f} $")
    print("=" * 45)


def load_history():
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_history(history):
    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4, ensure_ascii=False)


def charge_table(restaurant, table):
    if table not in restaurant.orders:
        print("Esta mesa no tiene ningún pedido activo.")
        return False

    order = restaurant.orders[table]

    if order["status"] != READY_STATUS:
        print(f"El pedido aún no está listo (estado: {order['status']}). "
              "No se puede cobrar todavía.")
        return False

    print_bill(restaurant, table)
    total = calculate_total(restaurant, table)

    confirm = input("¿Confirmar el cobro? (s/n): ").strip().lower()
    if confirm != "s":
        print("Cobro cancelado.")
        return False

    restaurant.money += total

    history = load_history()
    history.append({
        "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "mesa": table,
        "camarero": order["waiter"],
        "items": dict(order["items"]),
        "total": total,
    })
    save_history(history)

    del restaurant.orders[table]

# discard() doesn't produce an error if the table is already absent. (rather than remove(), which raises a KeyError if the table is not present)
    restaurant.occupied_tables.discard(table)

    print(f"Cobrado {total:.2f} $. ¡Gracias por su visita!")
    return True