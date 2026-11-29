#funciones de validaciòn
#funciones para mostrar datos

#valida que se ingrese un numero
def validarNumero():
   numero = input(">> ")
   if( numero.isdigit()):
     return numero
   else: return None

#valida que se ingrese una cadena
def validarCadena(dato):
  loop = True
  while loop:
   #evalua si es falso que algun caracter dentro de dato es un numero
   b = not any( c.isdigit() for c in dato)
   if dato and b:
      loop = False
   else:
     print("Ingrese solo caracteres(Sin numeros)")
     dato = input()

  return dato 
   
#valida que un numero ingresado sea mayor a cero
def validarNumeroMayor_acero():
  while True:  
    entrada = input("> ")
    if entrada.isdigit():
     numero = int(entrada)
     if numero > 0 :
       return numero
     else: print("Solo puede ingresar un numero mayor a Cero!")
    else:print("Solo puede ingresar un numero") 

#valida que un numero ingresado sea mayor o igual a cero
def validarNumero_cero_omas():
  while True:  
    entrada = input("> ")
    if entrada.isdigit():
         numero = int(entrada)
         if numero > 0 :
           return numero
         else: print("Solo puede ingresar un numero mayor a Cero!")
    else:print("Solo puede ingresar un numero") 

#confirma por si o no
def confirmar():
   while True:
     confirmacion = input("Confirma(s/n)").lower().strip()
     if confirmacion in ("s"):
        return True
     elif confirmacion in ("n"):
          return False
    
     print("Debe ingresar una opcion validad s(si) o n(no)") 

#muestra los datos formateados por columnas
def mostrarDatos(datos):
    if not datos:
       print("No hay datos que mostrar")
       return
    #encabezado de la lista   
    print(f"{'id':^10} | {'nombre':^22} | {'descripcion':^20} | {'cantidad':^10} | {'precio':^8} | {'categoria':^12}")
    print("-"*100)

    #se comprueba que datos sea un unica tupla
    if isinstance(datos[0],tuple):
         registro = datos 
    else:
         registro = (datos,)
              
           
    for id, nombre,descripcion,cantidad, precio, categoria in registro:
      print(f"{id:^10} | {nombre:^22} | {descripcion:^20} | {cantidad:^10} | {precio:^8} | {categoria:^12}")
          
