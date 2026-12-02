from mysql.connector import Error
from conexion import obtener_conexion


class TarjetaModel:
    def guardar_tarjeta(self, datos: dict):
        sql = """
            INSERT INTO tarjetas (
                nombre, tipo, rareza, vida, ataque, defensa,
                precio, fecha_registro, imagen, descripcion
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        valores = (
            datos["nombre"],
            datos["tipo"],
            datos["rareza"],
            datos["vida"],
            datos["ataque"],
            datos["defensa"],
            datos["precio"],
            datos["fecha_registro"],
            datos["imagen"],
            datos["descripcion"],
        )

        conn = None
        cursor = None
        try:
            conn = obtener_conexion()
            if conn is None:
                return False, "No se pudo establecer conexión con MySQL."

            cursor = conn.cursor()
            cursor.execute(sql, valores)
            conn.commit()
            return True, "Registro guardado correctamente."
        except Error as err:
            if conn:
                conn.rollback()
            return False, f"Error al guardar en la base de datos: {err}"
        finally:
            if cursor:
                cursor.close()
            if conn and conn.is_connected():
                conn.close()