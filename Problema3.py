"""
Problema 3 - Fase 5 - Evaluacion Final POA
Inventario - Articulos a reabastecer
Matriz: [Codigo, Nombre, Stock actual, Stock minimo]
"""

def cantidad_a_pedir(stock_actual, stock_minimo):
    """Funcion (modulo) que determina la cantidad exacta a pedir."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def main():
    # Matriz con al menos 5 articulos
    inventario = [
        ["A001", "Cuaderno argollado", 12, 20],
        ["A002", "Lapiz HB", 45, 30],
        ["A003", "Borrador", 5, 15],
        ["A004", "Regla 30 cm", 30, 30],
        ["A005", "Colores x12", 8, 25],
        ["A006", "Pegante en barra", 0, 10],
    ]

    print("=" * 60)
    print(" INVENTARIO - ARTICULOS A REABASTECER")
    print("=" * 60)
    print(f"{'Nombre':<25} {'Stock Act.':<12} {'Stock Min.':<12} {'A Pedir':<10}")
    print("-" * 60)

    for articulo in inventario:
        codigo, nombre, stock_actual, stock_minimo = articulo
        pedir = cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"{nombre:<25} {stock_actual:<12} {stock_minimo:<12} {pedir:<10}")

    print("-" * 60)


if __name__ == "__main__":
    main()
