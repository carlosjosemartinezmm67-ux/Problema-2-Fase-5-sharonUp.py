"""
Fase 5 - Evaluación Final POA: Fundamentos de Programación
Problema 2: Promoción en menú de restaurante mediante matriz y función.
"""


def crear_menu() -> list[list]:
    """Retorna una matriz con al menos 6 productos: [Nombre, Categoría, Precio base]."""
    return [
        ["Jugo natural grande", "Bebidas", 18000],
        ["Gaseosa personal", "Bebidas", 6000],
        ["Bandeja paisa", "Platos fuertes", 32000],
        ["Arroz con pollo", "Platos fuertes", 14000],
        ["Flan de caramelo", "Postres", 16000],
        ["Empanada de carne", "Entradas", 4500],
    ]


def calcular_precio_final(
    categoria: str,
    precio_base: float,
    categoria_objetivo: str,
    umbral_precio: float,
    porcentaje_descuento: float,
) -> float:
    """
    Calcula el precio final aplicando el descuento solo si el producto pertenece
    a la categoría objetivo y su precio base es mayor al umbral establecido.
    """
    aplica_promocion = (categoria == categoria_objetivo) and (precio_base > umbral_precio)
    if aplica_promocion:
        return precio_base * (1 - porcentaje_descuento)
    return precio_base


def mostrar_reporte_menu(
    menu: list[list],
    categoria_objetivo: str,
    umbral_precio: float,
    porcentaje_descuento: float,
) -> None:
    """Recorre la matriz del menú y muestra el precio base y final de cada producto."""
    porcentaje_texto = int(round(porcentaje_descuento * 100))
    print("=" * 72)
    print("MENÚ DEL RESTAURANTE - APLICACIÓN DE PROMOCIÓN")
    print(
        f"Regla: {porcentaje_texto}% de descuento en '{categoria_objetivo}' "
        f"si el precio base es mayor a ${umbral_precio:,.0f}"
    )
    print("=" * 72)

    for producto in menu:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        precio_final = calcular_precio_final(
            categoria=categoria,
            precio_base=precio_base,
            categoria_objetivo=categoria_objetivo,
            umbral_precio=umbral_precio,
            porcentaje_descuento=porcentaje_descuento,
        )

        print(
            f"Producto: {nombre:<20} | "
            f"Base: ${precio_base:>8,.0f} | "
            f"Final: ${precio_final:>8,.0f}"
        )


def main() -> None:
    menu = crear_menu()
    categoria_objetivo = "Bebidas"
    umbral_precio = 10000
    porcentaje_descuento = 0.15  # 15 %

    mostrar_reporte_menu(
        menu=menu,
        categoria_objetivo=categoria_objetivo,
        umbral_precio=umbral_precio,
        porcentaje_descuento=porcentaje_descuento,
    )


if __name__ == "__main__":
    main()