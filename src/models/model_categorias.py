from src.config.mysql_connection import get_mysql_connection

class Categoria:

  @staticmethod
  def leer_categorias():
    connection = get_mysql_connection()
    with connection.cursor() as cursor:
      cursor.execute("SELECT * FROM categoria")
      datos = cursor.fetchall()
    connection.close()
    return datos

  @staticmethod
  def leer_categoria_por_id(id):
    connection = get_mysql_connection()
    with connection.cursor() as cursor:
      cursor.execute("SELECT * FROM categoria WHERE idcategoria = %s", (id,))
      dato = cursor.fetchone()
    connection.close()
    return dato

  @staticmethod
  def crear_categoria(categoria, descripcion):
    connection = get_mysql_connection()
    with connection.cursor() as cursor:
      cursor.execute("INSERT INTO categoria (categoria, descripcion) VALUES (%s, %s)", 
                     (categoria, descripcion))
      connection.commit()
    connection.close()

  @staticmethod
  def actualizar_categoria(id, categoria, descripcion):
    connection = get_mysql_connection()
    with connection.cursor() as cursor:
      cursor.execute("UPDATE categoria SET categoria = %s, descripcion = %s WHERE idcategoria = %s", 
                     (categoria, descripcion, id))
      connection.commit()
    connection.close()

  @staticmethod
  def eliminar_categoria(id):
    connection = get_mysql_connection()
    with connection.cursor() as cursor:
      cursor.execute("DELETE FROM categoria WHERE idcategoria = %s", (id,))
      connection.commit()
    connection.close()
