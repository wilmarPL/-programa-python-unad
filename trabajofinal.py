# trabajo final
# trabajo final
catalogo = [
    ["Dune: Parte Dos", 2024, 8.8, "Ciencia ficción"],
    ["Oppenheimer", 2023, 8.5, "Drama"],
    ["El Padrino", 1972, 9.2, "Crimen"],
    ["Spider-Man: A Través del Spider-Verso", 2023, 8.7, "Animación"],
    ["Intensamente 2", 2024, 7.8, "Animación"],
    ["Batman: El Caballero de la Noche", 2008, 9.0, "Acción"],
    ["Pobres Criaturas", 2023, 8.0, "Comedia"],
    ["Rápidos y Furiosos 9", 2021, 5.2, "Acción"]
]


def contar_titulos(matriz, calificacion_minima, anio_minimo):
    contador = 0
    titulos_encontrados = []

    for pelicula in matriz:
        titulo = pelicula[0]
        anio = pelicula[1]
        calificacion = pelicula[2]

        # Debe cumplir ambas condiciones al mismo tiempo
        if calificacion >= calificacion_minima and anio >= anio_minimo:
            contador = contador + 1
            titulos_encontrados.append(titulo)

    return contador, titulos_encontrados


# búsqueda
umbral_calificacion = 8.0
anio_limite = 2023

# Llamamos a la función y mostramos el resultado
total, nombres = contar_titulos(catalogo, umbral_calificacion, anio_limite)

print("Total de títulos que cumplen los criterios:", total)
print("Películas encontradas:")
for nombre in nombres:
    print("-", nombre)
print("Total de títulos que cumplen los criterios:", total)