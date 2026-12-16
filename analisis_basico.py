
#Tarea 1: Definición de Variables

nombre_producto = "Premium"    # str
precio_producto = 12.5       # float
cantidad_stock = 4502          # int
descuento_activo = True      # bool

print(f"El producto {nombre_producto} cuesta ${precio_producto}, hay {cantidad_stock} unidades en stock y ¿tiene descuento? {descuento_activo}")


#Tarea 2: Lógica de Negocio (Bucle + Condicional)

precios = [150.25, 51.90, 149.50, 72.33, 99.99, 101.60]

for precio in precios:
    if precio > 100:
        print(f"${precio} es Caro")
    else:
        print(f"${precio} es Económico")


#Tarea 3: Estructura de Datos Compleja

almacen = {
    "Computadoras": 15,
    "Teclados": 40,
    "Mouse": 60,
    "Monitores": 8
}

almacen["Auriculares"] = 25

print(f"Stock de Teclados: {almacen['Teclados']}")

print(almacen)


#Tarea 4: Modularización con Funciones
def resumen_estadistico(numeros):
    if not numeros:
        return {"suma": 0, "promedio": 0, "cantidad": 0}

    suma = sum(numeros)
    cantidad = len(numeros)
    promedio = suma / cantidad

    return {
        "suma": suma,
        "promedio": promedio,
        "cantidad": cantidad
    }

resultado = resumen_estadistico([10, 20, 30])
print(resultado)
