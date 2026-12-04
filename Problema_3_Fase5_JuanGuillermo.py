# Nombre: Juan Guillermo Botero Chaverra
# Grupo: 213022B_2204
# Programa: Ingeniería Multimedia
# Fase 5 - Evaluación Final POA

inventario = [
    ["A001", "Mouse", 4, 10],
    ["A002", "Teclado", 12, 10],
    ["A003", "Monitor", 3, 5],
    ["A004", "Audifonos", 8, 8],
    ["A005", "Camara", 2, 6]
]

def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

print("REPORTE DE INVENTARIO")

for articulo in inventario:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    print(nombre, "- Cantidad a pedir:", cantidad_pedir)