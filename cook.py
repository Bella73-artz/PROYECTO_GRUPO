import json
import time

RECIPES_FILE = "DATOS/recetas_BELLA.json"
TIME_KEYS = ("prep_time", "preparation_time", "time", "tiempo")
TIME_SCALE = 0.1
MAX_WAIT = 5


class Cook:
    def __init__(self, restaurant):
        self.restaurant = restaurant
        self.recipes = self._load_recipes()

    def _load_recipes(self):
        try:
            with open(RECIPES_FILE, "r", encoding="utf-8") as file:
                data = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            return {}
        if isinstance(data, dict) and "recipes" in data:
            return data["recipes"]
        return data

    def _menu_entry(self, item):
        if item in self.restaurant.food_menu:
            return self.restaurant.food_menu[item]
        return self.restaurant.drink_menu.get(item, {})

    def get_prep_time(self, item):
        entry = self._menu_entry(item)
        for key in TIME_KEYS:
            if key in entry:
                return entry[key]
        return 0

    def get_recipe(self, item):
        entry = self._menu_entry(item)
        recipe = entry.get("ingredients") or self.recipes.get(item, {})
        if isinstance(recipe, dict) and "ingredients" in recipe:
            recipe = recipe["ingredients"]
        return recipe if isinstance(recipe, dict) else {}

    def ingredients_needed(self, order):
        needed = {}
        for item, quantity in order["items"].items():
            for ingredient, amount in self.get_recipe(item).items():
                needed[ingredient] = needed.get(ingredient, 0) + amount * quantity
        return needed

    def pending_orders(self):
        return {t: o for t, o in self.restaurant.orders.items()
                if o["status"] == "Pending"}

    def show_orders(self):
        orders = self.restaurant.orders
        if not orders:
            print("No hay pedidos en cocina.")
            return
        for table, order in sorted(orders.items()):
            print(f"\nMesa {table} | Estado: {order['status']} | "
                  f"Camarero: {order['waiter']}")
            for item, quantity in order["items"].items():
                print(f"   - {quantity}x {item}")

    def prepare_order(self, table):
        restaurant = self.restaurant

        if table not in restaurant.orders:
            print("Esa mesa no tiene pedido.")
            return False

        order = restaurant.orders[table]

        if order["status"] != "Pending":
            print(f"Este pedido no está pendiente (estado: {order['status']}).")
            return False

        needed = self.ingredients_needed(order)
        missing = [(ing, qty, restaurant.ingredients.get(ing, 0))
                   for ing, qty in needed.items()
                   if not restaurant.check_stock(ing, qty)]

        if missing:
            print("No hay ingredientes suficientes:")
            for ing, qty, have in missing:
                print(f"   - {ing}: necesito {qty}, hay {have}")
            return False

        for ing, qty in needed.items():
            restaurant.remove_stock(ing, qty)
        restaurant.save_inventory()

        order["status"] = "Preparing"
        total_time = sum(self.get_prep_time(item) * qty
                         for item, qty in order["items"].items())
        wait = min(total_time * TIME_SCALE, MAX_WAIT)

        print(f"Preparando el pedido de la mesa {table}...")
        time.sleep(wait)

        order["status"] = "Ready"
        print(f"¡Pedido de la mesa {table} listo!")
        return True


def menu_cook(restaurant):
    cook = Cook(restaurant)
    print("Has seleccionado ser cocinero.")

    while True:
        print("\n--- PANEL COCINERO ---")
        print("1. Ver pedidos")
        print("2. Preparar un pedido")
        print("3. Volver al inicio")

        option = input("Seleccione una opción: ").strip()

        if option == "1":
            cook.show_orders()
        elif option == "2":
            pending = cook.pending_orders()
            if not pending:
                print("No hay pedidos pendientes.")
                continue
            print("Mesas con pedido pendiente:", sorted(pending))
            try:
                table = int(input("Mesa a preparar: "))
            except ValueError:
                print("Introduce un número.")
                continue
            cook.prepare_order(table)
        elif option == "3":
            break
        else:
            print("Opción no válida.")