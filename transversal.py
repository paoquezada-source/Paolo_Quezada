peliculas = {
    'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
    'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
    'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español', False],
    'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
    'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
    'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles', False],
}

cartelera = {
    'P101': [5990, 40],
    'P102': [7990, 0],
    'P103': [4990, 25],
    'P104': [6990, 12],
    'P105': [8990, 8],
    'P106': [7490, 3],
}
def valida_Codigo(codigo):
    if len(codigo.strip()) > 0:
        return True
    return False

def valida_titulo(titulo):
    if len(titulo.strip()) > 0:
        return True
    return False

def valida_genero(genero):
    if genero.strip().lower() in ('drama', 'acción', 'accion', 'documental', 'comedia', 'thriller', 'ciencia ficción', 'ciencia ficcion'):
        return True
    return False

def valida_minutos(minutos):
    try:
        m = int(minutos)
        if m > 0:
            return True
        return False
    except:
        return False

def valida_clasificacion(clasificacion):
    if clasificacion.strip().upper() in ("A", "B", "C"):
        return True
    return False

def valida_idioma(idioma):
    if len(idioma.strip()) > 0:
        return True
    return False

def valida_formato(formato):
    if formato.strip().lower() in ("s", "n"):
        return True
    return False

def valida_precio(precio):
    try:
        p = int(precio)
        if p > 0:
            return True
        return False
    except:
        return False    

def valida_cupos(cupos): 
    try:
        c = int(cupos)
        if c >= 0:
            return True
        return False   
    except:
        return False

def cantidad_cupos_por_Genero(genero_buscado):
    total_cupos = 0
    encontrado = False
    for codigo, datos in peliculas.items():
        if datos[1].lower() == genero_buscado.lower():
            encontrado = True
            cupos = cartelera[codigo][1]
            total_cupos += cupos
            
    if not encontrado:
        print("No existen películas para esa categoría.")
    else:
        print(f"Existen {total_cupos} cupos totales para el género {genero_buscado}.")                  

def buscar_pelicula_precio(minimo, maximo):
    lista = []
    for clave, valor in cartelera.items():
        if valor[0] >= minimo and valor[0] <= maximo and valor[1] > 0:
            nombre = peliculas[clave][0]
            lista.append(f"{nombre}--{clave}")
    if len(lista) == 0:
        print("No existen películas para ese rango de presupuesto.")             
    else:
        lista.sort()
        print("\n--- Películas Disponibles ---")
        for p in lista:
            print(p)

def Modificar_valor(codigo, Mod_valor):
    for clave in peliculas.keys():
        if clave.lower() == codigo.lower():
            cartelera[clave][0] = Mod_valor
            return True
    return False    

def eliminar(codigo):
    for clave in list(peliculas.keys()):
        if clave.lower() == codigo.lower():
            del peliculas[clave]    
            del cartelera[clave]
            return True
    return False

def agregar(codigo, titulo, genero, minutos, clasificacion, idioma, formato, precio, cupos):
    for clave in peliculas.keys():
        if clave.lower() == codigo.lower():
            return False   
            
    es_3d = True if formato.lower() == 's' else False
    
    genero_formateado = genero.strip().lower()
    if genero_formateado == "accion": genero_formateado = "acción"
    if genero_formateado == "ciencia ficcion": genero_formateado = "ciencia ficción"

    peliculas[codigo.upper()] = [titulo.strip(), genero_formateado, int(minutos), clasificacion.strip().upper(), idioma.strip().capitalize(), es_3d]
    cartelera[codigo.upper()] = [int(precio), int(cupos)]
    return True

def seleccione():
    try:
        op = int(input("Seleccione una opción: "))
        return op
    except:
        return 0

def menu():
    print("""
    ========== MENÚ PRINCIPAL ==========      
    1. Cupos por género
    2. Búsqueda de películas por rango de precio
    3. Actualizar precio de película
    4. Agregar película
    5. Eliminar película
    6. Salir
    =====================================
""")

while True:
    menu()
    opcion = seleccione()
    
    match opcion:
        case 1:
            while True:
                genero_buscado = input("Ingrese el género a buscar: ")
                cantidad_cupos_por_Genero(genero_buscado)
                resp = input("¿Desea repetir el proceso? (s/n): ").lower()
                if resp == "n":
                    break   

        case 2:
            while True:
                try:
                    minimo = int(input("Ingrese el precio mínimo: "))        
                    maximo = int(input("Ingrese el precio máximo: "))
                    if minimo <= maximo and minimo > 0:
                        buscar_pelicula_precio(minimo, maximo)
                    else:
                        print("El mínimo debe ser menor o igual al máximo")
                except:
                    print("Ingrese números enteros válidos")
                resp = input("¿Desea repetir el proceso? (s/n): ").lower()
                if resp == 'n':
                    break            

        case 3:
            while True:
                try:
                    codigo = input("Ingrese código de la película: ")
                    nuevo_precio = int(input("Ingrese nuevo precio: "))
                    if nuevo_precio > 0:
                        if Modificar_valor(codigo, nuevo_precio):
                            print("Modificó el valor exitosamente.")
                        else:
                            print("El código no existe.")
                    else:
                        print("El precio debe ser mayor a cero.")
                except:
                    print("Ingrese solo números enteros para el valor.") 
                resp = input("¿Desea repetir el proceso? (s/n): ").lower()
                if resp == "n":
                    break

        case 4:
            while True:
                print("\n--- Registrar Nueva Película ---")
                codigo = input("Ingrese código de película (ej: P107): ")
                titulo = input("Ingrese título: ")
                genero = input("Ingrese género (drama, acción, documental, comedia, thriller, ciencia ficción): ")
                minutos = input("Ingrese duración (minutos): ")
                clasificacion = input("Ingrese clasificación (A, B, C): ")
                idioma = input("Ingrese idioma: ")
                formato = input("¿Es 3D? (s/n): ")
                precio = input("Ingrese precio: ")
                cupos = input("Ingrese cupos: ")
                
                if (valida_Codigo(codigo) and valida_titulo(titulo) and valida_genero(genero) and 
                    valida_minutos(minutos) and valida_clasificacion(clasificacion) and 
                    valida_idioma(idioma) and valida_formato(formato) and valida_precio(precio) and 
                    valida_cupos(cupos)):
                    
                    if agregar(codigo, titulo, genero, minutos, clasificacion, idioma, formato, precio, cupos):
                        print("Película agregada con éxito.")
                    else:
                        print("Error: El código ya existe.")
                else:
                    print("Error: Uno o más datos ingresados no son válidos.")
                    
                resp = input("¿Desea registrar otra película? (s/n): ").lower()
                if resp == "n":
                    break

        case 5:
            while True:
                codigo = input("Ingrese el código de la película a dar de baja: ")
                if eliminar(codigo):
                    print(f"Película {codigo} eliminada exitosamente.")
                else:
                    print("El código de la película no existe.")
                resp = input("¿Desea dar de baja otra película? (s/n): ").lower()
                if resp == "n":
                    break        

        case 6:
            print("Programa finalizado con éxito.")
            break
            
        case _:
            print("Debe seleccionar una opción válida.")
