peliculas = {


}
cartelera = {


}
def cupos_genero(peliculas):
    busqueda_genero=input("Ingrese nombre del género a buscar: ").upper()
    if busqueda_genero in peliculas.values():
        print(f"Cantidad de peliculas en el género: {busqueda_genero in cartelera.values()}")
    else:
        print("Genero no encontrado.")    
def buscar_precio(peliculas,cartelera, p_min, p_max):
    pass

def buscar_codigo(peliculas):
    buscar_codigo=input("Ingrese código de pelicula: ")
    if buscar_codigo in peliculas:
        return True
    else:
        return False   
def actualizar_precio(codigo, nuevo_precio):
    buscar_codigo(peliculas)
    if buscar_codigo==True:
        nuevo_precio=input("Ingrese nuevo precio: ")
        nuevo_precio=cartelera[0]
    else:
        print("Codigo de pelicula no existe.") 
        

def menu_principal():
    print("========== MENÚ PRINCIPAL ==========")
    print(" 1. Cupos por género")
    print(" 2. Búsqueda de películas por rango de precio")
    print(" 3. Actualizar precio de película")
    print(" 4. Agregar película")
    print(" 5. Eliminar película")
    print(" 6. Salir")
    print("=====================================")
def leer_opcion():
    while True:
        try:
            opc=int(input("Ingrese una opcion entre (1-6): "))
            if opc<1 or opc>6:
                print("Error, debe ingresar una opción válida")
            else:
                return opc
            break    
        except:
            print("Error, debe ingresar un valor numérico entre 1 y 6")        

def agregar_pelicula(peliculas,cartelera):
    while True:
        nuevo_codigo=input("ingrese nuevo codigo a agregar: ")
        if len(nuevo_codigo.strip())<1 and  nuevo_codigo not in peliculas:
                    print("Error, el titulo no debe contener solo espacios y al menos un caracter")
        else:
            print("Error, codigo de pelicula ya existente.")             
        while True:
            nuevo_titulo=input("Ingrese nuevo titulo: ")
            if " " in nuevo_titulo.strip():
                print("Error, el titulo no debe contener solo espacios")
            else:
                break
        while True:    
            nuevo_genero=input("Ingrese nuevo genero: ")
            if " " in nuevo_genero.strip():
                print("Error, el genero no debe contener solo espacios")
            else:
                break
        while True:
            nueva_duracion=input("Ingrese duración: ")
            if nueva_duracion>=1:
                break
            else:
                print("Error, debe ser un entero mayor que 0")    
        while True:
            nuevo_clasificacion=input("Ingrese clasificación(A, B o C): ").upper()
            if "A""B""C" not in nuevo_clasificacion:
                print("Error, la clasificacion debe ser A, B o C")
            else:
                break
        while True:        
            nuevo_idioma=input("Ingrese idioma: ")
            if " " in nuevo_idioma.strip():
                print("Error, el genero no debe contener solo espacios")
            else:
                break
        while True:
            es_3d=input("Es 3D?(s/n): ").upper()
            if es_3d=="S":
                es_3d= True
                break
            else:
                es_3d= False 
        while True:
            nuevo_precio=input("Ingrese nuevo precio: ")
            if nuevo_precio<1:
                print("Error, el precio debe ser mayor a 0.")
            else:
                break
        while True:
            nuevos_cupos=input("Ingrese nuevos cupos: ")
            if nuevos_cupos>=0:
                break
            else:
                print("Error, debe ser un numero entero igual o mayor a 0")
       
def eliminar_pelicula(peliculas, cartelera):
     eliminar_pelicula=input("Ingrese codigo de pelicula a eliminar: ")
     if eliminar_pelicula in peliculas: 
        peliculas.pop(eliminar_pelicula)
        cartelera.pop(eliminar_pelicula)
        print("Pelicula eliminada exitosamente.") 
     else:
         print("Codigo de pelicula no existente.")   

             
while True:
        menu_principal()
        opc=leer_opcion()
        if opc==1:
            cupos_genero(peliculas)
        elif opc==2:
            pass
        elif opc==3:
            actualizar_precio(peliculas, cartelera)
        elif opc==4:
            agregar_pelicula(peliculas, cartelera)
        elif opc==5:
            eliminar_pelicula(peliculas, cartelera)
            print(peliculas)
        else:
            print("Programa finalizado.")
            break
