from cuentas import load_history


class Manager:
    def __init__(self, restaurant):
        self.restaurant = restaurant

    def show_money_and_sales(self):
        history = load_history()
        total_sales = sum(sale["total"] for sale in history)
        print(f"\nDinero actual del restaurante: {self.restaurant.money:.2f} $")
        print(f"Pedidos cobrados: {len(history)}")
        print(f"Ventas totales: {total_sales:.2f} $")

    def show_inventory(self):
        print("\n--- INVENTARIO ---")
        for ingredient, quantity in sorted(self.restaurant.ingredients.items()):
            print(f"  {ingredient:<25} {quantity}")

    def replenish(self):
        self.show_inventory()
        ingredient = input("\nIngrediente a reponer: ").strip()

        if ingredient not in self.restaurant.ingredients:
            print("Ese ingrediente no existe en el inventario.")
            return

        try:
            quantity = int(input("Cantidad a añadir: "))
        except ValueError:
            print("Introduce un número entero.")
            return

        if self.restaurant.replenish_stock(ingredient, quantity):
            self.restaurant.save_inventory()
            print(f"Repuesto: {ingredient} -> {self.restaurant.ingredients[ingredient]}")
        else:
            print("Cantidad no válida.")

    def show_history(self):
        history = load_history()
        if not history:
            print("Todavía no hay pedidos en el historial.")
            return
        print("\n--- HISTORIAL ---")
        for sale in history:
            items = ", ".join(f"{q}x {i}" for i, q in sale["items"].items())
            print(f"{sale['fecha']} | Mesa {sale['mesa']} | "
                  f"{sale['camarero']} | {sale['total']:.2f} $")
            print(f"     {items}")


def menu_manager(restaurant):
    manager = Manager(restaurant)
    print("Has seleccionado ser gerente.")

    while True:
        print("\n--- PANEL GERENTE ---")
        print("1. Ver dinero y ventas")
        print("2. Ver inventario")
        print("3. Reponer ingredientes")
        print("4. Ver historial de pedidos")
        print("5. Volver al inicio")

        option = input("Seleccione una opción: ").strip()

        if option == "1":
            manager.show_money_and_sales()
        elif option == "2":
            manager.show_inventory()
        elif option == "3":
            manager.replenish()
        elif option == "4":
            manager.show_history()
        elif option == "5":
            break
        else:
            print("Opción no válida.")