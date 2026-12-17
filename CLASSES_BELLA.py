# CLASS ORDER: 
#Contiene las dos clases base del programa:
#   Restaurant: guarda los datos que comparten todos los roles (menús, mesas,
#               pedidos, inventario, camareros y dinero).
#   Client:     guarda el estado del cliente (si está dentro, su mesa y su ticket).

# json sirve para leer y guardar los archivos de datos.
# rich sirve para mostrar colores y tablas en la terminal

import json
from rich import print
from rich.table import Table

# Se crea un solo restaurante en el archivo principal y todos los roles lo comparten
class Restaurant:

    restaurant_name = "CRUSTACIO CRUJIENTE"
    
    # Se ejecuta al crear el restaurante y prepara todos sus datos
    def __init__(self):

        # Camareros registrados (se pierden al cerrar el programa)
        self.waiters = {}

        # Recetas: qué ingredientes lleva cada producto
        with open ("DATOS/recetas_BELLA.json", "r", encoding="utf-8") as file:
            recipe_data = json.load(file)

        self.recipes = recipe_data
        self.client = None

        # LOAD MENU FROM JSON

        with open ("DATOS/menu_BELLA.json", "r", encoding="utf-8") as file:
            menu_data = json.load(file)

        self.food_menu = menu_data["food_menu"]
        self.drink_menu = menu_data["drink_menu"]

    # Número de mesas y conjunto de las que están ocupadas
        self.tables = 10
        self.occupied_tables = set()

     # Pedidos activos, organizados por número de mesa
        self.orders = {}

      # Dinero inicial del restaurante
        self.money = 500

        #LOAD INVENTORY

        with open ("DATOS/inventario_BELLA.json", "r", encoding="utf-8") as file:
            self.ingredients = json.load(file)

    # Registra un camarero. Devuelve False si ya existía.
    # La clave va en minúsculas para no distinguir mayúsculas.
    def register_waiter(self, nombre, apellido, pin):
        key = (nombre.lower(), apellido.lower())

        if key in self.waiters:
            return False

        self.waiters[key] = {
            "nombre": nombre,
            "apellido": apellido,
            "pin": pin
        }
        return True

    # Busca un camarero por nombre y apellido. Devuelve None si no existe.
    def find_waiter(self, nombre, apellido):
        key = (nombre.lower(), apellido.lower())
        return self.waiters.get(key)
        
    # Guarda las cantidades actuales en el archivo del inventario
    def save_inventory(self):

        with open("DATOS/inventario_BELLA.json", "w", encoding="utf-8") as file:
            json.dump(self.ingredients, file, indent=4)

    # DISPLAY MENUS:

# Muestra la comida y sus precios en una tabla
    def display_food_menu(self):
        table = Table(title="🍔 FOOD MENU")
        table.add_column("Producto", style="cyan")
        table.add_column("Precio", justify="right", style="green")

        for food, details in self.food_menu.items():
            table.add_row(food, f"{details['price']:.2f} $")

        print(table)
     #Muestra las bebidas y sus precios en una tabla
    def display_drink_menu(self):
        table = Table(title="🥤 DRINK MENU")
        table.add_column("Producto", style="cyan")
        table.add_column("Precio", justify="right", style="green")

        for drink, details in self.drink_menu.items():
            table.add_row(drink, f"{details['price']:.2f} $")

        print(table)



# INVENTORY:

    # Comprueba si hay cantidad suficiente de un ingrediente
    def check_stock(self, ingredient, quantity):
        if ingredient not in self.ingredients:
            return False

        return self.ingredients[ingredient] >= quantity

# Gasta ingredientes. Devuelve False si no se puede.
    def remove_stock(self, ingredient, quantity):
        if quantity <= 0 or not self.check_stock(ingredient, quantity):
            return False

        self.ingredients[ingredient] -= quantity
        return True
    
 # Repone un ingrediente que ya existe en el inventario
    def replenish_stock(self, ingredient, quantity):
        if ingredient not in self.ingredients or quantity <= 0:
            return False

        self.ingredients[ingredient] += quantity
        return True

# ORDERS

# Añade un producto al pedido de una mesa. Devuelve False si no es válido.
    def add_order(self, table, item, quantity, waiter=None):

         # La mesa debe existir y la cantidad ser positiva
        if table < 1 or table > self.tables or quantity <= 0:
            return False

    # El producto debe estar en la carta
        if item not in self.food_menu and item not in self.drink_menu:
            return False

        # No se puede añadir nada a un pedido que ya no está pendiente
        if table in self.orders and self.orders[table]["status"] != "Pending":
            return False

    # Si la mesa no tenía pedido, se crea uno nuevo
        if table not in self.orders:
            self.orders[table] = {
                "items": {}, 
                "waiter": waiter, 
                "status": "Pending"
            }
    # Si el producto ya estaba pedido, se suma la cantidad
        if item in self.orders[table]["items"]:
            self.orders[table]["items"][item] += quantity
        else: 
            self.orders[table]["items"][item] = quantity

        return True

# Representa al cliente y lo que puede hacer
class Client:
    # Al principio el cliente está fuera, sin mesa y sin ticket del baño
    def __init__(self, restaurant):
        self.restaurant = restaurant
        self.bathroom_ticket = False
        self.food = None
        self.drink = None
        self.in_restaurant = False
        self.table = None

# Muestran la carta usando las funciones del class restaurante
    def view_food_menu(self):
        self.restaurant.display_food_menu()

    def view_drink_menu(self):
        self.restaurant.display_drink_menu()

# Sienta al cliente en una mesa libre (el menú del cliente hace
    # este proceso por su cuenta y no usa esta función)
    def enter_restaurant(self):
        if self.in_restaurant:
            print("Ya estás dentro del restaurante.")
            return False

        available_tables = [
            mesa for mesa in range(1, self.restaurant.tables + 1)
            if mesa not in self.restaurant.occupied_tables
        ]

        if not available_tables:
            print("no hay mesas disponibles en este momento.")
            return False

        print(f"Mesas disponibles: {available_tables}")

        try:
            mesa = int(input("Elige una mesa (1-10):"))
        except ValueError:
            print("Entrada no válida. Debes ingresar un número.")
            return False

        if mesa not in available_tables:
            print("Mesa no disponible.")
            return False

        self.table = mesa
        self.in_restaurant = True
        self.restaurant.occupied_tables.add(mesa)

        print(f"Bienvenido al restaurante {self.restaurant.restaurant_name}. Te has sentado en la mesa {mesa}.")
        return True

 # Hace un pedido para la mesa del cliente (el menú del cliente llama
    # directamente a add_order y no usa esta función)
    def place_order(self, item, quantity):
        if not self.in_restaurant or self.table is None:
            print("Primero debes entrar y sentarte.")
            return False

        return self.restaurant.add_order(
            self.table, item, quantity, waiter="Cliente (Mesa)")
