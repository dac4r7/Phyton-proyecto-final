
from MenuControl import menuBuscar
from utils import funciones
from persistencia import sqlControl
from persistencia import sqlControlBuscar


#registra un nuevo producto
def registrar_producto( ):
   print("-"*70)
   print("                     REGISTRAR PRODUCTO")
   print("-"*70)
   print("  Nombre/Cantidad/Precio , solo pueden contener caracteres. \n")
   n = input("NOMBRE del producto : ")
   nombre = funciones.validarCadena(n)
   descripcion = input("DESCRIPCION del producto : ")
   print("CANTIDAD del producto ")
   cantidad = funciones.validarNumeroMayor_acero()
   print("PRECIO del producto : ")
   precio = funciones.validarNumeroMayor_acero()
   cat = input("CATEGORIA : ")
   categoria = funciones.validarCadena(cat)
   #se registran los datos en la base de datos
   sqlControl.registrar_producto(nombre, descripcion , cantidad , precio ,categoria )

#actualiza los datos verifica que exista el producto y luego pregunta por cada dato
def actualizar_datos():
    nombre=""       #variables temporales
    descripcion=""
    cantidad=0
    precio=0
    categoria=""
#verificacion de si existe el producto
    print("Ingrese la id del producto que desea Actualizar")
    id_producto = funciones.validarNumero_cero_omas() 
    #busca por id
    producto = sqlControlBuscar.buscar_por_Id(id_producto)
    if not producto:
        print(f"El producto con id({id_producto}) no existe")
        return
#actualiza el nombre
    print(f"El nombre del producto es ({producto[1]}) Desea cambiarlo?")    
    r = funciones.confirmar()
    if r:
       n = input("Nuevo NOMBRE del producto : ")
       nombre = funciones.validarCadena(n)
    else:
       nombre = producto[1]           
#actualiza la descripcion
    print(f"La Descripcion del producto es ({producto[2]}) Desea cambiarlo?")    
    r = funciones.confirmar()
    if r:
          descripcion =  input("Nueva DESCRIPCION del producto : ")
    else:
          descripcion = producto[2] 
#actualiza la cantidad
    print(f"La Cantidad del producto es ({producto[3]}) Desea cambiarla (s/n)")    
    r = funciones.confirmar()
    if r:
          print("Nueva CANTIDAD de producto : ")
          cantidad = funciones.validarNumeroMayor_acero()
    else:
          cantidad = producto[3] 
#actualiza la cantidad
    print(f"El Precio del producto es ({producto[4]})  Desea cambiarlo (s/n)")    
    r = funciones.confirmar()
    if r:
          print("Nuevo PRECIO de producto : ")
          precio = funciones.validarNumeroMayor_acero()
    else:
             precio = producto[4]    
#actualiza el categoria
    print(f"La CATEGORIA del producto es ({producto[5]}) Desea cambiarla (s/n)")    
    r = funciones.confirmar()
    if r:
          cat = input("Nueva CATEGORIA del producto : ")
          categoria = funciones.validarCadena(cat)
    else:
          categoria = producto[5]     

    producto = [id_producto,nombre,descripcion,cantidad,precio,categoria]
    sqlControl.actualizar_datos(producto) 


#lee toda la tabla desde la base de datos y luego muestra los datos
def mostrar_productos():
    
    funciones.mostrarDatos(sqlControl.mostrar_productos())

#Eliminar producto
def eliminarProducto():
     
     print("Ingrese la id del producto que desea eliminar")
    
     id_producto = funciones.validarNumero_cero_omas()
    
     producto =  sqlControlBuscar.buscar_por_Id(id_producto)

     if not producto:
        print(f"El producto con Id:{id_producto} no existe")  
        return

     print(f"Desea eliminar el producto {producto[0]} {producto[1]} ")
     e = funciones.confirmar()
     if e : 
       verificar = sqlControl.eliminar_producto(id_producto)
       if verificar:
           print("Se elimino el producto Correctamente! ")        
     elif not e:
         print("Eliminacion cancelada")    
         return   



#--------------------INICIO DEL PROGRAMA ----------------------------
#se crea la tabla si no existe
sqlControl.crear_tabla()


#menu
while True:
    print("-----------------MENU-----------------")
    print("         GESTION DE PRODUCTOS         ")
    print("--------------------------------------")
    print("1. Registrar un nuevo producto.")
    print("2. Mostrar todos los productos.")
    print("3. Actualizar datos de un producto.")
    print("4. Buscar un producto")
    print("5. Eliminar un producto")
    print("0. Salir")

    opcion = input("Ingresa una opcion: ")

    match opcion:
        case "0":
                 print("Saliendo del programa..")
                 break  
        case "1":
                 registrar_producto()
      
        case "2": mostrar_productos()    

        case "3": actualizar_datos()
           
        case "4": menuBuscar.menu_buscar_producto()

        case "5": eliminarProducto()
        
        case _: 
               print("La opcion ingresada es invalida, intente nuevamente") 
               continue
    input("\nPresione una tecla")     
                        