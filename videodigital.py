# Fase 5 - Fundamentos de Programacion
# Problema 4: Videoteca digital

# Matriz con los datos de las peliculas
# [Titulo, Anio de lanzamiento, Calificacion, Genero]

videoteca = [
    ["Intensamente 2", 2024, 8.0, "Animacion"],
    ["Coco", 2017, 8.4, "Animacion"],
    ["Dune: Parte Dos", 2024, 8.5, "Ciencia ficcion"],
    ["Avatar: El camino del agua", 2022, 7.5, "Ciencia ficcion"],
    ["Oppenheimer", 2023, 8.3, "Drama"],
    ["Spider-Man: A traves del Spider-Verso", 2023, 8.6, "Animacion"],
    ["El origen", 2010, 8.8, "Ciencia ficcion"],
    ["Robot salvaje", 2024, 8.2, "Animacion"]
]

# Criterios de busqueda
calificacion_minima = 8.0
anio_limite = 2020


# Funcion que cuenta las peliculas que cumplen
# con los dos criterios establecidos

def contar_titulos(matriz, calificacion, anio):
    contador = 0

    for pelicula in matriz:
        titulo = pelicula[0]
        lanzamiento = pelicula[1]
        nota = pelicula[2]

        if nota >= calificacion and lanzamiento >= anio:
            contador += 1
            print(titulo, "-", lanzamiento, "-", nota)

    return contador


# Programa principal

print("REPORTE DE LA VIDEOTECA")
print("Calificacion minima:", calificacion_minima)
print("Anio de lanzamiento desde:", anio_limite)
print("--------------------------------")

total = contar_titulos(
    videoteca,
    calificacion_minima,
    anio_limite
)

print("--------------------------------")
print("Total de titulos que cumplen:", total)
