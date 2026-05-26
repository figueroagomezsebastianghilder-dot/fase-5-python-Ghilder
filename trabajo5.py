#Nombre: Ghilder Sebastian figueroa gomez
#Grupo: 213022_329
#Programa: Fundamentos de programacion  
#Problema 4:

peliculas =[

    ["inception", 2010, 9, "ciencia ficcion"],
    ["avatar", 2009, 8, "Accion"],
    ["titanic", 1997, 7, "drama"],
    ["Coco", 2017, 9, "animacion"],
    ["interstellar", 2014, 10, "ciencia ficcion"],
    ["batman", 2022, 8, "Drama"],
    ["Dune", 2021, 9, "ciencia ficcion"]
]

calificacion_minima= int(input("Ingrese la calificacion minima: "))
ano_minimo= int(input("Ingrese el año minimo: "))

def contar_titulos(matriz, calificacion_minima, ano_minimo):
    contador = 0

    for pelicula in matriz:
        titulo=pelicula[0]
        ano=pelicula[1]
        calificacion=pelicula[2]

        if calificacion >= calificacion_minima and ano >= ano_minimo:
            contador += 1

    return contador

resultado = contar_titulos(peliculas, calificacion_minima, ano_minimo)
print("cantidad de titulos encontrados:", resultado)
