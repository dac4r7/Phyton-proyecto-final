import sqlite3
from pathlib import Path

def conectar():
 #ruta utilizando pathlive para utilizar la base de datos ya creada en la carpeta conexion
   ruta = Path(__file__).resolve().parent / "inventario.db"
   print(f"la ruta es: {ruta}")
   conexion = sqlite3.connect(ruta)
 #print("<Conectado>")
   return conexion