

def mostrar_menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Agregar película")
    print("2. Buscar película")
    print("3. Eliminar película")
    print("4. Actualizar disponibilidad")
    print("5. Mostrar películas")
    print("6. Salir")
    
def seleccionar_opcion():
    
    option=input("Seleccione una opción númerica entre las opciones entregadas⬆️  : \n")
    
    while not option.isdigit() or int(option)<1 or int (option)>6:
        print("La opción seleccionada es incorrecta, vuelva a intentarlo")
        option=input("Seleccione una opción númerica entre 1 y 6")
    return int(option)

def titulo_vacio(titulo):
    
    return titulo.strip() != ""

def duracion_tiempo(duracion):
    
    return duracion.isdigit() and int(duracion)>0

def calificacion_decimal(calificacion):
    
    try:
        float(calificacion)>0
        return 1.0 <= float(calificacion) <=10.0
    except ValueError:
        return False
def agregar_pelicula(lista):
    
    titulo=input("Indique el título de la película🍿: \n")
    duracion=input("Indique la duración de la película🍿: \n")
    calificacion=input("Indique la calificación de la película🍿: \n")
    
    if not titulo_vacio(titulo):
        print("•El título no puede estar vacío ni ser solo espacios en blanco 👀")
        return
    elif not duracion_tiempo(duracion):
        print("•La duración debe ser un número entero mayor que cero 👀")
        return
    elif not calificacion_decimal(calificacion):
        print("•La calificación debe ser un número decimal entre 0.0 y 10.0 👀")
        return
    
    pelicula={"titulo": titulo.strip(),
              "duracion": int(duracion),
              "calificacion": float(calificacion),
              "disponible": False}
    
    lista.append(pelicula)
    print("La película fue registrada de manera exitosa ⏯📽️")
    
def buscar_pelicula(lista,titulo):
    
    for i in range(len(lista)):
         if lista [i] ["titulo"]==titulo:
             return i 
    return -1

def actualizar_disponibilidad(lista):
    for pelicula in lista:
        pelicula["disponible"] = pelicula ["calificacion"] >= 7.0

def mostrar_peliculas(lista):
    actualizar_disponibilidad(lista)
    
    for pelicula in lista:
        
        print("=== LISTA DE PELICULAS ===")
    
        estado= "disponible" if pelicula ["disponible"] else "No Recomendada"
        
        print("Titulo:", pelicula ["titulo"])
        print("Duración:", pelicula ["duracion"])
        print("Calificación:", pelicula ["calificacion"])
        print("Estado:", estado)
        print("*******************************************************************")

catalogo=[]

while True:
    mostrar_menu()
    option=seleccionar_opcion()
    
    if option == 1:
        agregar_pelicula(catalogo)
        
    elif option ==2:
        titulo=input("Indique el título de la película que desea buscar 🍿")
        posicion=buscar_pelicula(catalogo,titulo)
        
        if posicion != -1:
            pelicula=catalogo[posicion]
            estado= "disponible" if pelicula ["disponible"] else "No Recomendada"
            print("Película encontra n° ", (posicion) )
            print("Titulo:", pelicula ["titulo"])
            print("Duración:", pelicula ["duracion"])
            print("Calificación:", pelicula ["calificacion"])
            print("Estado:", estado)
            
        else:
            print(f"La película llamada {titulo} no fue encontrado")
            
    elif option ==3:
        titulo=input("Indique el título de la película que desea eliminar")
        posicion=buscar_pelicula(catalogo,titulo)
        if posicion !=-1:
            catalogo.pop(posicion)
            print(f"La película {titulo}, fue eliminado de manera correcta")
        else:
            print(f"La película llamda {titulo}, no se encuentra registrada")
    elif option==4:
        actualizar_disponibilidad(catalogo)
        print("El catálogo fue actualizado")
    elif option==5:
        if len(catalogo)==0:
            print("No hay peliculas por mostrar")
        else:
            mostrar_peliculas(catalogo)
    elif option==6:
        print("“Gracias por usar el sistema. Vuelva Pronto”")
        break
        
        
        
        
        
        
        
    
    
    
    

    
    
    
        

    
    
    

    