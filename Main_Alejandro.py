from CLASSES_BELLA import Restaurant
from Client_Diego import menu_cliente
from Camarero_Diego import menu_camarero
from cook_Alejandro import menu_cook
from manager_Alejandro import menu_manager


def main():
    restaurant = Restaurant()

    while True:
        print(f"\n===== {restaurant.restaurant_name} =====")
        print("1. Cliente")
        print("2. Camarero")
        print("3. Cocinero")
        print("4. Gerente")
        print("5. Salir")

        option = input("¿Qué rol quieres usar?: ").strip()

        if option == "1":
            menu_cliente(restaurant)
        elif option == "2":
            menu_camarero(restaurant)
        elif option == "3":
            menu_cook(restaurant)
        elif option == "4":
            menu_manager(restaurant)
        elif option == "5":
            restaurant.save_inventory()
            print("¡Hasta pronto!")
            break
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    main()