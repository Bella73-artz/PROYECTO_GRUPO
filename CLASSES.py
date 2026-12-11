# CLASS ORDER: 
# restaurant, - menus, tables, ingredients, money, orders. 
# client, - customer actions and decisions.. METHODS: enter restaurant, bathroom, sit_down, view_menu, place_order, wait for food, pay bill
# cook, - preparing food and managing kitchen orders
# waiter, - taking orders, serving food, bathroom tickets
# manager - finances, staff, and restaurant management


class Restaurant:

    restaurant_name = "CRUSTACIO CRUJIENTE"
    
    def __init__(self):

        self.food_menu = {
            "Krabby Patty": {
                "price": 1.25,
                "time": 5
            },
            "Double Krabby Patty": {
                "price": 1.50,
                "time": 6
            },
            "Triple Krabby Patty": {
                "price": 3.00,
                 "time": 7 
            },
            "Coral Bits": { 
                "price": 1.00,
                "time": 4
            },
            "Kelp Rings": {
                "price": 1.50,
                "time": 5
            },
            "Krabby Meal": {
                "price": 3.50,
                "time": 10
            }
        }
        self.drink_menu = {
            "Kelp Shake": {
                "price": 2.00
            }, 
            "Seafoam Soda": {
                "price": 2.15
            },
            "Mineral Seawater": {
                "price": 1.00
            }
        }

        self.tables = 10
        self.orders = []

        self.ingredients = {
            "Bread Bun": 20,
            "Burger Patty": 20,
            "Tomato": 20,
            "Lettuce": 20,
            "Gurkins": 20,
            "Coral": 20,
            "Kelp": 20
        }
        self.money = 500

    def display_food_menu(self):
        print("---- FOOD MENU ----")

        for food, details in self.food_menu.items():
            print(food, "-", details["price"], "$")

    def display_drink_menu(self):
        print("---- DRINK MENU ----")

        for drink, details in self.drink_menu.items():
            print(drink, "-", details["price"], "$")

    def placing_order(self):
        print("Placing order...")



class Client:
    def __init__(self, restaurant):
        self.restaurant = restaurant
        self.bathroom_ticket = False
        self.food = None
        self.drink = None

    def view_food_menu(self):
        self.restaurant.display_food_menu()

    def view_drink_menu(self):
            self.restaurant.display_drink_menu()

    def place_order(self):
        print("placing order...")

    def enter_restaurant(self):
        pass

    




"""
for testing:

restaurant = Restaurant()
client = Client(restaurant)
client.view_food_menu()
client.view_drink_menu()
"""