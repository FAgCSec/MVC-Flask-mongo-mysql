
from src.config.mongo_connection import get_mongo_connection
from src.config.mysql_connection import get_mysql_connection
from datetime import datetime

class ImagenProducto:

  @staticmethod
  def leer_imagenes():
    # Obtener imágenes de MongoDB
    db = get_mongo_connection()
    imagenes = list(db.producto.find({}, {"_id": 0}))
    
    # Obtener información completa de productos de MySQL
    connection = get_mysql_connection()
    with connection.cursor() as cursor:
      cursor.execute("""
        SELECT p.idproducto, p.producto, p.marca, p.precio, c.categoria
        FROM producto p
        LEFT JOIN categoria c ON p.idcategoria = c.idcategoria
      """)
      productos_mysql = {p['idproducto']: p for p in cursor.fetchall()}
    connection.close()
    
    # Combinar datos de MongoDB con MySQL
    resultado = []
    for imagen in imagenes:
      producto_id = imagen.get('producto_id')
      if producto_id in productos_mysql:
        prod_info = productos_mysql[producto_id]
        resultado.append({
          'producto_id': producto_id,
          'producto': prod_info['producto'],
          'marca': prod_info['marca'],
          'precio': prod_info['precio'],
          'categoria': prod_info['categoria'],
          'url': imagen.get('url', ''),
          'descripcion': imagen.get('descripcion', ''),
          'fecha_subida': imagen.get('fecha_subida')
        })
    
    return resultado

  @staticmethod
  def leer_imagen_por_producto_id(producto_id):
    db = get_mongo_connection()
    imagen = db.producto.find_one({"producto_id": int(producto_id)}, {"_id": 0})
    return imagen

  @staticmethod
  def crear_imagen(producto_id, producto, url, descripcion):
    # Verificar que el producto existe en MySQL
    connection = get_mysql_connection()
    with connection.cursor() as cursor:
      cursor.execute("SELECT * FROM producto WHERE idproducto = %s", (producto_id,))
      existe = cursor.fetchone()
    connection.close()
    
    if not existe:
      raise ValueError("El producto no existe en MySQL")
    
    db = get_mongo_connection()
    # Verificar si ya existe una imagen para este producto
    if db.producto.find_one({"producto_id": int(producto_id)}):
      raise ValueError("Ya existe una imagen para este producto")
    
    db.producto.insert_one({
      "producto_id": int(producto_id),
      "producto": producto,
      "url": url,
      "descripcion": descripcion,
      "fecha_subida": datetime.now()
    })

  @staticmethod
  def actualizar_imagen(producto_id, url, descripcion):
    db = get_mongo_connection()
    resultado = db.producto.update_one(
      {"producto_id": int(producto_id)},
      {"$set": {
        "url": url,
        "descripcion": descripcion,
        "fecha_subida": datetime.now()
      }}
    )
    return resultado.modified_count > 0

  @staticmethod
  def eliminar_imagen(producto_id):
    db = get_mongo_connection()
    resultado = db.producto.delete_one({"producto_id": int(producto_id)})
    return resultado.deleted_count > 0

  @staticmethod
  def existe_en_mysql(producto_id):
    connection = get_mysql_connection()
    with connection.cursor() as cursor:
      cursor.execute("SELECT * FROM producto WHERE idproducto = %s", (producto_id,))
      existe = cursor.fetchone()
    connection.close()
    return existe is not None