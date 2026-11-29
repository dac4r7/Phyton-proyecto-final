
from conexion import conexion


#busca producto con el id proporcionado
def buscar_por_Id(id):
 try:   
     c = conexion.conectar()
     cursor = c.cursor()
     cursor.execute("""
             SELECT id,nombre,descripcion,cantidad,precio,categoria
             FROM productos
             WHERE id = ? 
             ORDER BY id 
           """,(id,))
     return cursor.fetchone()
 except Exception as error:       
        print(f"Error al buscar un producto por Id: {error}")
        return[]
 finally:
        c.close()

#busca producto con un stock igual a la cantidad pasada
def buscar_por_igual(cantidad):
  try:  
      c = conexion.conectar()
      cursor = c.cursor()
      cursor.execute("""
                 SELECT id,nombre,descripcion,cantidad,precio,categoria
                 FROM productos
                 WHERE cantidad = ? 
                 ORDER BY cantidad
               """,(cantidad,))
      return cursor.fetchall()
  except Exception as error:       
       print(f"Error al crear la lista de Stock: {error}")
       return[]
  finally:
        c.close()

#Busca productos que tengan un stock menor a la "cantidad" pasada
def buscar_por_menor(cantidad):
 try:
     c = conexion.conectar()
     cursor = c.cursor()
     cursor.execute("""
                     SELECT id,nombre,descripcion,cantidad,precio,categoria
                     FROM productos
                     WHERE cantidad > ? 
                     ORDER BY cantidad ASC, id ASC
                   """,(cantidad,))
     return cursor.fetchall()
     #print(productos)
 except Exception as error:       
         print(f"Error al crear la lista de Stock: {error}")
         return[]
 finally:
       c.close()           

#Busca productos que tengan un stock mayor a la "cantidad" pasada
def buscar_por_mayor(cantidad):
 try:
     c = conexion.conectar()
     cursor = c.cursor()
     cursor.execute("""
                       SELECT id,nombre,descripcion,cantidad,precio,categoria
                       FROM productos
                       WHERE cantidad < ? 
                       ORDER BY cantidad ASC, id ASC
                     """,(cantidad,))
     return cursor.fetchall()
    # print(productos)      
 except Exception as error:       
           print(f"Error al crear la lista de Stock: {error}")
           return[]
 finally:
      c.close()

