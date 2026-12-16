# Importamos la clase Restaurant y el menú de cada rol desde sus archivos
from turtle import title

from CLASSES_BELLA import Restaurant
from Client_Diego import menu_cliente
from Camarero_Diego import menu_camarero
from cook_Alejandro import menu_cook
from manager_Alejandro import menu_manager

from rich import print
from rich.panel import Panel
import pyfiglet



def main():
    # Creamos el restaurante UNA sola vez. Todos los roles reciben este mismo
    # objeto, así comparten los pedidos, el inventario y el dinero.
    restaurant = Restaurant()
    title = pyfiglet.figlet_format("Crustacio\nCrujiente")
    print(Panel.fit(title, style="bold yellow", subtitle="Restaurante"))

    # El programa se repite hasta que se elige salir
    while True:
        print("1. Cliente")
        print("2. Camarero")
        print("3. Cocinero")
        print("4. Gerente")
        print("5. Salir")

        option = input("¿Qué rol quieres usar?: ").strip()

        # Según el rol elegido, llamamos al menú de ese rol pasándole el restaurante
        if option == "1":
            menu_cliente(restaurant)
        elif option == "2":
            menu_camarero(restaurant)
        elif option == "3":
            menu_cook(restaurant)
        elif option == "4":
            menu_manager(restaurant)
        elif option == "5":
            # Antes de salir guardamos el inventario en el json
            restaurant.save_inventory()
            print("¡Hasta pronto!")
            break
        else:
            print("Opción no válida.")


# Esto hace que main() solo se ejecute si abrimos este archivo directamente,
# y no si otro archivo lo importa
if __name__ == "__main__":
    main()
