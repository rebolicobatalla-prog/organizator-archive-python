"""
inventario.py
Script para gestionar el inventario de un negocio de compra y reventa.
Permite agregar productos, ver el inventario, registrar ventas y calcular ganancias.
Autor: Miguel Gonzalez Torres
"""

import csv
import os

ARCHIVO = "inventario.csv"
CAMPOS = ["nombre", "cantidad", "precio_compra", "precio_venta"]


def cargar_inventario():
    """Lee el archivo CSV y devuelve una lista de productos."""
    if not os.path.exists(ARCHIVO):
        return []
    with open(ARCHIVO, "r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def guardar_inventario(productos):
    """Guarda la lista de productos en el archivo CSV."""
    with open(ARCHIVO, "w", newline="", encoding="utf-8") as f:
        escritor = csv.DictWriter(f, fieldnames=CAMPOS)
        escritor.writeheader()
        for p in productos:
            escritor.writerow(p)


def agregar_producto(productos):
    """Añade un producto nuevo al inventario."""
    nombre = input("Nombre del producto: ").strip()
    if not nombre:
        print("❌ El nombre no puede estar vacío.")
        return
    try:
        cantidad = int(input("Cantidad: "))
        precio_compra = float(input("Precio de compra (USD): "))
        precio_venta = float(input("Precio de venta (USD): "))
    except ValueError:
        print("❌ Debes escribir números válidos.")
        return

    if precio_venta < precio_compra:
        print("⚠️  Aviso: el precio de venta es menor que el de compra.")

    productos.append({
        "nombre": nombre,
        "cantidad": cantidad,
        "precio_compra": precio_compra,
        "precio_venta": precio_venta,
    })
    guardar_inventario(productos)
    print(f"✅ Producto '{nombre}' agregado correctamente.")


def ver_inventario(productos):
    """Muestra el inventario con la ganancia potencial."""
    if not productos:
        print("📭 El inventario está vacío.")
        return

    print("\n" + "=" * 70)
    print(f"{'Producto':<25}{'Cant.':<8}{'Compra':<10}{'Venta':<10}{'Ganancia'}")
    print("=" * 70)
    total_potencial = 0
    for p in productos:
        ganancia_unidad = float(p["precio_venta"]) - float(p["precio_compra"])
        ganancia_total = ganancia_unidad * int(p["cantidad"])
        total_potencial += ganancia_total
        print(f"{p['nombre']:<25}{p['cantidad']:<8}"
              f"${float(p['precio_compra']):<9.2f}"
              f"${float(p['precio_venta']):<9.2f}"
              f"${ganancia_total:.2f}")
    print("=" * 70)
    print(f"Ganancia potencial total: ${total_potencial:.2f}")
    print("=" * 70 + "\n")


def registrar_venta(productos):
    """Resta unidades del inventario y muestra la ganancia real."""
    if not productos:
        print("📭 No hay productos para vender.")
        return

    nombre = input("Nombre del producto a vender: ").strip()
    producto = next((p for p in productos if p["nombre"].lower() == nombre.lower()), None)

    if not producto:
        print("❌ Producto no encontrado.")
        return

    try:
        unidades = int(input("Cantidad a vender: "))
    except ValueError:
        print("❌ Cantidad inválida.")
        return

    if unidades > int(producto["cantidad"]):
        print(f"❌ Solo quedan {producto['cantidad']} unidades.")
        return

    ganancia = (float(producto["precio_venta"]) - float(producto["precio_compra"])) * unidades
    producto["cantidad"] = int(producto["cantidad"]) - unidades
    guardar_inventario(productos)
    print(f"✅ Vendidas {unidades} unidades de '{producto['nombre']}'. Ganancia: ${ganancia:.2f}")


def menu():
    """Menú principal del programa."""
    productos = cargar_inventario()

    while True:
        print("\n📦 INVENTARIO DE REVENTA")
        print("1. Agregar producto")
        print("2. Ver inventario")
        print("3. Registrar venta")
        print("4. Salir")
        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            agregar_producto(productos)
        elif opcion == "2":
            ver_inventario(productos)
        elif opcion == "3":
            registrar_venta(productos)
        elif opcion == "4":
            print("👋 ¡Hasta luego!")
            break
        else:
            print("❌ Opción no válida.")


if __name__ == "__main__":
    menu()
