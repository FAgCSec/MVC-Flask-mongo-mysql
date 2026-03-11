from flask import Blueprint, render_template, request, redirect, url_for, flash
from src.models.model_productos import Producto
from src.models.model_imagenes import ImagenProducto
from src.models.model_categorias import Categoria

productos_c = Blueprint(
  'productos_c',__name__,template_folder='../templates'
)

# ========== RUTA PRINCIPAL ==========
@productos_c.route("/")
def index():
  return render_template("index.html")

# ========== CRUD CATEGORIAS ==========
@productos_c.route("/categorias")
def listar_categorias():
  categorias = Categoria.leer_categorias()
  return render_template("categorias.html", categorias=categorias)

@productos_c.route("/categorias/crear", methods=['GET', 'POST'])
def crear_categoria():
  if request.method == 'POST':
    categoria = request.form['categoria']
    descripcion = request.form['descripcion']
    Categoria.crear_categoria(categoria, descripcion)
    return redirect(url_for('productos_c.listar_categorias'))
  return render_template("categoria_form.html", categoria=None)

@productos_c.route("/categorias/editar/<int:id>", methods=['GET', 'POST'])
def editar_categoria(id):
  if request.method == 'POST':
    categoria = request.form['categoria']
    descripcion = request.form['descripcion']
    Categoria.actualizar_categoria(id, categoria, descripcion)
    return redirect(url_for('productos_c.listar_categorias'))
  categoria = Categoria.leer_categoria_por_id(id)
  return render_template("categoria_form.html", categoria=categoria)

@productos_c.route("/categorias/eliminar/<int:id>")
def eliminar_categoria(id):
  Categoria.eliminar_categoria(id)
  return redirect(url_for('productos_c.listar_categorias'))

# ========== CRUD PRODUCTOS ==========
@productos_c.route("/productos")
def listar_productos():
  productos = Producto.leer_productos()
  return render_template("productos.html", productos=productos)

@productos_c.route("/productos/crear", methods=['GET', 'POST'])
def crear_producto():
  if request.method == 'POST':
    producto = request.form['producto']
    marca = request.form['marca']
    precio = request.form['precio']
    idcategoria = request.form['idcategoria']
    Producto.crear_producto(producto, marca, precio, idcategoria)
    return redirect(url_for('productos_c.listar_productos'))
  categorias = Categoria.leer_categorias()
  return render_template("producto_form.html", producto=None, categorias=categorias)

@productos_c.route("/productos/editar/<int:id>", methods=['GET', 'POST'])
def editar_producto(id):
  if request.method == 'POST':
    producto = request.form['producto']
    marca = request.form['marca']
    precio = request.form['precio']
    idcategoria = request.form['idcategoria']
    Producto.actualizar_producto(id, producto, marca, precio, idcategoria)
    return redirect(url_for('productos_c.listar_productos'))
  producto = Producto.leer_producto_por_id(id)
  categorias = Categoria.leer_categorias()
  return render_template("producto_form.html", producto=producto, categorias=categorias)

@productos_c.route("/productos/eliminar/<int:id>")
def eliminar_producto(id):
  Producto.eliminar_producto(id)
  return redirect(url_for('productos_c.listar_productos'))

# ========== CRUD IMAGENES ==========
@productos_c.route("/imagenes")
def listar_imagenes():
  imagenes = ImagenProducto.leer_imagenes()
  return render_template("imagenes_productos.html", imagenes=imagenes)

@productos_c.route("/imagenes/crear", methods=['GET', 'POST'])
def crear_imagen():
  if request.method == 'POST':
    try:
      producto_id = request.form['producto_id']
      producto = request.form['producto']
      url = request.form['url']
      descripcion = request.form['descripcion']
      ImagenProducto.crear_imagen(producto_id, producto, url, descripcion)
      return redirect(url_for('productos_c.listar_imagenes'))
    except ValueError as e:
      error = str(e)
      productos = Producto.leer_productos()
      return render_template("imagen_form.html", imagen=None, productos=productos, error=error)
  productos = Producto.leer_productos()
  return render_template("imagen_form.html", imagen=None, productos=productos, error=None)

@productos_c.route("/imagenes/editar/<int:producto_id>", methods=['GET', 'POST'])
def editar_imagen(producto_id):
  if request.method == 'POST':
    url = request.form['url']
    descripcion = request.form['descripcion']
    ImagenProducto.actualizar_imagen(producto_id, url, descripcion)
    return redirect(url_for('productos_c.listar_imagenes'))
  imagen = ImagenProducto.leer_imagen_por_producto_id(producto_id)
  return render_template("imagen_form.html", imagen=imagen, productos=None, error=None)

@productos_c.route("/imagenes/eliminar/<int:producto_id>")
def eliminar_imagen(producto_id):
  ImagenProducto.eliminar_imagen(producto_id)
  return redirect(url_for('productos_c.listar_imagenes'))