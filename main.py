from utils.helpers import *
from utils import db_manager
import sys

def mostrar_tabla(productos):
    if not productos:
        print("No hay productos para mostrar.")
        return
    
    print(f"{'ID':<5} {'NOMBRE':<20} {'DESCRIPCIÓN':<30} {'CANTIDAD':<10} {'PRECIO':<10} {'CATEGORÍA':<15}")
    print("-" * 90)
    for prod in productos:
        id, nombre, descripcion, cantidad, precio, categoria = prod
        print(f"{id:<5} {nombre:<20} {descripcion:<30} {cantidad:<10} {precio:<10.2f} {categoria:<15}")
    print("-" * 90)

def validar_input_string(mensaje):
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("Error: el texto no puede estar vacío.")

def menu_registrar():
    imprimir_titulo("Registrar Nuevo Producto")

    nombre = validar_input_string("Ingrese el nombre del producto: ")
    desc = input("Ingrese la descripción del producto: ").strip()
    cantidad = validar_input_int("Ingrese la cantidad del producto: ")
    precio = validar_input_float("Ingrese el precio del producto: ")
    categoria = input("Ingrese la categoría del producto: ").strip()
    
    if db_manager.registrar_producto(nombre, desc, cantidad, precio, categoria):
        imprimir_exito("Producto registrado exitosamente.")

def menu_mostrar():
    imprimir_titulo("Listado de Productos")
    productos = db_manager.obtener_productos()
    mostrar_tabla(productos)

def menu_actualizar():
    imprimir_titulo("Actualizar Producto")
    
    id_prod = validar_input_int("Ingrese el ID del producto a actualizar: ")

    producto_actual = db_manager.buscar_producto_por_id(id_prod)
    if not producto_actual:
        imprimir_error("Producto no encontrado.")
        return
    
    print(f"Editando: {producto_actual[1]}")
    print("Deje el campo vacío para mantener el valor actual.")

    nuevo_nombre = input(f"Nuevo nombre ({producto_actual[1]}): ").strip() or producto_actual[1]
    nuevo_desc = input(f"Nueva descripción ({producto_actual[2]}): ").strip() or producto_actual[2]

    cant_str = input(f"Nueva cantidad ({producto_actual[3]}): ").strip()
    nueva_cantidad = int(cant_str) if cant_str else producto_actual[3]

    precio_str = input(f"Nuevo precio ({producto_actual[4]}): ").strip()
    nuevo_precio = float(precio_str) if precio_str else producto_actual[4]

    nuevo_categoria = input(f"Nueva categoría ({producto_actual[5]}): ").strip() or producto_actual[5]

    if db_manager.actualizar_producto(id_prod, nuevo_nombre, nuevo_desc, nueva_cantidad, nuevo_precio, nuevo_categoria):
        imprimir_exito("Producto actualizado exitosamente.")

    productos = db_manager.obtener_productos()
    mostrar_tabla(productos)

def menu_principal():
    while True:
        imprimir_titulo("MENÚ PRINCIPAL")
        print("1. Registrar producto")
        print("2. Mostrar productos")
        print("3. Actualizar producto")
        print("4. Salir")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            menu_registrar()
        elif opcion == "2":
            menu_mostrar()
        elif opcion == "3":
            menu_actualizar()
        elif opcion == "4":
            print("Saliendo...")
            break
        else:
            imprimir_error("Opción inválida")

if __name__ == "__main__":
    menu_principal()
