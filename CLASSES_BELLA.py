# CLASS ORDER: 
# restaurant, - menus, tables, ingredients, money, orders. 
# client, - customer actions and decisions.. METHODS: enter restaurant, bathroom, sit_down, view_menu, place_order, wait for food, pay bill
# cook, - preparing food and managing kitchen orders
# waiter, - taking orders, serving food, bathroom tickets
# manager - finances, staff, and restaurant management

import json

class Restaurant:

    restaurant_name = "CRUSTACIO CRUJIENTE"
    
    
    def __init__(self):

        self.waiters = {}

        with open ("DATOS/recetas_BELLA.json", "r", encoding="utf-8") as file:
            recipe_data = json.load(file)

        # LOAD MENU FROM JSON

        with open ("DATOS/menu_BELLA.json", "r", encoding="utf-8") as file:
            menu_data = json.load(file)

        self.food_menu = menu_data["food_menu"]
        self.drink_menu = menu_data["drink_menu"]

        self.tables = 10
        self.occupied_tables = set()

        self.orders = {}

        self.money = 500

        #LOAD INVENTORY

        with open ("DATOS/inventario_BELLA.json", "r", encoding="utf-8") as file:
            self.ingredients = json.load(file)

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

    def find_waiter(self, nombre, apellido):
        key = (nombre.lower(), apellido.lower())
        return self.waiters.get(key)
        
    
    def save_inventory(self):

        with open("DATOS/inventario_BELLA.json", "w", encoding="utf-8") as file:
            json.dump(self.ingredients, file, indent=4)

    # DISPLAY MENUS:

    def display_food_menu(self):
        print("---- FOOD MENU ----")

        for food, details in self.food_menu.items():
            print(food, "-", details["price"], "$")

    def display_drink_menu(self):
        print("---- DRINK MENU ----")

        for drink, details in self.drink_menu.items():
            print(drink, "-", details["price"], "$")

    

# INVENTORY:

    def check_stock(self, ingredient, quantity):
        if ingredient not in self.ingredients:
            return False

        return self.ingredients[ingredient] >= quantity

    def remove_stock(self, ingredient, quantity):
        if quantity <= 0 or not self.check_stock(ingredient, quantity):
            return False

        self.ingredients[ingredient] -= quantity
        return True

    def replenish_stock(self, ingredient, quantity):
        if ingredient not in self.ingredients or quantity <= 0:
            return False

        self.ingredients[ingredient] += quantity
        return True

# ORDERS

    def add_order(self, table, item, quantity, waiter=None):

        if table < 1 or table > self.tables or quantity <= 0:
            return False

        if item not in self.food_menu and item not in self.drink_menu:
            return False

        if table not in self.orders:
            self.orders[table] = {
                "items": {}, 
                "waiter": waiter, 
                "status": "Pending"
            }

        if item in self.orders[table]["items"]:
            self.orders[table]["items"][item] += quantity
        else: 
            self.orders[table]["items"][item] = quantity

        return True
    
    

class Client:
    def __init__(self, restaurant):
        self.restaurant = restaurant
        self.bathroom_ticket = False
        self.food = None
        self.drink = None
        self.in_restuarant = False
        self.table = False

    def view_food_menu(self):
        self.restaurant.display_food_menu()

    def view_drink_menu(self):
            self.restaurant.display_drink_menu()

    def place_order(self):
        print("placing order...")

    def enter_restaurant(self):
        pass



#test codes:

"""
restaurant = Restaurant()

restaurant.display_food_menu()

restaurant.display_drink_menu()

print(restaurant.check_stock("Burger Patty", 5))

restaurant.replenish_stock("Burger Patty", 20)

print(restaurant.ingredients["Burger Patty"])

restaurant.add_order(1, "Krabby Patty", 2)

print(restaurant.orders)

restaurant.save_inventory()

"""