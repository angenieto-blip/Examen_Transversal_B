def menu():
    print(" Menu Principal ".center(36, "="))
    print("1. Cupos por Género")
    print("2. Búsqueda de películas por rango de precio")
    print("3. Actualizar precio de película")
    print("4. Agregar película")
    print("5. Eliminar película")
    print("6. Salir")
    print("="*36)

def leer_opcion():
    while True:
        try:
            opcion=int(input("Ingrese una opcion: \n"))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opcion valida")
                break
        except ValueError:
            print("Debe seleccionar una opcion valida")
            break

def validar_codigo(valor, peliculas):
    if len(valor)<1:
        return False
    if " " in valor:
        return False
    if valor in peliculas:
        return False
    return True

def validar_texto_vacio(valor):
    if len(valor)<1:
        return False
    return True

def validar_clasificacion(valor):
    return valor.upper() in ("A", "B", "C")

def validar_es_3d(valor):
    return valor.lower() in ("s", "n")

def validar_precio(valor):
    try:
        costo = float(valor)
        return costo>0
    except ValueError:
        return False

def validar_cupos(valor):
    return valor.isdigit() and int(valor) >= 0

def validar_duracion(valor):
    return valor.isdigit() and int(valor) > 0

def validar_busqueda_precio(p_min, p_max):
    return p_min >= 0 and p_max >= 0 and p_min <= p_max

def buscar_codigo(codigo, peliculas):
    if codigo in peliculas:
        return True
    return False

def cupos_genero(cartelera, peliculas):
    cupo_buscado = input("Ingrese Género de película que busca: ").strip().lower()
    total_cupos = 0
    encontro_pelicula = False
    for codigo in peliculas:
        genero_actual = peliculas[codigo][1] 
        if genero_actual.lower() == cupo_buscado:
            encontro_pelicula = True
            total_cupos = total_cupos + cartelera[codigo][1] 
    if encontro_pelicula:
        print(f"Total cupos para '{cupo_buscado}': {total_cupos}")
    else:
        print(f"No se encontraron peliculas del genero '{cupo_buscado}'")

def busqueda_rango_precio(cartelera, peliculas):
    while True:
        try:
            p_min = float(input("Ingrese valor minimo: "))
            p_max = float(input("Ingrese valor maximo: "))
            if validar_busqueda_precio(p_min, p_max):
                break
            else:
                print("El valor minimo no puede ser mayor al maximo y ambos deben ser mayores o iguales a 0")
        except ValueError:
            print("Debe ingresar valores enteros y númericos")

    resultados = []
    for codigo in peliculas:
        precio_pelicula = cartelera[codigo][0]  
        cupos_disponibles = cartelera[codigo][1]  
        if p_min <= precio_pelicula <= p_max and cupos_disponibles > 0:
            titulo = peliculas[codigo][0] 
            resultados.append(f"{titulo} -- {codigo}")
    resultados.sort()

    if len(resultados)== 0:
        print("No se encontraron peliculas con cupos disponibles en ese rango de precio")
        return

    print("\n--- PELICULAS ENCONTRADAS ---")
    for item in resultados:
        print(item)

def actualizar_precio(cartelera):
    while True:
        codigo=input("Ingrese código de la película: ").strip()
        existe= buscar_codigo(codigo, cartelera)

        if existe:
            while True:
                nuevo_precio = input("Ingrese el nuevo costo: ").strip()
                if validar_precio(nuevo_precio):
                    cartelera[codigo][0] = int(nuevo_precio)  
                    print("Precio actualizado")
                    break
                else:
                    print("El precio debe ser entero y mayor que 0")
        else:
            print(f"El codigo {codigo} no existe")

        while True:
            veredicto=input("Desea actualizar otro costo? (s/n): ").strip().lower()
            if veredicto in ("s", "n"):
                break
            else:
                print("Debe responder con 's' o 'n'")
        if veredicto=="n":
            break

def agregar_pelicula(peliculas, cartelera):
    while True:
        codigo = input("Ingrese codigo de la pelicula: ").strip()
        if validar_codigo(codigo, peliculas):
            break
        else:
            print("El codigo no puede estar vacio, no debe tener espacios y debe ser unico")

    while True:
        titulo=input("Ingrese titulo de la pelicula: ").strip()
        if validar_texto_vacio(titulo):
            break
        else:
            print("El titulo no puede estar vacio")

    while True:
        genero = input("Ingrese genero de la pelicula: ").strip()
        if validar_texto_vacio(genero):
            break
        else:
            print("El genero no puede estar vacio")

    while True:
        idioma = input("Ingrese idioma de la pelicula: ").strip()
        if validar_texto_vacio(idioma):
            break
        else:
            print("El idioma no puede estar vacio")

    while True:
        duracion = input("Ingrese duracion de la pelicula (minutos): ").strip()
        if validar_duracion(duracion):
            break
        else:
            print("La duracion debe ser un numero mayor que 0")

    while True:
        clasificacion = input("Ingrese clasificacion de la pelicula (A/B/C): ").strip()
        if validar_clasificacion(clasificacion):
            clasificacion = clasificacion.upper()
            break
        else:
            print("Debe responder con 'A', 'B' o 'C'")

    while True:
        es_3d = input("Es 3D? (s/n): ").strip()
        if validar_es_3d(es_3d):
            es_3d = True if es_3d.lower() == "s" else False
            break
        else:
            print("Debe responder con 's' o 'n'")

    while True:
        precio = input("Ingrese precio de la pelicula: ").strip()
        if validar_precio(precio):
            break
        else:
            print("El precio debe ser numerico y mayor a cero")

    while True:
        total_cupos = input("Ingrese cupos disponibles: ").strip()
        if validar_cupos(total_cupos):
            break
        else:
            print("Los cupos deben ser numericos y mayores o iguales a 0")

    peliculas[codigo] = [titulo, genero, int(duracion), idioma, clasificacion, es_3d]
    cartelera[codigo] = [float(precio), int(total_cupos)]

    print("Se agrego la pelicula correctamente")

def eliminar_pelicula(peliculas, cartelera):
    codigo = input("Ingrese codigo de pelicula que quiere eliminar: ").strip()
    existe = buscar_codigo(codigo, peliculas)

    if existe:
        peliculas.pop(codigo)
        cartelera.pop(codigo)
        print("Pelicula eliminada")
    else:
        print(f"El codigo {codigo} no existe")

def main():
    peliculas={
    'P101': ['luz de otoño', 'drama', '111', 'B', 'Español', 'False' ],
    'p201': ['fight club', 'DRAMA', '93', 'A', 'español', 'false']
    }
    cartelera={
    'P101': [6000, 34],  
    'p201': [7000,37]
    }
    while True:
        menu()
        opcion=leer_opcion()

        if opcion==1:
            cupos_genero(cartelera, peliculas)
        elif opcion== 2:
            busqueda_rango_precio(cartelera, peliculas)
        elif opcion ==3:
            if len(cartelera) > 0:
                actualizar_precio(cartelera)
            else:
                print("No hay peliculas para actualizar precio")
        elif opcion== 4:
            agregar_pelicula(peliculas, cartelera)
        elif opcion== 5:
            if len(peliculas) > 0:
                eliminar_pelicula(peliculas, cartelera)
            else:
                print("No hay peliculas para eliminar")
        elif opcion==6:
            print("Programa finalizado")
            break

main()