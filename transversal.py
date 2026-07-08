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
    if len(codigo.strip)()>0:
        return True
    return False

def valida_titulo(titulo):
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