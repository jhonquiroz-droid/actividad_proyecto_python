from productos import Productos_cal
from tabulate import tabulate

# Instancia para gestionar productos
gestor_productos = Productos_cal()

def solicitar_entero(mensaje, minimo=None):
    while True:
        try:
            valor = int(input(mensaje))
            if minimo is not None and valor < minimo:
                print(f"El valor debe ser mayor o igual a {minimo}.")
                continue
            return valor
        except ValueError:
            print("Por favor, ingresa un número entero válido.")

def solicitar_decimal(mensaje, minimo=None):
    while True:
        try:
            valor = float(input(mensaje))
            if minimo is not None and valor < minimo:
                print(f"El valor debe ser mayor o igual a {minimo}.")
                continue
            return valor
        except ValueError:
            print("Por favor, ingresa un número válido.")

def solicitar_texto(mensaje):
    while True:
        texto = input(mensaje).strip()
        if texto == "":
            print("Este campo no puede estar vacío.")
        else:
            return texto

def mostrar_menu():
    opcion = 0
    while opcion != 5:
        print("\n==============================")
        print("   MENÚ DE INVENTARIO TIENDA")
        print("==============================")
        print("  1) Insertar Producto")
        print("  2) Eliminar Producto")
        print("  3) Modificar Producto")
        print("  4) Mostrar Productos")
        print("  5) Salir")
        print("==============================")

        try:
            opcion = int(input("Selecciona una opción: "))
            print()

            if opcion == 1:
                print("=== Insertar Producto ===")
                nombre = solicitar_texto("Nombre del producto: ")
                descripcion = solicitar_texto("Descripción: ")
                precio = solicitar_decimal("Precio: ", minimo=0)
                exisinvent = solicitar_entero("Cantidad en stock: ", minimo=0)

                resultado = gestor_productos.insertar_producto(nombre, descripcion, precio, exisinvent)
                if resultado > 0:
                    print("Producto insertado correctamente.")
                else:
                    print("No se pudo insertar el producto.")

            elif opcion == 2:
                print("=== Eliminar Producto ===")
                id_producto = solicitar_entero("ID del producto a eliminar: ", minimo=1)
                resultado = gestor_productos.eliminar_producto_por_id(id_producto)
                if resultado > 0:
                    print("Producto eliminado correctamente.")
                else:
                    print("El producto no existe.")

            elif opcion == 3:
                print("=== Modificar Producto ===")
                id_producto = solicitar_entero("ID del producto a modificar: ", minimo=1)
                producto = gestor_productos.buscar_producto_por_id(id_producto)

                if producto is None:
                    print("El producto no existe.")
                else:
                    encabezados = ["ID", "Nombre", "Descripción", "Precio", "exisinvent"]
                    print("Producto actual:")
                    print(tabulate([producto], headers=encabezados, tablefmt="grid"))
                    print()

                    nombre = solicitar_texto("Nuevo nombre: ")
                    descripcion = solicitar_texto("Nueva descripción: ")
                    precio = solicitar_decimal("Nuevo precio: ", minimo=0)
                    exisinvent = solicitar_entero("Nuevo stock: ", minimo=0)

                    resultado = gestor_productos.actualizar_producto(id_producto, nombre, descripcion, precio, exisinvent)
                    if resultado > 0:
                        print("Producto modificado correctamente.")
                    else:
                        print("No se pudo modificar el producto.")

            elif opcion == 4:
                print("=== Lista de Productos ===")
                productos = gestor_productos.obtener_todos_los_productos()

                if productos:
                    encabezados = ["ID", "Nombre", "Descripción", "Precio", "exisinvent"]
                    print(tabulate(productos, headers=encabezados, tablefmt="grid"))
                else:
                    print("No hay productos registrados.")

            elif opcion == 5:
                print("Saliendo del sistema...")

            else:
                print("Opción no válida. Intenta nuevamente.")

        except ValueError:
            print("Opción inválida. Ingresa un número entre 1 y 5.")

if __name__ == "__main__":
    mostrar_menu()
