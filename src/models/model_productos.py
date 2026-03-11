
from src.config.mysql_connection import get_mysql_connection
from src.config.mongo_connection import get_mongo_connection

class Producto:

  @staticmethod
  def leer_productos():
    connection = get_mysql_connection()
    with connection.cursor() as cursor:
      cursor.execute("""
        SELECT p.*, c.categoria 
        FROM producto p 
        LEFT JOIN categoria c ON p.idcategoria = c.idcategoria
      """)
      datos = cursor.fetchall()
    connection.close()
    return datos

  @staticmethod
  def leer_producto_por_id(id):
    connection = get_mysql_connection()
    with connection.cursor() as cursor:
      cursor.execute("""
        SELECT p.*, c.categoria 
        FROM producto p 
        LEFT JOIN categoria c ON p.idcategoria = c.idcategoria 
        WHERE p.idproducto = %s
      """, (id,))
      dato = cursor.fetchone()
    connection.close()
    return dato

  @staticmethod
  def crear_producto(producto, marca, precio, idcategoria):
    connection = get_mysql_connection()
    with connection.cursor() as cursor:
      cursor.execute("""
        INSERT INTO producto (producto, marca, precio, idcategoria) 
        VALUES (%s, %s, %s, %s)
      """, (producto, marca, precio, idcategoria))
      connection.commit()
      producto_id = cursor.lastrowid
    connection.close()
    
    # Crear entrada vacía en MongoDB para sincronización
    db = get_mongo_connection()
    db.producto.insert_one({
      "producto_id": producto_id,
      "producto": producto,
      "url": "",
      "descripcion": "",
      "fecha_subida": None
    })
    
    return producto_id

  @staticmethod
  def actualizar_producto(id, producto, marca, precio, idcategoria):
    connection = get_mysql_connection()
    with connection.cursor() as cursor:
      cursor.execute("""
        UPDATE producto 
        SET producto = %s, marca = %s, precio = %s, idcategoria = %s 
        WHERE idproducto = %s
      """, (producto, marca, precio, idcategoria, id))
      connection.commit()
    connection.close()
    
    # Actualizar nombre en MongoDB si existe
    db = get_mongo_connection()
    db.producto.update_one(
      {"producto_id": int(id)},
      {"$set": {"producto": producto}}
    )

  @staticmethod
  def eliminar_producto(id):
    connection = get_mysql_connection()
    with connection.cursor() as cursor:
      cursor.execute("DELETE FROM producto WHERE idproducto = %s", (id,))
      connection.commit()
    connection.close()
    
    # Eliminar también de MongoDB
    db = get_mongo_connection()
    db.producto.delete_one({"producto_id": int(id)})

  @staticmethod
  def existe_en_mongo(producto_id):
    db = get_mongo_connection()
    return db.producto.find_one({"producto_id": int(producto_id)}) is not None