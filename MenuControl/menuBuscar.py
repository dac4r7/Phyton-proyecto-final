from utils import funciones
from persistencia import sqlControlBuscar

#este submenu contiene opciones de busqueda por id, igual,menor,mayor
def menu_buscar_producto():   
   while True:
       print("------------------------------------")
       print("         BUSCAR un PRODUCTO         ")
       print("------------------------------------")
       print("1. Por Id.")
       print("2. Por Cantidad igual a..")
       print("3. Por Cantidad mayor a..")
       print("4. Por Cantidad menor a..")
       print("0. Volver")
       opcion = input("Ingrese una opcion > ")
       match opcion:
                    case "0": return  
                    case "1":#valida el que sea un numero, busca en la base de datos y muestra los resultados
                             print("Ingrese el id")
                             funciones.mostrarDatos( sqlControlBuscar.buscar_por_Id(funciones.validarNumero_cero_omas()) )
                    case "2":
                             print("Ingrese el valor a buscar")
                             funciones.mostrarDatos( sqlControlBuscar.buscar_por_igual(funciones.validarNumero()) )     
                    case "3":
                             print("Ingrese el valor minimo")
                             funciones.mostrarDatos( sqlControlBuscar.buscar_por_menor(funciones.validarNumero()) )
                              
                    case "4": 
                            print("Ingrese el valor màximo")
                            funciones.mostrarDatos( sqlControlBuscar.buscar_por_mayor(funciones.validarNumero()))                    
                                                 
                    case _:   print("Ingrese una opcion valida")

       
  