# Importamos la función que lee el historial de pedidos cobrados (está en Cuentas)
from Cuentas_alejandro import load_history
from rich import print
from rich.table import Table
from rich.panel import Panel

class Manager:
    def __init__(self, restaurant):
        # Guardamos el restaurante que nos pasan desde main. Es el mismo para todos
        # los roles, así el gerente ve el dinero y el inventario reales.
        self.restaurant = restaurant

    def show_money_and_sales(self):
        # Enseña el dinero actual, cuántos pedidos se han cobrado y lo vendido en total.
        # Los pedidos cobrados y las ventas salen del historial.
        history = load_history()
        total_sales = sum(sale["total"] for sale in history)
        table = Table(title="💰 DINERO Y VENTAS")
        table.add_column("Concepto", style="cyan")
        table.add_column("Valor", justify="right", style="green")
        table.add_row("Dinero actual del restaurante", f"{self.restaurant.money:.2f} $")
        table.add_row("Pedidos cobrados", str(len(history)))
        table.add_row("Ventas totales", f"{total_sales:.2f} $")
        print(table)

    def show_inventory(self):
        # Enseña los ingredientes y su cantidad, ordenados por nombre
        table = Table(title="📦 INVENTARIO")
        table.add_column("Ingrediente", style="cyan")
        table.add_column("Cantidad", justify="right", style="green")
        for ingredient, quantity in sorted(self.restaurant.ingredients.items()):
            table.add_row(ingredient, str(quantity))
        print(table)

    def replenish(self):
        # Primero enseñamos el inventario para que se vea qué hace falta reponer
        self.show_inventory()
        ingredient = input("Ingrediente a reponer: ").strip()

        # Comprobamos que el ingrediente existe
        if ingredient not in self.restaurant.ingredients:
            print("Ese ingrediente no existe en el inventario.")
            return

        # Si escriben algo que no es un número, avisamos en vez de romper
        try:
            quantity = int(input("Cantidad a añadir: "))
        except ValueError:
            print("Introduce un número entero.")
            return

        # replenish_stock devuelve False si la cantidad no es válida (por ejemplo, 0
        # o negativa). Si va bien, guardamos el inventario en el json.
        if self.restaurant.replenish_stock(ingredient, quantity):
            self.restaurant.save_inventory()
            print(f"Repuesto: {ingredient} -> {self.restaurant.ingredients[ingredient]}")
        else:
            print("Cantidad no válida.")

    def show_history(self):
        # Enseña todos los pedidos cobrados que hay guardados en historial.json
        history = load_history()
        if not history:
            print("Todavía no hay pedidos en el historial.")
            return
        table = Table(title="📜 HISTORIAL", show_lines=True)
        table.add_column("Fecha")
        table.add_column("Mesa", justify="right")
        table.add_column("Camarero", style="magenta")
        table.add_column("Productos", style="cyan")
        table.add_column("Total", justify="right", style="green")
        for sale in history:
            # Junta los productos del pedido en una sola línea, tipo "2x Krabby Patty"
            items = "\n".join(f"{q}x {i}" for i, q in sale["items"].items())
            table.add_row(sale["fecha"], str(sale["mesa"]), str(sale["camarero"]),
                          items, f"{sale['total']:.2f} $")
        print(table)


def menu_manager(restaurant):
    # Menú del gerente, se llama desde main
    manager = Manager(restaurant)
    print("Has seleccionado ser gerente.")

    while True:

        print(Panel.fit(
            "1. Ver dinero y ventas\n"
            "2. Ver inventario\n"
            "3. Reponer ingredientes\n"
            "4. Ver historial de pedidos\n"
            "5. Volver al inicio\n",
            title="💼 PANEL GERENTE", border_style="red"))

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
            # Salimos del bucle y volvemos al menú de roles
            break
        else:
            print("Opción no válida.")
