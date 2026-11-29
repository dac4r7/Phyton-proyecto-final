from conexion import conexion

#crea la tabla en la base de datos(si no existe)
def crear_tabla():
  #conexion al la con sqlite3
  c = conexion.conectar()

  #el objeto cursor permite ejecutar las query
  cursor = c.cursor()

  #se crea la tabla productos si no existe
  cursor.execute("""
  CREATE TABLE IF NOT EXISTS productos(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  nombre TEXT NOT NULL,
  descripcion TEXT,
  cantidad INTEGER NOT NULL,
  precio REAL NOT NULL,
  categoria TEXT
  )
  """)
  c.commit()
  print("Tabla de productos creada correctamente")

def registrar_producto(nombre, descripcion , cantidad , precio ,categoria ):
   try:
     c = conexion.conectar()
     cursor = c.cursor()

     cursor.execute("""
        INSERT INTO productos(nombre,descripcion,cantidad,precio,categoria) 
        VALUES( ? , ? , ? , ? ,?)
     """,(nombre,descripcion,cantidad,precio,categoria))

     c.commit()
     print("Producto Registrado!")
   except conexion.sqlite3.Error as error:
      print(error)
   finally:
      c.close()

#conecta con la base de datos y actualiza el producto pasado
def actualizar_datos(producto):
   print(len(producto))
   try: 
     c = conexion.conectar()
     cursor = c.cursor()
     cursor.execute("""
        UPDATE productos
        SET nombre = ?, descripcion = ?, cantidad = ?, precio = ?, categoria = ? 
        WHERE id = ?
        """,(producto[1],producto[2],producto[3],producto[4],producto[5],producto[0]))
     
     c.commit()
     print("Datos Actualizados!!")
   except conexion.sqlite3.Error as error:
        print(error)
   finally:
     c.close() 

#lee toda la tabla desde la base de datos y luego muestra los datos
def mostrar_productos():
 try:  
    c = conexion.conectar()
    cursor = c.cursor()
    cursor.execute("""
         SELECT id,nombre,descripcion,cantidad,precio,categoria
         FROM productos
         ORDER BY id 
       """)
    productos = cursor.fetchall()
    return productos
 except Exception as error:
    print("Hubo un error al mostrar el listado de productos")
    return []
 finally:
    c.close()


def eliminar_producto(id):
    #elimina un producto
 try:
     c = conexion.conectar()
     cursor = c.cursor()  

     cursor.execute("DELETE FROM productos WHERE id = ?",(id,) )
     c.commit()
     #indicamos la cantidad de filas que selecciono cursor(si elimino la fila)
     return cursor.rowcount > 0
 except Exception as error:
       print(f"Error durante la eliminacion del producto({id}):{error} ")
 finally:
     c.close()      