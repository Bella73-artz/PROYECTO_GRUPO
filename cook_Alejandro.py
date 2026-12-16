import time
from rich import print
from rich.panel import Panel

# Nombre de la clave del tiempo de preparación en el menú
TIME_KEYS = ("time",)
# Para no esperar el tiempo real: cada unidad de tiempo del menú dura 0.1 segundos
TIME_SCALE = 0.1
# Y como máximo se espera 5 segundos por pedido
MAX_WAIT = 5


class Cook:
    def __init__(self, restaurant):
        # Guarda el restaurante (el mismo que usan todos los roles, así compartimos
        # pedidos e inventario) y coge las recetas que ya tiene el restaurante.
        self.restaurant = restaurant
        self.recipes = restaurant.recipes

    def _menu_entry(self, item):
        # Busca el producto en el menú de comida y, si no está, en el de bebida.
        # Si no está en ninguno devuelve un diccionario vacío.
        if item in self.restaurant.food_menu:
            return self.restaurant.food_menu[item]
        return self.restaurant.drink_menu.get(item, {})

    def get_prep_time(self, item):
        # Devuelve el tiempo de preparación de un producto mirando en su entrada
        # del menú. Si no encuentra la clave, devuelve 0 (se prepara al instante).
        entry = self._menu_entry(item)
        for key in TIME_KEYS:
            if key in entry:
                return entry[key]
        return 0

    def get_recipe(self, item):
        # Devuelve los ingredientes de un producto como {ingrediente: cantidad}.
        # Primero mira si los trae el propio menú y, si no, en las recetas.
        entry = self._menu_entry(item)
        recipe = entry.get("ingredients") or self.recipes.get(item, {})
        if isinstance(recipe, dict) and "ingredients" in recipe:
            recipe = recipe["ingredients"]
        return recipe if isinstance(recipe, dict) else {}

    def ingredients_needed(self, order):
        # Suma los ingredientes de todo el pedido.
        # Ejemplo: 2 hamburguesas que llevan 1 carne cada una -> 2 de carne.
        needed = {}
        for item, quantity in order["items"].items():
            for ingredient, amount in self.get_recipe(item).items():
                needed[ingredient] = needed.get(ingredient, 0) + amount * quantity
        return needed

    def pending_orders(self):
        # Devuelve solo los pedidos que todavía no se han empezado a preparar
        return {t: o for t, o in self.restaurant.orders.items()
                if o["status"] == "Pending"}

    def show_orders(self):
        # Enseña todos los pedidos con su mesa, estado, camarero y productos
        orders = self.restaurant.orders
        if not orders:
            print("No hay pedidos en cocina.")
            return
        for table, order in sorted(orders.items()):
            print(f"Mesa {table} | Estado: {order['status']} | "
                  f"Camarero: {order['waiter']}")
            for item, quantity in order["items"].items():
                print(f"   - {quantity}x {item}")

    def prepare_order(self, table):
        restaurant = self.restaurant

        # 1. Comprobamos que la mesa tiene pedido
        if table not in restaurant.orders:
            print("Esa mesa no tiene pedido.")
            return False

        order = restaurant.orders[table]

        # 2. Solo se pueden preparar los pedidos pendientes
        if order["status"] != "Pending":
            print(f"Este pedido no está pendiente (estado: {order['status']}).")
            return False

        # 3. Miramos si hay ingredientes para todo el pedido antes de empezar.
        # Si falta alguno, no preparamos nada y decimos cuál falta.
        needed = self.ingredients_needed(order)
        missing = [(ing, qty, restaurant.ingredients.get(ing, 0))
                   for ing, qty in needed.items()
                   if not restaurant.check_stock(ing, qty)]

        if missing:
            print("No hay ingredientes suficientes:")
            for ing, qty, have in missing:
                print(f"   - {ing}: necesito {qty}, hay {have}")
            return False

        # 4. Descontamos los ingredientes del inventario y guardamos el json
        for ing, qty in needed.items():
            restaurant.remove_stock(ing, qty)
        restaurant.save_inventory()

        # 5. Cambiamos el estado a "Preparing" y simulamos la espera.
        # El tiempo total es la suma de (tiempo de cada producto x cantidad)
        order["status"] = "Preparing"
        total_time = sum(self.get_prep_time(item) * qty
                         for item, qty in order["items"].items())
        wait = min(total_time * TIME_SCALE, MAX_WAIT)

        print(f"Preparando el pedido de la mesa {table}...")
        time.sleep(wait)

        # 6. Pedido terminado: pasa a "Ready" y ya se puede cobrar
        order["status"] = "Ready"
        print(f"¡Pedido de la mesa {table} listo!")
        return True


def menu_cook(restaurant):
    # Menú del cocinero, se llama desde main
    cook = Cook(restaurant)
    print("Has seleccionado ser cocinero.")

    while True:
        print(Panel.fit(
            "1. Ver pedidos\n"
            "2. Preparar un pedido\n"
            "3. Volver al inicio\n",
            title="👨‍🍳 PANEL COCINERO", border_style="cyan"))

        option = input("Seleccione una opción: ").strip()

        if option == "1":
            cook.show_orders()
        elif option == "2":
            pending = cook.pending_orders()
            if not pending:
                print("No hay pedidos pendientes.")
                continue
            print("Mesas con pedido pendiente:", sorted(pending))
            # Si escriben algo que no es un número, avisamos en vez de romper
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