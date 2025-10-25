#pip install mysql-connector-python
#pip install tabulate
import mysql.connector

class Productos_cal:
    """
    Clase para gestionar operaciones CRUD sobre productos de una tienda de calzado.
    """

    def __init__(self):
        """
        Establece la conexión con la base de datos.
        """
        self.conexion = mysql.connector.connect(
            host="localhost",
            user="root",
            passwd="jhonja_eliza123",
            database="bdcalzado"
        )

    def __str__(self):
        """
        Retorna todos los productos como texto.
        """
        productos = self.obtener_todos_los_productos()
        texto = ""
        for producto in productos:
            texto += f"{producto}\n"
        return texto

    def obtener_todos_los_productos(self):
        """
        Consulta y retorna todos los productos.
        """
        cursor = self.conexion.cursor()
        cursor.execute("SELECT * FROM productos_cal")
        resultado = cursor.fetchall()
        cursor.close()
        return resultado

    def buscar_producto_por_id(self, id_producto):
        """
        Busca un producto por su ID.
        """
        cursor = self.conexion.cursor()
        cursor.execute("SELECT * FROM productos_cal WHERE Id = %s", (id_producto,))
        resultado = cursor.fetchone()
        cursor.close()
        return resultado

    def insertar_producto(self, nombre, descripcion, precio, exisinvent):
        """
        Inserta un nuevo producto.
        """
        cursor = self.conexion.cursor()
        consulta = """
            INSERT INTO productos_cal (Nombre, Descripcion, Precio, exisinvent)
            VALUES (%s, %s, %s, %s)
        """
        valores = (nombre, descripcion, precio, exisinvent)
        cursor.execute(consulta, valores)
        filas = cursor.rowcount
        self.conexion.commit()
        cursor.close()
        return filas

    def eliminar_producto_por_id(self, id_producto):
        """
        Elimina un producto por su ID.
        """
        cursor = self.conexion.cursor()
        cursor.execute("DELETE FROM productos_cal WHERE Id = %s", (id_producto,))
        filas = cursor.rowcount
        self.conexion.commit()
        cursor.close()
        return filas

    def actualizar_producto(self, id_producto, nombre, descripcion, precio, exisinvent):
        """
        Actualiza un producto.
        """
        cursor = self.conexion.cursor()
        consulta = """
            UPDATE productos_cal
            SET Nombre = %s, Descripcion = %s, Precio = %s, exisinvent = %s
            WHERE Id = %s
        """
        valores = (nombre, descripcion, precio, exisinvent, id_producto)
        cursor.execute(consulta, valores)
        filas = cursor.rowcount
        self.conexion.commit()
        cursor.close()
        return filas
