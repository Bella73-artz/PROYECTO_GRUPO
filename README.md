
# Crustacio Crujiente

Este programa en Python simula un restaurante, con cuatro roles: cliente, camarero, cocinero y gerente.

Todos los roles usan el mismo restaurante, así que si un cliente hace un pedido, el camarero lo ve, el cocinero lo prepara y el gerente puede mirar cómo ha cambiado el inventario y el dinero.


## Como ejecutarlo

Hay que tener Python istalado. Una vez istalado abrimos una terminal dentro del proyecto y ponemos:
```bash
  python main.py
```
Tambien tienes que tener instalado la libreria Rich: 
```bash
  python -m pip install rich pyfiglet


## Documentos

MAIN.PY: es el archivo que hay que ejecutar. Crea el restaurante y deja elegir el rol.

CLASSES_BELLA.py: la clase Restaurant (menús, mesas, pedidos, inventario y dinero) y la clase Client.

client_Diego.py: el menú del cliente.

Camarero_Diego.py: el menú del camarero (registro e inicio de sesión con PIN).

cook_Alejandro.py: la clase Cook y el menú del cocinero.

manager_Alejandro.py: la clase Manager y el menú del gerente.

Cuentas_alejandro.py: calcula las cuentas, cobra y guarda el historial.

DATOS: los archivos json con el menú, las recetas, el inventario y el historial.

## Función de cada rol

- Cliente: ve la carta, elige mesa, pide comida y bebida, pide la cuenta y paga, pide un ticket para ir al baño, habla con el bot de preguntas y sale del restaurante.

- Camarero: se registra y entra con su PIN, mira qué mesas están libres u ocupadas, toma pedidos, ve los pedidos activos y cobra las cuentas.

- Cocinero: mira los pedidos y prepara los que están pendientes. Al prepararlos se gastan los ingredientes del inventario.

- Gerente: mira el dinero y las ventas, el inventario, repone ingredientes y consulta el historial.


## Authors

- [@Bella73](https://github.com/Bella73)

- [@AlejandroSolidoLiquido](https://github.com/AlejandroSolidoLiquido)

- [@DiegoMartinezMartinez](https://github.com/DiegoMartinezMartinez)

