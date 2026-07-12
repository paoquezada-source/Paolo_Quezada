biblioteca = []

def valida_titulo(titulo):
    return len(titulo.strip()) > 0

def valida_copias(copias):
    try:
        c = int(copias)
        return c >= 0
    except:
        return False

def valida_prestamo(prestamo):
    try:
        p = int(prestamo)
        return p > 0
    except:
        return False

def agregar_libro(lista_libros):
    print("\n--- REGISTRAR NUEVO LIBRO ---")
    titulo = input("Ingrese el título del libro: ")
    copias = input("Ingrese la cantidad de copias: ")
    prestamo = input("Ingrese los días de período de préstamo: ")
    
    if not valida_titulo(titulo):
        print("Error: El título no puede estar vacío ni ser solo espacios.")
        return
        
    if not valida_copias(copias):
        print("Error: Las copias deben ser un número entero mayor o igual a 0.")
        return
):
    if len(titulo.strip)()<0:
        return True
    return False

def valida_genero(genero):
    if genero in ('drama','acción','documental,comedia,thriller,ciencia ficción'):
        return True
    return False

def valida_minutos(minutos):
    try:
        m=int("minutos")
        if m>0:
            return True
        return False
    except:
        return False
    
def valida_clasificacion(clasificacion):
    if clasificacion.upper in("A,B,C"):
        return True
    return False

def valida_idioma(idioma):
    if len(idioma.strip)()>0:
        return True
    return False

def valida_formato(formato):
    if clasificacion.lower in("s","n"):
        return True
    return False
    
def valida_precio(precio):
    try:
        p=int(precio)>0
        return True
    except:
        return False    

def valida_cupos(cupos): 
    try:
        c=int(cupos)
        if c>=0:
            return True
        return False   
    except:
        return False

#############=====Funcioneees=====#########################    
def cantidad_cupos_por_Genero(genero_buscado):
    total_cupos=0
    for codigo, datos in peliculas.items():
        if datos[1].lower()==genero_buscado.lower():
            cupos=cartelera[codigo][1]
            total_cupos+=cupos
            print (f"total de cupos para {genero_buscado}:{total_cupos}")
    if cupos==0:
            print("no existen cupos para esa categoria") 
    else:
            print(f"existen {total_cupos} de cupos para el area de {genero_buscado}")                  
def buscar_pelicula_precio(minimo,maximo,):
    lista=[]
    for clave,valor in cartelera.items():
        if valor[0]>=minimo and valor[0]<=maximo and valor[1]>0:
            nombre= peliculas[clave][0]
            lista.append([nombre+"-"+clave])
    if len(lista)==0:
        print("no existen cursos por ese presupuesto")             
    else:
        lista.sort()
        print(lista)
    
    
def Modificar_valor(Mod_valor):
    if codigo in peliculas:
        cartelera[codigo][0]=Mod_valor
        return True
    return False    
def eliminar(eliminar):
    if codigo in cartelera:
        del peliculas[codigo]    
        del cartelera[codigo]
    return True

    
def agregar(codigo,titulo,genero,minutos,clasificacion,idioma,formato,precio,cupos):
    if codigo in peliculas:
        return False   

#########=======MENUU========###########

def seleccione():
    try:
        op=int(input("seleccione"))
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
    opcion=seleccione()
    match opcion:
        case 1:
            while True:
                genero_buscado=input("ingrese el area")
                cantidad_cupos_por_Genero(genero_buscado)
                resp=input("desea repetir el proceso?(s/n)").lower()
                if resp=="n":
                    break   
            
        case 2:
            while True:
                try:
                    minimo=int(input("ingrese el minimo:"))        
                    maximo=int(input("ingrese el maximo:"))
                    if minimo<maximo and minimo>0:
                        buscar_pelicula_precio(minimo,maximo)
                    else:
                        print("el minimo debe ser menor al maximo")
                except:
                    print("ingrese numeros enteros")
                resp=input("Desea repetir el proceso?(s/n):").lower()
                if resp=='n':
                    break            
        case 3:
            while True:
                try:
                    codigo=input("Ingrese codigo")
                    nuevo_precio=int(input("Ingrese nuevo precio"))
                    resp=Modificar_valor(codigo,nuevo_precio)
                    print("modifico el valor exitosamente")
                except:
                    print("Ingrese solo numeros como valor") 
                resp=input("Desea repetir el proceso?(s/n)").lower
                if resp=="n":
                    break
        case 4:
            codigo=input("Ingrese código de película ej:P200")
            titulo=input("Ingrese título:")
            genero=input("Ingrese género: drama")
            minutos=input("Ingrese duración (minutos)")
            clasificacion=input("Ingrese clasificación (A,B,C)")
            idioma=input("Ingrese idioma")
            formato=input("¿Es 3D? (s/n)")
            precio=int(input("Ingrese precio:"))
            cupos=int(input("Ingrese cupos:"))
            if agregar(codigo,titulo,genero,minutos,clasificacion,idioma,formato,precio,cupos):
                print("Película agregada")
            else:
                print("codigo ya existe")
        case 5:
            while True:
                codigo=input("ingrese el codigo de la pelicula a dar de baja")
                if eliminar("None"):
                    print(f"curso,codigo")
                else:
                    print("el codigo del curso no existe")
                resp=input("Desea dar de baja otra pelicula? (s/n)").lower
                if resp=="n":
                    break        
        
        case 6:
            while True:
                print("Programa finalizado.")
                break