from mysql.connector import Error
from conexion import obtener_conexion


class BuscarTarjetaModel:
    def buscar_tarjetas(self, texto: str = "", rareza: str = "Todas"):
        sql = """
            SELECT id, nombre, tipo, rareza, vida, ataque, defensa,
                   precio, fecha_registro, imagen, descripcion
            FROM tarjetas
            WHERE 1=1
        """
        parametros = []

        if texto:
            sql += " AND (nombre LIKE %s OR tipo LIKE %s)"
            patron = f"%{texto}%"
            parametros.extend([patron, patron])

        if rareza and rareza != "Todas":
            sql += " AND rareza = %s"
            parametros.append(rareza)

        sql += " ORDER BY id DESC"

        conn = None
        cursor = None
        try:
            conn = obtener_conexion()
            if conn is None:
                return False, [], "No se pudo establecer conexión con MySQL."

            cursor = conn.cursor(dictionary=True)
            cursor.execute(sql, tuple(parametros))
            resultados = cursor.fetchall()
            return True, resultados, ""
        except Error as err:
            return False, [], f"Error al consultar la base de datos: {err}"
        finally:
            if cursor:
                cursor.close()
            if conn and conn.is_connected():
                conn.close()

    def actualizar_tarjeta(self, id_tarjeta: int, datos: dict):
        sql = """
            UPDATE tarjetas
            SET nombre = %s,
                tipo = %s,
                rareza = %s,
                vida = %s,
                ataque = %s,
                defensa = %s,
                precio = %s,
                fecha_registro = %s,
                imagen = %s,
                descripcion = %s
            WHERE id = %s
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
            id_tarjeta,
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

            if cursor.rowcount == 0:
                return False, "No se encontró el registro para actualizar."
            return True, "Carta actualizada correctamente."
        except Error as err:
            if conn:
                conn.rollback()
            return False, f"Error al actualizar la carta: {err}"
        finally:
            if cursor:
                cursor.close()
            if conn and conn.is_connected():
                conn.close()

    def eliminar_tarjeta(self, id_tarjeta: int):
        sql = "DELETE FROM tarjetas WHERE id = %s"

        conn = None
        cursor = None
        try:
            conn = obtener_conexion()
            if conn is None:
                return False, "No se pudo establecer conexión con MySQL."

            cursor = conn.cursor()
            cursor.execute(sql, (id_tarjeta,))
            conn.commit()

            if cursor.rowcount == 0:
                return False, "No se encontró el registro para eliminar."
            return True, "Carta eliminada correctamente."
        except Error as err:
            if conn:
                conn.rollback()
            return False, f"Error al eliminar la carta: {err}"
        finally:
            if cursor:
                cursor.close()
            if conn and conn.is_connected():
                conn.close()